<div align="center">
# qiskit 

**Lưu trữ code các mạch quantum, và các kỹ thuật đi kèm.**
</div>

---

## Giới thiệu 

Mạch, thuật toán, kỹ thuật, tối ưu.

<div style="text-decoration: none;">
Xem bản web ở đây: [web](https://tgx-2.github.io/qiskit).
</div>

---

## Nội dung chính

Khuyến khích đọc theo lộ trình này để từ khó đến dễ, từ cái trước đến cái sau để cho đỡ bị hai cái đá nhau.

### Nền tảng, Vướng víu & Giao thức cơ bản
1. Chồng chập, Cổng cơ bản 1–2 qubit & Tạo số ngẫu nhiên lượng tử (QRNG) — Làm quen với mặt cầu Bloch, ma trận Unitary và quy tắc Born khi đo.
Trạng thái vướng víu đa qubit (Bell States, GHZ State, W State) — Tạo tương quan lượng tử bằng cặp cổng H và CX.
3. Phase Kickback (Dội pha ngược) — Cơ chế cốt lõi đẩy trị riêng từ thanh ghi mục tiêu ngược lên pha của qubit điều khiển.
4. Mạch động & Phép đo giữa mạch (Dynamic Circuits & Mid-Circuit Measurement) — Đọc bit cổ điển ngay giữa mạch và rẽ nhánh bằng if_test.
5. Viễn tải lượng tử (Quantum Teleportation) & Mã hóa siêu đặc (Superdense Coding) — Kết hợp cặp rối Bell (#2) và phép đo giữa mạch (#4) để truyền thông tin.
6. Trò chơi lượng tử CHSH (Kiểm chứng bất đẳng thức Bell) — Dùng cặp rối Bell (#2) và cổng xoay RY để vượt trần xác suất $75\%$ của vật lý cổ điển.
7. Phân phối khóa lượng tử (BB84 & E91) — Ứng dụng đo trên hai cơ sở không trực giao ($Z, X$) và định lý No-Cloning vào bảo mật.Giai đoạn 2: Thuật toán Oracle / Hộp đen cổ điển

### Thuật toán Oracle / Hộp đen cổ điển
8. Thuật toán Deutsch — Bài toán 1-bit đơn giản nhất kết hợp chồng chập (#1) và Phase Kickback (#3).
9. Thuật toán Deutsch–Jozsa — Mở rộng thuật toán Deutsch (#8) lên $n$ qubit với biến đổi $H^{\otimes n}$.
10. Thuật toán Bernstein–Vazirani — Dùng cùng khung mạch Deutsch–Jozsa (#9) để khôi phục chuỗi bí mật $s$ sau 1 truy vấn.
11. Thuật toán Simon — Nâng cấp lên hàm 2-1 có chu kỳ $s$, kết hợp giao thoa lượng tử với giải hệ tuyến tính trên $\mathbb{F}_2$.

### Kỹ thuật thiết kế & Biên dịch mạch
12. Tính toán thuận nghịch & Xóa rác (Reversible Computing, Uncomputation & Quantum Adders) — Tự dựng mạch số học (CX, CCX) và xóa qubit phụ trợ về $\vert{}0\rangle$ để không phá hỏng giao thoa.
13. SWAP Test & Hadamard Test — Dùng 1 qubit phụ trợ để đo trực tiếp độ chồng lấp $\vert{}\langle \psi\vert{}\phi\rangle\vert{}^2$ hoặc giá trị kỳ vọng $\langle\psi\vert{}U\vert{}\psi\rangle$.
14. Phân rã cổng Unitary tổng quát (ZYZ Decomposition, Định lý Barenco, phân rã Toffoli) — Biến mọi ma trận Unitary thành chuỗi cổng cơ bản RZ, RY, CX.
15. Biên dịch mạch & Đánh giá nhiễu phần cứng (Transpilation & Benchmark A/B) — Tối ưu độ sâu mạch và đo suy giảm độ trung thực trên các FakeBackend.

### Khuếch đại biên độ & Bước đi ngẫu nhiên
16. Thuật toán tìm kiếm Grover (Grover's Search) — Dùng Phase Kickback (#3) và bộ phản xạ Diffuser để tăng tốc tìm kiếm lên $O(\sqrt{N})$.
17. Tổng quát hóa Khuếch đại biên độ (Amplitude Amplification) — Mở rộng Grover (#16) cho một quy trình chuẩn bị trạng thái $\mathcal{A}$ bất kỳ.
17. Pha loãng không gian (Space Dilution) - Thật ra nằm trong 17. nhưng mà hay quá nên viết thành 1 bài riêng. 
18. Quantum Walks (Bước đi ngẫu nhiên lượng tử rời rạc & liên tục) — Dùng thanh ghi đồng xu và toán tử dịch chuyển để lan truyền nhanh trên đồ thị.

### Biến đổi Fourier & Ước lượng pha
19. Quantum Fourier Transform (QFT) & Approximate QFT — Chuyển trạng thái sang miền tần số bằng mạng cổng H, CP và SWAP.
20. Phép cộng lượng tử miền tần số (Draper Quantum Adder) — Cộng số nguyên trực tiếp bằng góc xoay pha ngay sau bước QFT (#19).21. Quantum Phase Estimation (QPE) — Kết hợp chuỗi $C\text{-}U^{2^k}$ (#3) và $\text{QFT}^\dagger$ (#19) để trích xuất pha trị riêng.
22. Iterative QPE (Kitaev's Phase Estimation) — Thay $t$ qubit đếm của QPE (#21) bằng 1 qubit duy nhất nhờ phép đo giữa mạch (#4).
23. Quantum Counting (Đếm lượng tử) — Đưa toán tử lặp Grover (#16) vào làm cổng $U$ bên trong QPE (#21) để đếm số nghiệm $M$.
24. Quantum Amplitude Estimation (QAE) — Kết hợp Khuếch đại biên độ (#17) và QPE (#21) để tăng tốc lấy mẫu Monte Carlo.
25. Thuật toán Shor (Phân tích thừa số nguyên tố & Tìm chu kỳ modulo) — Ghép QPE (#21) với mạch nhân modulo thuận nghịch (#12) và thuật toán liên phân số.

### Thuật toán biến phân & Học máy lượng tử (NISQ)
26. Thiết kế Ansatz & Quy tắc Parameter-Shift Rule — Dựng mạch xoay tham số và tính đạo hàm chính xác bằng cách dịch góc $\pm \frac{\pi}{2}$.
27. VQE (Variational Quantum Eigensolver) — Tìm năng lượng trạng thái cơ bản bằng cách kết hợp Ansatz (#26) với bộ tối ưu cổ điển.
28. QAOA (Quantum Approximate Optimization Algorithm) — Biến thể của VQE (#27) giải bài toán tối ưu tổ hợp (Max-Cut, Ising/QUBO).
29. Variational Quantum Simulation (VQS / Nguyên lý biến phân McLachlan) — Cập nhật trực tiếp tham số góc xoay (#27) để mô phỏng động lực học theo thời gian.
30. Quantum Neural Networks (QNN), Quantum Kernel & Hiện tượng Barren Plateaus — Huấn luyện mô hình học máy lượng tử bằng Parameter-Shift (#26) và SWAP/Hadamard Test (#13).

### Sửa lỗi lượng tử & Giảm thiểu nhiễu
31. Giảm thiểu nhiễu lượng tử (Error Mitigation: ZNE, PEC, Readout Mitigation) — Kỹ thuật hậu xử lý khử nhiễu phần cứng dựa trên dữ liệu benchmark (#15).
32. Đo hội chứng lỗi (Syndrome Measurement) & Mã lặp 3-qubit (Bit-flip / Phase-flip) — Dùng qubit phụ trợ phát hiện lỗi lật bit hoặc lật pha mà không làm sụp đổ dữ liệu.
33. Mã Shor 9-qubit — Lồng ghép hai lớp mã lặp 3-qubit (#32) để sửa đồng thời mọi lỗi 1-qubit bất kỳ.
34. Mã Steane (7-qubit CSS Code) & Cổng ngang (Transversal Gates) — Xây dựng mã sửa lỗi đối xứng từ mã Hamming cổ điển và khái niệm Stabilizer.
35. Surface Code & Topological Codes (Toric Code, Color Code) — Mã hóa qubit logic trên lưới 2D lân cận bằng phép đo hội chứng ổn định (#32).

### Mô phỏng vật lý & Đại số tuyến tính nâng cao
36. Mô phỏng tiến hóa thời gian bằng phân rã Lie–Trotter–Suzuki & qDRIFT — Xấp xỉ $e^{-iHt}$ thành chuỗi cổng xoay chuỗi Pauli khi các số hạng không giao hoán.
37. Linear Combination of Unitaries (LCU) & Chuỗi Taylor cắt cụt — Tổng hợp tổ hợp tuyến tính các toán tử Unitary bằng cặp cổng PREPARE và SELECT.
38. Thuật toán HHL (Harrow–Hassidim–Lloyd) — Giải hệ tuyến tính $Ax = b$ bằng cách ghép QPE (#21), mô phỏng Hamiltonian (#36) và Uncomputation (#12).
39. Quantum Walk (Szegedy) & Qubitization / Block-Encoding — Nhúng ma trận bất kỳ vào khối Unitary lớn bằng LCU (#37) và bước đi lượng tử (#18).
40. Quantum Singular Value Transformation (QSVT) & Quantum Signal Processing (QSP) — Khung lý thuyết tối hậu biến đổi đa thức giá trị kỳ dị trên Block-Encoding (#39), thống nhất cả Grover, QPE và HHL.

---

## Cài đặt

Hướng dẫn từng bước để chạy local.

### 1. Yêu cầu hệ thống

* **Python:** Phiên bản `3.10` – `3.12` (khuyên dùng)
* **Trình quản lý gói:** `pip` phiên bản mới nhất
* **IDE gợi ý:** VS Code (kèm extension *Python* và *Jupyter*) hoặc JupyterLab

### 2. Hướng dẫn cài đặt môi trường

Clone repo về máy:

```bash
git clone https://github.com/TgX-2/qiskit.git
cd qiskit
```

Khởi tạo và kích hoạt `.venv`:

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windoes
.venv\Scripts\activate
```

Cài đặt một số thư viện cần thiết:

```bash
pip install qiskit qiskit-aer qiskit-ibm-runtime matplotlib pylatexenc
```

### 3. Chạy thử

Nếu bạn thích xem như web thì:

```bash
index.html
```

Muốn xem trên Jupyter Lab:

```bash
jupyter notebook
```

---

## Đóng góp

Mọi lỗi sai trong file đều là do tôi cố ý ;) 

Nếu bạn phát hiện ra, hãy pullrequest:

1. Fork dự án này.
2. Tạo nhánh mới (`git checkout -b wrong/new`).
3. Commit thay đổi (`git commit -m 'toi phat hien thay loi sai nay'`).
4. Push lên nhánh (`git push origin wrong/new`).
5. Mở Pull Request.

---

