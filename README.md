<div align="center">

# qiskit 

Mạch, thuật toán, kỹ thuật, tối ưu.

[Xem trang web](https://tgx-2.github.io/qiskit) · [Notebook](./ipynb) · [Mã Python](./code)

</div>

---

## Giới thiệu

Chủ yếu là được phát triển từ các mạch có trong sách của Quantum Computation and Quantum Information của Nielson và Chuang, sau đó cải tiến thêm các thuật toán mới.

Thật là thú vị khi thấy có những thuật toán mà mới chỉ phát triển trong những năm 202x đúng không? Dù là Vật lý lượng tử đã được 120 năm, hay gần hơn nữa là Điện toán lượng tử đã trải qua 40 năm, nhưng đến nay vẫn còn quá nhiều vấn đề chưa được giải quyết, vẫn còn nhiều thuật toán mới đang được phát triển, đó thực sự là miền đất hứa.

## Mục lục

- [Nội dung học tập](#nội-dung-học-tập)
- [Cài đặt](#cài-đặt)
- [Chạy dự án](#chạy-dự-án)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Khắc phục sự cố](#khắc-phục-sự-cố)
- [Đóng góp](#đóng-góp)

## Nội dung học tập

Các chủ đề được sắp xếp theo thứ tự tôi đề xuất, vì nó chính là thứ tự tôi viết. Thứ tự trước giúp ích cho việc hiểu các chủ đề tiếp theo, nhưng không bắt buộc đọc theo từng mục.

### A - Nền tảng
1. **Chồng chập, Cổng cơ bản 1–2 qubit & QRNG** *(Mục 8)* - Nền tảng mọi mạch lượng tử.
2. **Trạng thái vướng víu đa qubit (Bell, GHZ, W)** *(Mục 8)* - Hiểu tích tensor và `CX`.
3. **Phase Kickback** *(Mục 7)* - **Prerequisite bắt buộc** cho QPE và Hadamard Test.
4. **Mạch động & Phép đo giữa mạch (`if_test`)** *(Mục 7)* - Cần cho Iterative QPE.
5. **Tính toán thuận nghịch & Uncomputation** *(Mục 7)* - Cần khi dùng qubit phụ trợ trong LCU và HHL.
6. **SWAP Test & Hadamard Test** *(Mục 7)* - **Prerequisite bắt buộc** để đo hàm tương quan (Loschmidt Echo, OTOC).
7. **Phân rã cổng Unitary tổng quát (ZYZ, Barenco, Toffoli)** *(Mục 7)* - Hiểu chi phí cổng thực tế khi biên dịch.
8. **Biên dịch mạch & Đánh giá nhiễu phần cứng (Transpilation & Benchmark A/B)** *(Mục 7)* - Nền tảng cho Error Budgeting trên `FakeBackend`.

### B - Giao thoa pha & Nền tảng Ước lượng năng lượng
9. **Quantum Fourier Transform (QFT) & Approximate QFT** *(Mục 4)* - **Prerequisite** cho QPE.
10. **Quantum Phase Estimation (QPE)** *(Mục 4)* - Trích xuất năng lượng $E \(\lambda_H)$ từ $e^{-iHt}$.
11. **Iterative QPE (Kitaev)** *(Mục 4)* - Tiết kiệm qubit đếm khi chạy trên máy NISQ.

### C - Encoding & Đo lường
12. **Pauli Synthesis & Ordering (CNOT-ladder, Pauli Networks)** *(Mục 7)* - Tối ưu cổng `CX` trong mạch $U = \prod_k e^{-i\theta_k P_k \ P_k = \{X, Y, Z, I\}^{\otimes n}$.
   * *Appendix a:* **Gray-Synth** - $CNOT + \{R_z\}$, all-to-all.
   * *Appendix b:* **Paulihedral** - $CNOT + $\{R_x, R_y, R_z\}$, $G = (V, E)$.
   * *Appendix c:* **Rustiq** $CNOT + $\{R_x, R_y, R_z\}$, all-to-all.
13. **Pauli Grouping (QWC / FC) & Classical Shadows** *(Mục 7)* - Tối ưu cổng `CX` trong mạch $U = \prod_k e^{-i\theta_k P_k \ P_k = \{X, Y, Z, I\}^{\otimes n}$ phải đo khi tính kỳ vọng $\langle H \rangle$.
14. **Đo hàm tương quan thời gian (Loschmidt Echo, Green's functions, OTOC)** *(Mục 7)* - Đại lượng vật lý chuẩn để đánh giá chất lượng mô phỏng.
15. **Boson-to-Qubit Encodings (Unary, Binary, Gray code)** *(Mục 7)* - *(Thực hành ngay với **Mô hình Jaynes–Cummings**)*.
16. **Fermion-to-Qubit Mappings (Jordan–Wigner, Parity, Bravyi–Kitaev)** *(Mục 7)* - *(Cần cho **Fermi–Hubbard**, **Phân tử $H_2$** và **SYK**)*.
17. **Quantum State Preparation (Isometry, Adiabatic, QET/QSVT filter)** *(Mục 7)* - Hiểu chi phí thực của hộp $V_\psi$.

### D - Mô phỏng Hamiltonian cốt lõi & Giảm thiểu nhiễu (NISQ)
18. **Lie–Trotter–Suzuki Decomposition (bậc 1, 2, 2k)** *(Mục 1)* - Trụ cột tất định *(benchmark với **TFIM** và **Heisenberg**)*.
19. **Error Budgeting (Algorithmic vs. Hardware Error)** *(Mục 2)* - Tìm điểm uốn tối ưu $r^*$ của số bước Trotter trên `FakeBackend`.
20. **Error Mitigation (ZNE, PEC, Readout, Pauli Twirling, DD)** *(Mục 2)* - Khử nhiễu phần cứng khi mô phỏng trên máy thật / `FakeBackend`.
21. **qDRIFT & qSWIFT** *(Mục 1)* - Trụ cột lấy mẫu ngẫu nhiên *(so sánh với Trotter trên **SYK** và **Hóa học lượng tử**)*.
22. **Multi-Product Formulas (MPF - bản ngoại suy cổ điển)** *(Mục 1)* - Giảm sai số bậc thấp mà không tăng độ sâu quá lớn.

### E - Nhánh Biến phân & Thời gian ảo (Bổ trợ cho tìm trạng thái cơ bản)
23. **Thiết kế Ansatz & Parameter-Shift Rule** *(Mục 3)* - Cần cho VQE và VQS.
24. **VQE (Variational Quantum Eigensolver)** *(Mục 3)* - Tìm trạng thái cơ bản trên mạch nông *(thử với **TFIM** / **$H_2$**)*.
25. **QITE & QLanczos** *(Mục 3)* - Tiến hóa thời gian ảo, tránh bẫy gradient của VQE.
26. **VQS (McLachlan & TDVQA)** *(Mục 3)* - Mô phỏng động lực học thời gian thực bằng mạch nông.

### F - Mô phỏng Nâng cao & Chịu lỗi (FTQC)
27. **Linear Combination of Unitaries (LCU) & Chuỗi Taylor** *(Mục 1)* - **Prerequisite** cho MPF bản lượng tử, Qubitization và Composite Simulation.
28. **Multi-Product Formulas (MPF - bản LCU)** *(Mục 1)* - Ghép kết hợp lượng tử bằng LCU.
29. **Biên dịch lai (Composite / Hybrid Simulation, qFLO / qFlow)** *(Mục 1)* - Kết hợp tối ưu Trotter + qDRIFT + MPF + LCU.
30. **Hệ phụ thuộc thời gian (Dyson Series, Magnus & Interaction Picture)** *(Mục 1)* - Mở rộng sang $H(t)$.
31. **Phân rã độ sâu cố định (CSD & Cartan / KAK Decomposition)** *(Mục 1)* - Tối ưu đặc biệt cho hệ spin 1D đại số Lie đóng.
32. **Tổng quát hóa Khuếch đại biên độ (Amplitude Amplification)** *(Mục 5)* & **Fixed-Point Quantum Search** *(Mục 5)* - Tăng xác suất *post-selection* cho LCU/HHL và làm cầu nối sang QSP.
33. **Thuật toán HHL** *(Mục 1)* - Ứng dụng kết hợp QPE + mô phỏng $e^{iAt}$ + Uncomputation.
34. **Quantum Walk (Szegedy) & Qubitization / Block-Encoding** *(Mục 1)* - Nhúng ma trận không Unitary để mô phỏng tối ưu.
35. **QSVT & QSP** *(Mục 1)* - Khung lý thuyết tối hậu thống nhất toàn bộ đại số tuyến tính lượng tử.
36. **Đo hội chứng lỗi (Mã lặp 3-qubit)** & **Gottesman–Knill / Magic State Distillation** *(Mục 2)* - Hiểu ước lượng tài nguyên *T-count / T-depth* trên máy FTQC.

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

