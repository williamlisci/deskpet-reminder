# DeskPet Reminder 🐈

Ứng dụng desktop pet với tối đa ba chú mèo đen chạy trên màn hình và điều khiển qua system tray.

## Tính năng
- Chọn hiển thị 1, 2 hoặc 3 mèo desktop pet qua system tray
- Mỗi mèo tự đi lại ngẫu nhiên (ngồi/đi bộ/nhảy), chạy trốn khi chuột lại gần
- Điều chỉnh tốc độ di chuyển của tất cả mèo qua system tray
- Tự khởi động cùng Windows (tuỳ chọn)
- Thoát ứng dụng qua system tray; chạy nền và không chiếm taskbar

## Cài đặt (người dùng cuối)
Tải file cài đặt mới nhất tại mục [Releases](../../releases), chạy `DeskPetReminder_Setup.exe` và làm theo hướng dẫn. Ứng dụng cài đặt theo tài khoản người dùng, không yêu cầu quyền admin.

## Chạy từ source (dành cho dev)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
- Tự động cập nhật tất cả thư viện: 
```powershell
pip list --outdated --format=json | ConvertFrom-Json | ForEach-Object { pip install --upgrade $_.name }
python main.py
```
- Sau khi nâng cấp toàn bộ thư viện lên bản mới nhất, hãy nhớ chạy thử lại ứng dụng (python main.py) hoặc build fix exe để kiểm tra xem có xung đột nào xảy ra không.
- Nếu mọi thứ hoạt động ổn định, hãy cập nhật lại danh sách các thư viện vào file cấu hình bằng lệnh:
```powershell
pip freeze > requirements.txt
```

## Build .exe
```powershell
pyinstaller --name "DeskPetReminder" --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." --add-data "assets;assets" main.py
```

## Build installer (Inno Setup 7)
Mở `installer.iss` bằng Inno Setup 7 Compiler, nhấn F9 để build.

## Yêu cầu hệ thống
- Windows 11 64-bit
- Python 3.14.6 (nếu chạy từ source)

## Giấy phép
MIT.
