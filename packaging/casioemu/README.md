# CasioEmuMsvc cho CachyOS / Arch Linux x86_64

Workflow `Build CasioEmuMsvc (CachyOS / Arch Linux)` dùng runner GitHub thường
`ubuntu-24.04` với container `archlinux:base-devel`. Mã nguồn lấy từ
`telecomadm1145/CasioEmuMsvc`, mặc định nhánh `stable`; commit thực tế được
ghi trong `SOURCE_COMMIT.txt`. Các submodule giữ nguyên commit upstream.

Bản mở rộng tính năng áp dụng `linux-features.patch` trước khi build. Xem
`FEATURES.md` để biết tính năng được bật và các phần cần port/khóa dịch vụ.
Menu Tools/Diagnostics nằm trong debugger sau khi mở model.
MCP debugger đã được port và bật trên Linux. Sau khi mở model, kết nối client
Streamable HTTP tới http://127.0.0.1:3001/mcp; kiểm tra bằng
curl http://127.0.0.1:3001/health. Xem FEATURES.md để lấy cấu hình JSON.

Giải nén artifact, mở terminal tại thư mục vừa giải nén và cài bằng:

```sh
sudo pacman -Syu
sudo pacman -U ./casioemu-msvc-*.pkg.tar.zst
```

Chạy `casioemu` hoặc chọn CasioEmuMsvc trong menu ứng dụng. Dữ liệu cá nhân,
models và cài đặt nằm trong `${XDG_DATA_HOME:-$HOME/.local/share}/casioemu-msvc`.
Gói không kèm ROM máy tính; thêm ROM/model của bạn trong giao diện ứng dụng.

Build được kiểm tra bằng cách cài gói, kiểm tra thư viện với `ldd` và chạy
giao diện 20 giây dưới Xvfb, sau đó gọi các tool MCP trên model tổng hợp đang
pause, gồm đọc/ghi thanh ghi, bộ nhớ, breakpoints, snapshots và single step.
Chưa kiểm thử mô phỏng
với ROM hay GPU/Wayland trên máy thực. Log được đính kèm artifact.

Để build lại, vào Actions, chọn workflow trên, bấm Run workflow và nhập
nhánh, tag hoặc commit upstream vào `source_ref`.
Có thể bật `single_window` để dùng bố cục debugger chung cửa sổ; mặc định là
cửa sổ debugger riêng. Gói kèm `casioemu-luacvtcf model.lua config.bin`.
Có thêm `casioemu-rompacker pack ten-goi.rompack thu-muc-model` và
`casioemu-rompacker unpack ten-goi.rompack thu-muc-dich`.
