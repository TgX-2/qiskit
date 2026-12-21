<div align="center">

# qiskit 

Mạch, thuật toán, kỹ thuật, tối ưu.

[Xem trang web](https://tgx-2.github.io/qiskit) · [Notebook](./ipynp) · [Mã Python](./code)

</div>

---

## Giới thiệu

Kho lưu trữ này là một hành trình học tính toán lượng tử theo mức độ tăng dần: từ qubit và phép đo cơ bản, đến thuật toán oracle, biên dịch mạch, ước lượng pha, mô phỏng lượng tử và thuật toán biến phân.

Nội dung được triển khai dưới dạng notebook Jupyter để trực quan hóa kết quả và dưới dạng trang HTML để đọc trực tiếp trên trình duyệt.

## Mục lục

- [Nội dung học tập](#nội-dung-học-tập)
- [Cài đặt](#cài-đặt)
- [Chạy dự án](#chạy-dự-án)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Khắc phục sự cố](#khắc-phục-sự-cố)
- [Đóng góp](#đóng-góp)

## Nội dung học tập

Các chủ đề được sắp xếp theo thứ tự đề xuất. Thứ tự trước giúp ích cho việc hiểu các chủ đề tiếp theo, nhưng không bắt buộc đọc theo từng mục.

### Nền tảng, Vướng víu & Giao thức cơ bản
1. Chồng chập, Cổng cơ bản 1–2 qubit & Tạo số ngẫu nhiên lượng tử (QRNG) — Làm quen với mặt cầu Bloch, ma trận Unitary và quy tắc Born khi đo.
2. Trạng thái vướng víu đa qubit (Bell States, GHZ State, W State) — Tạo tương quan lượng tử bằng cặp cổng H và CX.
3. Phase Kickback (Dội pha ngược) — Cơ chế cốt lõi đẩy trị riêng từ thanh ghi mục tiêu ngược lên pha của qubit điều khiển.
4. Mạch động & Phép đo giữa mạch (Dynamic Circuits & Mid-Circuit Measurement) — Đọc bit cổ điển ngay giữa mạch và rẽ nhánh bằng if_test.
5. Viễn tải lượng tử (Quantum Teleportation) & Mã hóa siêu đặc (Superdense Coding) — Kết hợp cặp rối Bell (#2) và phép đo giữa mạch (#4) để truyền thông tin.
6. Trò chơi lượng tử CHSH (Kiểm chứng bất đẳng thức Bell) — Dùng cặp rối Bell (#2) và cổng xoay RY để vượt trần xác suất $75\%$ của vật lý cổ điển.
7. Phân phối khóa lượng tử (BB84 & E91) — Ứng dụng đo trên hai cơ sở không trực giao ($Z, X$) và định lý No-Cloning vào bảo mật.

### Thuật toán Oracle / Hộp đen cổ điển
8. Thuật toán Deutsch — Bài toán đơn giản nhất, là sự kết hợp giữa Superposition (#1) và Phase Kickback (#3).
9. Thuật toán Deutsch–Jozsa — Mở rộng thuật toán Deutsch (#8) lên $n$ qubit với biến đổi $H^{\otimes n}$.
10. Thuật toán Bernstein–Vazirani — Dùng cùng khung mạch Deutsch–Jozsa (#9) để khôi phục chuỗi bí mật $s$ sau 1 truy vấn.
11. Thuật toán Simon — Nâng cấp lên hàm 2-1 có chu kỳ $s$, kết hợp quantum interference và linear algebra để giải hệ $\mathbb{F}_2$.

### Kỹ thuật thiết kế & Biên dịch mạch
12. Reversible Computing, Uncomputation & Quantum Adders — Tự dựng mạch số học (AND, NAND, OR, NOR, CX, CCX, CSWAP) và set qubit ancilla về $\vert{}0\rangle$ để không phá hỏng giao thoa.
13. SWAP Test & Hadamard Test — Dùng 1 qubit phụ trợ để đo trực tiếp độ chồng lấp $\vert{}\langle \psi\vert{}\phi\rangle\vert{}^2$ hoặc giá trị kỳ vọng $\langle\psi\vert{}U\vert{}\psi\rangle$.
14. Phân rã cổng Unitary tổng quát (ZYZ Decomposition, Định lý Barenco, phân rã Toffoli) — Biến mọi ma trận Unitary thành chuỗi cổng cơ bản RZ, RY, CX.
15. Biên dịch mạch & Đánh giá nhiễu phần cứng (Transpilation & Benchmark A/B) — Tối ưu độ sâu mạch và đo suy giảm độ trung thực trên các FakeBackend.

### Khuếch đại biên độ & Bước đi ngẫu nhiên
16. Grover's Search — Dùng Phase Kickback (#3) và bộ phản xạ Diffuser, tăng tốc tìm kiếm lên $O(\sqrt{N})$.
17. Amplitude Amplification — Mở rộng Grover (#16) cho một quy trình chuẩn bị trạng thái $\mathcal{A}$ bất kỳ.
18. Space Dilution — Một kỹ thuật toán ưu hóa độ chính xác lên 100%. 
19. Quantum Walks — Dùng thanh ghi đồng xu và toán tử dịch chuyển để lan truyền nhanh trên đồ thị.

### Biến đổi Fourier & Ước lượng pha
20. Quantum Fourier Transform (QFT) & Approximate QFT — Chuyển trạng thái sang miền tần số bằng mạng cổng H, CP và SWAP.
21. Phép cộng lượng tử miền tần số (Draper Quantum Adder) — Cộng số nguyên trực tiếp bằng góc xoay pha ngay sau bước QFT (#19).
22. Quantum Phase Estimation (QPE) — Kết hợp chuỗi $C\text{-}U^{2^k}$ (#3) và $\text{QFT}^\dagger$ (#19) để trích xuất pha trị riêng.
23. Iterative QPE (Kitaev's Phase Estimation) — Thay $t$ qubit đếm của QPE (#21) bằng 1 qubit duy nhất nhờ phép đo giữa mạch (#4).
24. Quantum Counting (Đếm lượng tử) — Đưa toán tử lặp Grover (#16) vào làm cổng $U$ bên trong QPE (#21) để đếm số nghiệm $M$.
25. Quantum Amplitude Estimation (QAE) — Kết hợp Khuếch đại biên độ (#17) và QPE (#21) để tăng tốc lấy mẫu Monte Carlo.
26. Thuật toán Shor (Phân tích thừa số nguyên tố & Tìm chu kỳ modulo) — Ghép QPE (#21) với mạch nhân modulo thuận nghịch (#12) và thuật toán liên phân số.

### Thuật toán biến phân & Học máy lượng tử (NISQ)
27. Thiết kế Ansatz & Quy tắc Parameter-Shift Rule — Dựng mạch xoay tham số và tính đạo hàm chính xác bằng cách dịch góc $\pm \frac{\pi}{2}$.
28. VQE (Variational Quantum Eigensolver) — Tìm năng lượng trạng thái cơ bản bằng cách kết hợp Ansatz (#26) với bộ tối ưu cổ điển.
29. QAOA (Quantum Approximate Optimization Algorithm) — Biến thể của VQE (#27) giải bài toán tối ưu tổ hợp (Max-Cut, Ising/QUBO).
30. Variational Quantum Simulation (VQS / Nguyên lý biến phân McLachlan) — Cập nhật trực tiếp tham số góc xoay (#27) để mô phỏng động lực học theo thời gian.
31. Quantum Neural Networks (QNN), Quantum Kernel & Hiện tượng Barren Plateaus — Huấn luyện mô hình học máy lượng tử bằng Parameter-Shift (#26) và SWAP/Hadamard Test (#13).

### Sửa lỗi lượng tử & Giảm thiểu nhiễu
32. Giảm thiểu nhiễu lượng tử (Error Mitigation: ZNE, PEC, Readout Mitigation) — Kỹ thuật hậu xử lý khử nhiễu phần cứng dựa trên dữ liệu benchmark (#15).
33. Đo hội chứng lỗi (Syndrome Measurement) & Mã lặp 3-qubit (Bit-flip / Phase-flip) — Dùng qubit phụ trợ phát hiện lỗi lật bit hoặc lật pha mà không làm sụp đổ dữ liệu.
34. Mã Shor 9-qubit — Lồng ghép hai lớp mã lặp 3-qubit (#32) để sửa đồng thời mọi lỗi 1-qubit bất kỳ.
35. Mã Steane (7-qubit CSS Code) & Cổng ngang (Transversal Gates) — Xây dựng mã sửa lỗi đối xứng từ mã Hamming cổ điển và khái niệm Stabilizer.
36. Surface Code & Topological Codes (Toric Code, Color Code) — Mã hóa qubit logic trên lưới 2D lân cận bằng phép đo hội chứng ổn định (#32).

### Mô phỏng vật lý & Đại số tuyến tính nâng cao
37. Mô phỏng tiến hóa thời gian bằng phân rã Lie–Trotter–Suzuki & qDRIFT — Xấp xỉ $e^{-iHt}$ thành chuỗi cổng xoay chuỗi Pauli khi các số hạng không giao hoán.
38. Linear Combination of Unitaries (LCU) & Chuỗi Taylor cắt cụt — Tổng hợp tổ hợp tuyến tính các toán tử Unitary bằng cặp cổng PREPARE và SELECT.
39. Thuật toán HHL (Harrow–Hassidim–Lloyd) — Giải hệ tuyến tính $Ax = b$ bằng cách ghép QPE (#21), mô phỏng Hamiltonian (#36) và Uncomputation (#12).
40. Quantum Walk (Szegedy) & Qubitization / Block-Encoding — Nhúng ma trận bất kỳ vào khối Unitary lớn bằng LCU (#37) và bước đi lượng tử (#18).
41. Quantum Singular Value Transformation (QSVT) & Quantum Signal Processing (QSP) — Khung lý thuyết tối hậu biến đổi đa thức giá trị kỳ dị trên Block-Encoding (#39), thống nhất cả Grover, QPE và HHL.

---

## Cài đặt

### Yêu cầu

- Windows, Linux hoặc macOS
- Python 3.12
- [`uv`](https://docs.astral.sh/uv/) để quản lý môi trường và dependency
- VS Code kèm extension **Python** và **Jupyter**, hoặc JupyterLab

> Dự án yêu cầu Python 3.12. Không sử dụng Python 3.10 cho môi trường mới vì có thể không tương thích với các dependency hiện tại.

### Tạo môi trường

Trên Windows PowerShell:

```powershell
git clone https://github.com/TgX-2/qiskit.git
cd qiskit
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv python install 3.12
uv sync --python 3.12
```

Lệnh `uv sync` tạo môi trường `.venv`, sử dụng Python 3.12 và cài các dependency trong `pyproject.toml`.

Kiểm tra môi trường:

```powershell
uv run python --version
uv run python -c "import qiskit; print(qiskit.__version__)"
```

Kết quả mong đợi: Python `3.12.x` và Qiskit `2.6.3` trở lên.

Nếu máy đã có môi trường `.venv` cũ, đóng VS Code và các notebook đang chạy, sau đó tạo lại môi trường:

```powershell
Remove-Item -Recurse -Force .venv
uv sync --python 3.12
```

> Chỉ chạy lệnh trên trong thư mục gốc của dự án.

## Chạy dự án

### Jupyter trong VS Code

Đăng ký kernel:

```powershell
uv run python -m ipykernel install --user --name qiskit312 --display-name "Python 3.12 (qiskit)"
```

1. Mở một file trong thư mục `ipynp/`.
2. Nhấn tên kernel ở góc trên bên phải của notebook.
3. Chọn **Python 3.12 (qiskit)**.
4. Chọn **Restart Kernel** và chạy lại từng cell.

### JupyterLab

```powershell
uv run jupyter lab
```

Trong JupyterLab, mở notebook rồi chọn kernel **Python 3.12 (qiskit)**.

### Trang web tĩnh

Mở file `index.html` trực tiếp bằng trình duyệt.

### Notebook kiểm tra

```powershell
uv run jupyter nbconvert --execute ipynp/test.ipynb --to notebook --inplace
```

## Cấu trúc thư mục

```text
.
├── ipynp/         Notebook Jupyter theo từng chủ đề
├── code/          Code Python
├── site/          Phiên bản HTML của tài liệu
├── pyproject.toml
└── uv.lock
```

## Khắc phục sự cố

### VS Code vẫn sử dụng Python 3.10

Trong notebook, chọn **Kernel → Python 3.12 (qiskit)** rồi chọn **Restart Kernel**.

### Lệnh `jupyter` không được nhận diện

Không chạy Jupyter bằng Python toàn cục. Sử dụng:

```powershell
uv run jupyter --version
```

### Kernel hiển thị sai đường dẫn `.venv`

1. Đóng notebook và VS Code.
2. Tạo lại `.venv` bằng `uv sync --python 3.12`.
3. Mở lại dự án.
4. Chọn lại kernel `Python 3.12 (qiskit)`.

### Lỗi khi import Qiskit

```powershell
uv run python -c "import sys, qiskit; print(sys.version); print(qiskit.__version__)"
```

Nếu kết quả không phải Python 3.12, đăng ký lại kernel:

```powershell
uv run python -m ipykernel install --user --name qiskit312 --display-name "Python 3.12 (qiskit)" --force
```

---

## Đóng góp

Mọi đóng góp giúp cải thiện nội dung, notebook, ví dụ hoặc tài liệu đều được hoan nghênh.

1. Fork repository.
2. Tạo nhánh thay đổi:
   ```bash
   git checkout -b docs/cap-nhat-noi-dung
   ```
3. Commit thay đổi:
   ```bash
   git add .
   git commit -m "docs: cải thiện hướng dẫn cài đặt"
   ```
4. Push nhánh lên repository fork.
5. Mở Pull Request mô tả rõ phạm vi thay đổi.

---

