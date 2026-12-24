import cmath
import math
from typing import Dict, List, Optional, Set, Tuple

Gate = Tuple  # ("CNOT", ctrl, tgt) hoặc ("RZ", qubit, theta)


def normalize_angle(theta: float, tol: float = 1e-12) -> float:
    """Đưa góc pha về khoảng [0, 2π), ép về 0 nếu sát bội của 2π."""
    t = theta % (2.0 * math.pi)
    if t < tol or (2.0 * math.pi - t) < tol:
        return 0.0
    return t


def is_zero_angle(theta: float, tol: float = 1e-12) -> bool:
    """Kiểm tra theta ≡ 0 (mod 2π) có xét sai số dấu phẩy động."""
    t = theta % (2.0 * math.pi)
    return t < tol or (2.0 * math.pi - t) < tol


def format_angle(theta: float) -> str:
    """Định dạng góc pha thành bội số của π để dễ đọc."""
    ratio = theta / math.pi
    for denom in (1, 2, 4, 8, 16):
        num = round(ratio * denom)
        if abs(ratio - num / denom) < 1e-9:
            if num == 0:
                return "0"
            if denom == 1:
                return "π" if num == 1 else f"{num}π"
            return f"π/{denom}" if num == 1 else f"{num}π/{denom}"
    return f"{theta:.4f}"


# ---------------------------------------------------------------------------
# Các phép toán đại số tuyến tính trên trường nhị phân GF(2)
# ---------------------------------------------------------------------------

def gf2_matvec(mat: List[List[int]], vec: List[int]) -> List[int]:
    """Nhân ma trận với vector trên GF(2)."""
    return [sum(row[j] & vec[j] for j in range(len(vec))) & 1 for row in mat]


def gf2_matmul(a: List[List[int]], b: List[List[int]]) -> List[List[int]]:
    """Nhân hai ma trận trên GF(2)."""
    n, k, m = len(a), len(b), len(b[0])
    return [
        [sum(a[i][p] & b[p][j] for p in range(k)) & 1 for j in range(m)]
        for i in range(n)
    ]


def gf2_inv(mat: List[List[int]]) -> List[List[int]]:
    """Tìm ma trận nghịch đảo trên GF(2) bằng khử Gauss-Jordan."""
    n = len(mat)
    aug = [mat[r][:] + [1 if r == c else 0 for c in range(n)] for r in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col] == 1), None)
        if pivot is None:
            raise ValueError("Ma trận không khả nghịch trên GF(2).")
        if pivot != col:
            aug[col], aug[pivot] = aug[pivot], aug[col]
        for r in range(n):
            if r != col and aug[r][col] == 1:
                for j in range(2 * n):
                    aug[r][j] ^= aug[col][j]
    return [row[n:] for row in aug]


def _gauss_forward_first(t_mat: List[List[int]]) -> List[Gate]:
    """Khử tam giác dưới trước rồi trên (tổng quát cho mọi T khả nghịch)."""
    n = len(t_mat)
    m = [row[:] for row in t_mat]
    ops: List[Gate] = []

    for col in range(n):
        if m[col][col] == 0:
            pivot = next((r for r in range(col + 1, n) if m[r][col] == 1), None)
            if pivot is None:
                raise ValueError("Ma trận T không khả nghịch trên GF(2).")
            for j in range(n):
                m[col][j] ^= m[pivot][j]
            ops.append(("CNOT", pivot, col))
        for r in range(col + 1, n):
            if m[r][col] == 1:
                for j in range(n):
                    m[r][j] ^= m[col][j]
                ops.append(("CNOT", col, r))

    for col in range(n - 1, -1, -1):
        for r in range(col - 1, -1, -1):
            if m[r][col] == 1:
                for j in range(n):
                    m[r][j] ^= m[col][j]
                ops.append(("CNOT", col, r))

    # Nếu E_k ... E_1 T = I thì T = E_1 ... E_k => phát ngược từ E_k về E_1
    ops.reverse()
    return ops


def _gauss_backward_first(t_mat: List[List[int]]) -> Optional[List[Gate]]:
    """Khử tam giác trên trước rồi dưới (nếu mọi phần tử chéo đều bằng 1)."""
    n = len(t_mat)
    m = [row[:] for row in t_mat]
    ops: List[Gate] = []

    for col in range(n - 1, -1, -1):
        if m[col][col] == 0:
            return None
        for r in range(col - 1, -1, -1):
            if m[r][col] == 1:
                for j in range(n):
                    m[r][j] ^= m[col][j]
                ops.append(("CNOT", col, r))

    for col in range(n):
        if m[col][col] == 0:
            return None
        for r in range(col + 1, n):
            if m[r][col] == 1:
                for j in range(n):
                    m[r][j] ^= m[col][j]
                ops.append(("CNOT", col, r))

    ops.reverse()
    return ops


def synthesize_cnot_matrix(t_mat: List[List[int]]) -> List[Gate]:
    """Tổng hợp mạch CNOT thực hiện biến đổi tuyến tính T, chọn bản ít cổng hơn."""
    fwd = _gauss_forward_first(t_mat)
    bwd = _gauss_backward_first(t_mat)
    if bwd is not None and len(bwd) < len(fwd):
        return bwd
    return fwd


# ---------------------------------------------------------------------------
# Thuật toán Gray-Synth (Amy, Azimzadeh, Mosca 2018)
# ---------------------------------------------------------------------------

def gray_synth(
    n: int,
    phase_terms: List[Tuple[Tuple[int, ...], float]],
    target_matrix: Optional[List[List[int]]] = None,
) -> Tuple[List[Gate], List[List[int]]]:
    """Tổng hợp mạch CNOT-phase cho đa thức pha p(x) và ma trận đích A (tùy chọn).

    Args:
        n: Số lượng qubit (đánh số 0..n-1).
        phase_terms: Danh sách cặp (y, theta) với y là tuple nhị phân độ dài n
            và theta là góc quay (radian).
        target_matrix: Ma trận khả nghịch A (n x n) trên GF(2). Nếu None, giữ
            nguyên biến đổi dây B sau giai đoạn tổng hợp pha.

    Returns:
        (circuit, final_B): Danh sách cổng và ma trận tuyến tính đầu ra cuối cùng.
    """
    # 1. Tiền xử lý: gộp parity trùng, loại góc 0 (mod 2π) và xử lý trọng số 1
    merged: Dict[Tuple[int, ...], float] = {}
    for y, theta in phase_terms:
        if len(y) != n or any(bit not in (0, 1) for bit in y):
            raise ValueError(f"Vector parity không hợp lệ: {y}")
        if not any(y):  # Bỏ qua vector 0 (chỉ đóng góp pha toàn cục)
            continue
        merged[y] = normalize_angle(merged.get(y, 0.0) + theta)

    circuit: List[Gate] = []
    cols: Dict[int, List[int]] = {}   # cid -> cột parity hiện tại trong P
    angles: Dict[int, float] = {}     # cid -> góc theta gắn với cột
    next_cid = 0

    for y, theta in merged.items():
        if is_zero_angle(theta):
            continue
        if sum(y) == 1:
            k = y.index(1)
            circuit.append(("RZ", k, theta))
        else:
            cols[next_cid] = list(y)
            angles[next_cid] = theta
            next_cid += 1

    # 2. Khởi tạo trạng thái dây B = I_n và ngăn xếp stack
    b_mat = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
    stack: List[Tuple[List[int], Set[int], Optional[int]]] = [
        (list(cols.keys()), set(range(n)), None)
    ]

    # 3. Vòng lặp chính theo stack
    while stack:
        s_list, i_set, target = stack.pop()
        s_list = [cid for cid in s_list if cid in cols]
        if not s_list:
            continue

        if target is not None:
            # (a) Triệt tiêu mọi hàng k != target mà tất cả cột trong S đều bằng 1
            for k in range(n):
                if k == target:
                    continue
                if all(cols[cid][k] == 1 for cid in s_list):
                    circuit.append(("CNOT", k, target))
                    # Đồng biến trên P: P_k <- P_k XOR P_target
                    for cid in cols:
                        cols[cid][k] ^= cols[cid][target]
                    # Cập nhật dây B: B_target <- B_target XOR B_k
                    for j in range(n):
                        b_mat[target][j] ^= b_mat[k][j]

            # (b) Phát R_z cho mọi cột đã thu gọn về vector đơn vị e_target
            remaining: List[int] = []
            for cid in s_list:
                vec = cols[cid]
                if vec[target] == 1 and sum(vec) == 1:
                    circuit.append(("RZ", target, angles[cid]))
                    del cols[cid]
                    del angles[cid]
                else:
                    remaining.append(cid)
            s_list = remaining

            # (c) Nếu S rỗng thì bỏ qua nhánh này
            if not s_list:
                continue

        if i_set:
            # Chọn hàng j tối đa hóa max(|S0|, |S1|); hòa thì ưu tiên |S0| lớn hơn, rồi j nhỏ nhất
            best_j = max(
                sorted(i_set),
                key=lambda row: (
                    max(
                        sum(1 for cid in s_list if cols[cid][row] == 0),
                        sum(1 for cid in s_list if cols[cid][row] == 1),
                    ),
                    sum(1 for cid in s_list if cols[cid][row] == 0),
                    -row,
                ),
            )
            s0 = [cid for cid in s_list if cols[cid][best_j] == 0]
            s1 = [cid for cid in s_list if cols[cid][best_j] == 1]
            next_i = i_set - {best_j}

            if target is None:
                # Xử lý nhánh S1 trước với qubit đích khóa là best_j
                stack.append((s0, next_i, None))
                stack.append((s1, next_i, best_j))
            else:
                # Đẩy S1 trước để xử lý S0 trước, tránh lật bit best_j của S0 hai lần
                stack.append((s1, next_i, target))
                stack.append((s0, next_i, target))

    # 4. Khớp ma trận tuyến tính đầu ra B -> A (nếu có yêu cầu)
    if target_matrix is not None:
        b_inv = gf2_inv(b_mat)
        t_mat = gf2_matmul(target_matrix, b_inv)
        tail_cnots = synthesize_cnot_matrix(t_mat)
        circuit.extend(tail_cnots)
        for _, ctrl, tgt in tail_cnots:
            for j in range(n):
                b_mat[tgt][j] ^= b_mat[ctrl][j]

    return circuit, b_mat


# ---------------------------------------------------------------------------
# Kiểm chứng toàn bộ 2^n trạng thái cơ sở & in kết quả
# ---------------------------------------------------------------------------

def simulate_basis_state(
    n: int, circuit: List[Gate], x: Tuple[int, ...], use_true_rz: bool = False
) -> Tuple[Tuple[int, ...], complex]:
    """Mô phỏng mạch CNOT-phase trên trạng thái cơ sở |x⟩."""
    state = list(x)
    amp = 1.0 + 0.0j
    for gate in circuit:
        if gate[0] == "CNOT":
            _, ctrl, tgt = gate
            state[tgt] ^= state[ctrl]
        elif gate[0] == "RZ":
            _, q, theta = gate
            if use_true_rz:
                # R_z(θ) = diag(e^{-iθ/2}, e^{+iθ/2})
                sign = 1.0 if state[q] == 1 else -1.0
                amp *= cmath.exp(0.5j * sign * theta)
            else:
                # P(θ) = diag(1, e^{iθ})
                if state[q] == 1:
                    amp *= cmath.exp(1j * theta)
        else:
            raise ValueError(f"Cổng không hỗ trợ: {gate}")
    return tuple(state), amp


def verify_circuit(
    n: int,
    phase_terms: List[Tuple[Tuple[int, ...], float]],
    target_matrix: List[List[int]],
    circuit: List[Gate],
    tol: float = 1e-10,
) -> bool:
    """Kiểm chứng mạch khớp |x⟩ -> exp(i*p(x))|Ax⟩ trên toàn bộ 2^n cơ sở."""
    global_phases: List[complex] = []
    all_ok = True

    for idx in range(1 << n):
        x = tuple((idx >> (n - 1 - k)) & 1 for k in range(n))
        exp_state = tuple(gf2_matvec(target_matrix, list(x)))
        px = sum(
            theta * (sum(y[k] & x[k] for k in range(n)) & 1)
            for y, theta in phase_terms
        )
        exp_amp = cmath.exp(1j * px)

        # Kiểm tra chính xác với P(θ) = diag(1, e^{iθ})
        act_state, act_amp_phase = simulate_basis_state(n, circuit, x, use_true_rz=False)
        state_ok = act_state == exp_state
        phase_ok = abs(act_amp_phase - exp_amp) < tol

        # Kiểm tra đẳng thức tới pha toàn cục với R_z(θ) = diag(e^{-iθ/2}, e^{+iθ/2})
        _, act_amp_rz = simulate_basis_state(n, circuit, x, use_true_rz=True)
        global_phases.append(act_amp_rz / exp_amp)

        if not (state_ok and phase_ok):
            all_ok = False
            print(
                f"[LỖI] |{''.join(map(str, x))}⟩: "
                f"kỳ vọng |{''.join(map(str, exp_state))}⟩ pha {exp_amp:.4f}, "
                f"thực tế |{''.join(map(str, act_state))}⟩ pha {act_amp_phase:.4f}"
            )

    ref_gp = global_phases[0]
    gp_const = all(abs(gp - ref_gp) < tol for gp in global_phases)
    gp_angle = cmath.phase(ref_gp)

    print(
        f"Kiểm tra ánh xạ |Ax⟩ và pha P(θ) trên {1 << n} cơ sở: "
        f"{'ĐẠT' if all_ok else 'KHÔNG ĐẠT'}"
    )
    print(
        f"Kiểm tra đẳng thức unita với R_z(θ) (sai khác pha toàn cục e^(i·α)): "
        f"{'ĐẠT' if (all_ok and gp_const) else 'KHÔNG ĐẠT'} "
        f"(α = {gp_angle / math.pi:.4f}π rad)"
    )
    return all_ok and gp_const


def print_circuit(circuit: List[Gate]) -> None:
    """In danh sách cổng theo chỉ số 1-based (q1..qn) giống bài giải tay."""
    cnot_idx = 0
    for gate in circuit:
        if gate[0] == "CNOT":
            _, ctrl, tgt = gate
            cnot_idx += 1
            print(f"  CNOT {cnot_idx:2d}: CNOT(q{ctrl + 1} -> q{tgt + 1})")
        else:
            _, q, theta = gate
            print(f"           R_z({format_angle(theta)}) trên q{q + 1}")


if __name__ == "__main__":
    n_qubits = 4

    # Đa thức pha p(x) giống hệt ví dụ 4 qubit
    phase_terms = [
        ((1, 0, 0, 0), math.pi / 4),       # π/4 (x1)
        ((1, 1, 0, 0), math.pi / 8),       # π/8 (x1 ⊕ x2)
        ((1, 1, 0, 0), math.pi / 8),       # π/8 (x1 ⊕ x2) -> gộp thành π/4
        ((1, 0, 0, 1), math.pi / 2),       # π/2 (x1 ⊕ x4)
        ((1, 0, 0, 1), -math.pi / 2),      # -π/2 (x1 ⊕ x4) -> triệt tiêu về 0
        ((1, 1, 1, 0), math.pi / 2),       # π/2 (x1 ⊕ x2 ⊕ x3)
        ((1, 1, 1, 1), math.pi / 4),       # π/4 (x1 ⊕ x2 ⊕ x3 ⊕ x4)
        ((1, 0, 1, 1), math.pi / 8),       # π/8 (x1 ⊕ x3 ⊕ x4)
        ((0, 1, 0, 1), 3 * math.pi / 4),   # 3π/4 (x2 ⊕ x4)
        ((0, 1, 1, 0), math.pi / 8),       # π/8 (x2 ⊕ x3)
        ((0, 0, 1, 1), math.pi / 4),       # π/4 (x3 ⊕ x4)
    ]

    # Ma trận tuyến tính đích A
    target_A = [
        [1, 0, 0, 1],
        [0, 1, 1, 0],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
    ]

    circuit, final_B = gray_synth(n_qubits, phase_terms, target_matrix=target_A)

    print("=== MẠCH TỔNG HỢP BẰNG GRAY-SYNTH ===")
    print_circuit(circuit)

    cnot_count = sum(1 for g in circuit if g[0] == "CNOT")
    rz_count = sum(1 for g in circuit if g[0] == "RZ")

    # So sánh với cách compute–uncompute (sau tiền xử lý)
    merged_check: Dict[Tuple[int, ...], float] = {}
    for y, theta in phase_terms:
        if any(y):
            merged_check[y] = normalize_angle(merged_check.get(y, 0.0) + theta)
    naive_phase_cnots = sum(
        2 * (sum(y) - 1) for y, th in merged_check.items() if not is_zero_angle(th)
    )
    naive_total = naive_phase_cnots + len(synthesize_cnot_matrix(target_A))
    saving = (naive_total - cnot_count) / naive_total * 100.0

    print("\n=== THỐNG KÊ ===")
    print(f"Số cổng CNOT (Gray-Synth)      : {cnot_count}")
    print(f"Số cổng R_z  (Gray-Synth)      : {rz_count}")
    print(f"Số cổng CNOT (compute–uncompute): {naive_total} (giảm {saving:.1f}%)")
    print(f"Ma trận dây cuối cùng == A     : {final_B == target_A}")

    print("\n=== KIỂM CHỨNG TOÀN BỘ 2^4 = 16 TRẠNG THÁI CƠ SỞ ===")
    ok = verify_circuit(n_qubits, phase_terms, target_A, circuit)
    assert ok, "Kiểm chứng thất bại!"