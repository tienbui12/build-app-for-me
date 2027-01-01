# CasioEmuMsvc cho CachyOS / Arch Linux x86_64

Workflow `Build CasioEmuMsvc (CachyOS / Arch Linux)` dùng runner GitHub thường
`ubuntu-24.04` với container `archlinux:base-devel`. Mã nguồn lấy từ
`telecomadm1145/CasioEmuMsvc`, mặc định nhánh `stable`; commit thực tế được
ghi trong `SOURCE_COMMIT.txt`. Các submodule giữ nguyên commit upstream.

Giải nén artifact, mở terminal tại thư mục vừa giải nén và cài bằng:

```sh
sudo pacman -Syu
sudo pacman -U ./casioemu-msvc-*.pkg.tar.zst
```

Chạy `casioemu` hoặc chọn CasioEmuMsvc trong menu ứng dụng. Dữ liệu cá nhân,
models và cài đặt nằm trong `${XDG_DATA_HOME:-$HOME/.local/share}/casioemu-msvc`.
Gói không kèm ROM máy tính; thêm ROM/model của bạn trong giao diện ứng dụng.

Build được kiểm tra bằng cách cài gói, kiểm tra thư viện với `ldd` và chạy
giao diện 20 giây dưới Xvfb. Đây là kiểm tra khởi động; chưa kiểm thử mô phỏng
với ROM hay GPU/Wayland trên máy thực. Log được đính kèm artifact.

Để build lại, vào Actions, chọn workflow trên, bấm Run workflow và nhập
nhánh, tag hoặc commit upstream vào `source_ref`.
