<div align="center">
<h1>qiskit</h1>
</div>

## Giới thiệu 

Mạch, thuật toán, kỹ thuật, tối ưu.

<div>
Xem bản web ở đây: <a style="text-decoration: none !important; border-bottom: none !important;" href="https://tgx-2.github.io/qiskit">web</a>.
</div>


---

## Nội dung chính

Khuyến khích đọc theo lộ trình này để từ khó đến dễ, từ cái trước đến cái sau để cho đỡ bị hai cái đá nhau.

### A — Nền tảng
1. **Chồng chập, Cổng cơ bản 1–2 qubit & QRNG** *(Mục 8)* — Nền tảng mọi mạch lượng tử.
2. **Trạng thái vướng víu đa qubit (Bell, GHZ, W)** *(Mục 8)* — Hiểu tích tensor và `CX`.
3. **Phase Kickback** *(Mục 7)* — **Prerequisite bắt buộc** cho QPE và Hadamard Test.
4. **Mạch động & Phép đo giữa mạch (`if_test`)** *(Mục 7)* — Cần cho Iterative QPE.
5. **Tính toán thuận nghịch & Uncomputation** *(Mục 7)* — Cần khi dùng qubit phụ trợ trong LCU và HHL.
6. **SWAP Test & Hadamard Test** *(Mục 7)* — **Prerequisite bắt buộc** để đo hàm tương quan (Loschmidt Echo, OTOC).
7. **Phân rã cổng Unitary tổng quát (ZYZ, Barenco, Toffoli)** *(Mục 7)* — Hiểu chi phí cổng thực tế khi biên dịch.
8. **Biên dịch mạch & Đánh giá nhiễu phần cứng (Transpilation & Benchmark A/B)** *(Mục 7)* — Nền tảng cho Error Budgeting trên `FakeBackend`.

### B — Giao thoa pha & Nền tảng Ước lượng năng lượng
9. **Quantum Fourier Transform (QFT) & Approximate QFT** *(Mục 4)* — **Prerequisite** cho QPE.
10. **Quantum Phase Estimation (QPE)** *(Mục 4)* — Trích xuất năng lượng $E$ từ $e^{-iHt}$.
11. **Iterative QPE (Kitaev)** *(Mục 4)* — Tiết kiệm qubit đếm khi chạy trên máy NISQ.

### C — Encoding & Đo lường
12. **Pauli Synthesis & Ordering (CNOT-ladder, Pauli Networks)** *(Mục 7)* — Biến $e^{-i\theta P}$ thành mạch tối ưu `CX`.
13. **Pauli Grouping (QWC / FC) & Classical Shadows** *(Mục 7)* — Giảm số mạch phải đo khi tính kỳ vọng $\langle H \rangle$.
14. **Đo hàm tương quan thời gian (Loschmidt Echo, Green's functions, OTOC)** *(Mục 7)* — Đại lượng vật lý chuẩn để đánh giá chất lượng mô phỏng.
15. **Boson-to-Qubit Encodings (Unary, Binary, Gray code)** *(Mục 7)* — *(Thực hành ngay với **Mô hình Jaynes–Cummings**)*.
16. **Fermion-to-Qubit Mappings (Jordan–Wigner, Parity, Bravyi–Kitaev)** *(Mục 7)* — *(Cần cho **Fermi–Hubbard**, **Phân tử $H_2$** và **SYK**)*.
17. **Quantum State Preparation (Isometry, Adiabatic, QET/QSVT filter)** *(Mục 7)* — Hiểu chi phí thực của hộp $V_\psi$.

### D — Mô phỏng Hamiltonian cốt lõi & Giảm thiểu nhiễu (NISQ)
18. **Lie–Trotter–Suzuki Decomposition (bậc 1, 2, 2k)** *(Mục 1)* — Trụ cột tất định *(benchmark với **TFIM** và **Heisenberg**)*.
19. **Error Budgeting (Algorithmic vs. Hardware Error)** *(Mục 2)* — Tìm điểm uốn tối ưu $r^*$ của số bước Trotter trên `FakeBackend`.
20. **Error Mitigation (ZNE, PEC, Readout, Pauli Twirling, DD)** *(Mục 2)* — Khử nhiễu phần cứng khi mô phỏng trên máy thật / `FakeBackend`.
21. **qDRIFT & qSWIFT** *(Mục 1)* — Trụ cột lấy mẫu ngẫu nhiên *(so sánh với Trotter trên **SYK** và **Hóa học lượng tử**)*.
22. **Multi-Product Formulas (MPF — bản ngoại suy cổ điển)** *(Mục 1)* — Giảm sai số bậc thấp mà không tăng độ sâu quá lớn.

### E — Nhánh Biến phân & Thời gian ảo (Bổ trợ cho tìm trạng thái cơ bản)
23. **Thiết kế Ansatz & Parameter-Shift Rule** *(Mục 3)* — Cần cho VQE và VQS.
24. **VQE (Variational Quantum Eigensolver)** *(Mục 3)* — Tìm trạng thái cơ bản trên mạch nông *(thử với **TFIM** / **$H_2$**)*.
25. **QITE & QLanczos** *(Mục 3)* — Tiến hóa thời gian ảo, tránh bẫy gradient của VQE.
26. **VQS (McLachlan & TDVQA)** *(Mục 3)* — Mô phỏng động lực học thời gian thực bằng mạch nông.

### F — Mô phỏng Nâng cao & Chịu lỗi (FTQC)
27. **Linear Combination of Unitaries (LCU) & Chuỗi Taylor** *(Mục 1)* — **Prerequisite** cho MPF bản lượng tử, Qubitization và Composite Simulation.
28. **Multi-Product Formulas (MPF — bản LCU)** *(Mục 1)* — Ghép kết hợp lượng tử bằng LCU.
29. **Biên dịch lai (Composite / Hybrid Simulation, qFLO / qFlow)** *(Mục 1)* — Kết hợp tối ưu Trotter + qDRIFT + MPF + LCU.
30. **Hệ phụ thuộc thời gian (Dyson Series, Magnus & Interaction Picture)** *(Mục 1)* — Mở rộng sang $H(t)$.
31. **Phân rã độ sâu cố định (CSD & Cartan / KAK Decomposition)** *(Mục 1)* — Tối ưu đặc biệt cho hệ spin 1D đại số Lie đóng.
32. **Tổng quát hóa Khuếch đại biên độ (Amplitude Amplification)** *(Mục 5)* & **Fixed-Point Quantum Search** *(Mục 5)* — Tăng xác suất *post-selection* cho LCU/HHL và làm cầu nối sang QSP.
33. **Thuật toán HHL** *(Mục 1)* — Ứng dụng kết hợp QPE + mô phỏng $e^{iAt}$ + Uncomputation.
34. **Quantum Walk (Szegedy) & Qubitization / Block-Encoding** *(Mục 1)* — Nhúng ma trận không Unitary để mô phỏng tối ưu.
35. **QSVT & QSP** *(Mục 1)* — Khung lý thuyết tối hậu thống nhất toàn bộ đại số tuyến tính lượng tử.
36. **Đo hội chứng lỗi (Mã lặp 3-qubit)** & **Gottesman–Knill / Magic State Distillation** *(Mục 2)* — Hiểu ước lượng tài nguyên *T-count / T-depth* trên máy FTQC.

---

### Các mục đọc cho vui.

* **Mục 2:** `Shor 9-qubit`, `Steane 7-qubit`, `Surface Code & Topological Codes` *(tạm gác đến khi làm FTQC thực thụ)*.
* **Mục 3:** `QAOA`, `QNN`, `Quantum Kernel` *(chỉ đọc lướt khái niệm Barren Plateaus)*.
* **Mục 4:** `Draper Quantum Adder`, `Quantum Counting`, `Shor's Algorithm` *(chỉ đọc lướt bản $N=15$)*.
* **Mục 5:** `Grover's Search` bản cơ bản *(chỉ cần nắm khái niệm phản xạ khi đọc đến Amplitude Amplification)*, `Quantum Walks` rời rạc trên đồ thị, `QAE`.
* **Mục 6:** `Deutsch`, `Deutsch–Jozsa`, `Bernstein–Vazirani`, `Simon` *(nếu đã nắm Phase Kickback và $H^{\otimes n}$ rồi thì không cần học lại)*.
* **Mục 8:** `BB84 & E91`, `CHSH & Bell Inequality`, `Quantum Teleportation & Superdense Coding`.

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

