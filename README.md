# qiskit-lab

Môi trường thực hành, mô phỏng mạch lượng tử và thử nghiệm các thuật toán lượng tử sử dụng **Qiskit**.

## Yêu cầu hệ thống

* **Python:** Phiên bản `3.10` – `3.12` (khuyên dùng)
* **Trình quản lý gói:** `pip` phiên bản mới nhất
* **IDE gợi ý:** VS Code (kèm extension *Python* và *Jupyter*) hoặc JupyterLab

\---

## Hướng dẫn cài đặt môi trường

### 1\. Clone repository

```bash
git clone https://github.com/TgX-2/qiskit-lab.git
cd qiskit-lab
```

### 2\. Tạo và kích hoạt môi trường ảo (`.venv`)

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```

*(Nếu gặp lỗi Execution Policy, chạy `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` rồi thử kích hoạt lại).*

**Windows (Command Prompt - CMD):**

```cmd
python -m venv .venv
.venv\\Scripts\\activate
```

**macOS / Linux / WSL:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3\. Nâng cấp `pip` và cài đặt thư viện

Nếu dự án đã có sẵn file `requirements.txt`:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Nếu cài đặt mới từ đầu cho môi trường Qiskit:

```bash
python -m pip install --upgrade pip
pip install qiskit qiskit-aer qiskit-ibm-runtime matplotlib pylatexenc ipykernel jupyter
```

> \*\*Lưu ý:\*\* Gói `pylatexenc` là bắt buộc nếu bạn muốn vẽ mạch lượng tử bằng Matplotlib (`circuit.draw("mpl")`).

### 4\. Đăng ký Kernel cho Jupyter Notebook

Để chạy các file `.ipynb` trên môi trường `.venv` vừa tạo:

```bash
python -m ipykernel install --user --name=qiskit-lab --display-name "Python (qiskit-lab)"
```

\---

## Kiểm tra cài đặt

Chạy nhanh đoạn lệnh sau trong terminal để xác nhận Qiskit và bộ mô phỏng Aer hoạt động bình thường:

```bash
python -c "import qiskit, qiskit\_aer; print('Qiskit:', qiskit.\_\_version\_\_); print('Aer:', qiskit\_aer.\_\_version\_\_)"
```

\---

## Quản lý thư viện khi cập nhật dự án

* **Lưu danh sách thư viện hiện tại:**

```bash
  pip freeze > requirements.txt
  ```

* **Thoát khỏi môi trường ảo sau khi làm việc xong:**

```bash
  deactivate
  ```

