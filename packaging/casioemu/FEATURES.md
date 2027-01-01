# Hồ sơ tính năng Linux mở rộng

Rà soát toàn bộ cây nguồn được Git quản lý tại upstream
`5531a6e2c1d2642f886345b6d9bad80d2ac1b864` (stable). Workflow lưu commit thực tế,
bản vá, cache CMake và danh sách các công tắc trong nguồn cùng artifact. Bản vá
phải áp dụng sạch; upstream đổi cấu trúc sẽ làm build dừng để rà soát lại.

| Thành phần | Kết quả trong bản này | Vị trí nguồn upstream |
| --- | --- | --- |
| AVIF, WebP, JPEG XL, TIFF | Bật cả build lẫn IMG_Init; bắt buộc có thư viện, kiểm tra giải mã ảnh | CMakeLists.txt; src/casioemu.cpp |
| PNG/JPEG/BMP/GIF/LBM/PCX/PNM/QOI/SVG/TGA/XCF/XPM/XV; lưu PNG/JPEG | Giữ bật; kiểm tra cache CMake | SDL_image/CMakeLists.txt |
| Ghi thanh ghi Keyboard/KI | Bật CASIOEMU_ENABLE_KEYBOARD_KI_WRITE cho Linux | src/Peripheral/Keyboard.cpp |
| FakeSdCard trên SPI | Bật với phần cứng có ISpiProvider và có sdcard.img; sửa vòng đời, trạng thái ghi và kiểm tra giới hạn block | src/Chipset/Chipset.cpp; src/Peripheral/SD/FakeSdCard.h |
| Auto Tint | Mặc định bật cho cấu hình mới; cấu hình cá nhân đã lưu vẫn được tôn trọng | src/Gui/ThemeManager.h |
| Địa chỉ, hex, phần ảo của biến; xem trước dữ liệu hex | Mặc định bật; vẫn có thể tắt trong UI | src/Gui/VariableWindow.cpp; src/Gui/hex.hpp |
| Debugger, disassembler, thanh ghi, breakpoints, labels, hex/RAM/ROM, phân tích lời gọi, injector, ROP compiler, snapshots, bitmap, QR, file system 5800P | Đã được build; thêm menu Tools để mở lại mọi cửa sổ phù hợp model | src/Config.hpp; src/Gui/Ui.cpp |
| ImGui demo/metrics và Sentry feedback | Đưa vào menu Diagnostics; feedback chỉ gửi khi người dùng bấm Submit | src/Gui/Ui.cpp |
| Discord RPC, crash reporting, libsecret, RAM persistence, SVG models, cập nhật, screenshot, mirror, LCD temporal/history, buzzer | Giữ bật chức năng sẵn có theo phần cứng; libsecret bắt buộc được phát hiện | src/Config.hpp; src/Peripheral; src/StartupUi; src/Ext |
| Quay video và hộp thoại chọn tệp | Bổ sung ffmpeg, zenity và xdg-utils vào phụ thuộc gói | src/Peripheral/ScreenOutput.cpp; src/Ext/SysDialog.cpp |
| Chuyển model.lua thành config.bin | Build và đóng gói casioemu-luacvtcf; sửa đường dẫn include cũ; chạy thử chuyển cấu hình tổng hợp | lua_config_convert |
| RomPacker CLI | Bổ sung target Linux casioemu-rompacker, dùng mã nguồn upstream; kiểm tra đóng/mở gói dữ liệu tổng hợp | RomPacker/RomPacker.cpp |
| MCP debugger | Port sang Linux: build plugin .so, loader dlopen/dlsym, dừng HTTP/SSE trước khi hủy emulator; kiểm thử giao thức và debugger | McpPlugin; src/Plugin/PluginMan.cpp |
| SINGLE_WINDOW | Có input single_window trong Run workflow; mặc định OFF để dùng debugger cửa sổ riêng. Hai bố cục là lựa chọn thay thế | src/Config.hpp; src/Gui/Ui.cpp |

Các đường dẫn `src/` trên thuộc thư mục `CasioEmuMsvc/`.

## Những phần không có công tắc bật cho Linux

- Python, Cw2tools và ExamplePlugin vẫn dùng mã Win32/DLL/MSVC. Cw2tools GUI dùng WPF/.NET Windows. Loader Linux và MCP đã được port riêng; điều này không chuyển đổi các plugin Windows còn lại thành plugin Linux.
- JitU8: mã thử nghiệm được biên dịch nhưng không được CPU gọi; không có tùy chọn kích hoạt. Ép macro Windows không tạo được JIT Linux hoạt động.
- Lua startup script: RunStartupScript/SetupLuaAPI trong Emulator.cpp là stub. Tool chuyển cấu hình Lua được cung cấp riêng.
- Online Models UI/client có trong binary nhưng xác thực dịch vụ cần build key và server signing public key hợp lệ do bên vận hành cấp. Workflow này không có các khóa đó; không bỏ qua xác thực.
- WebAssembly/core-web/debug source map, Android vibration và Windows crash hooks là các target/nền tảng khác.
- SDL/AsmJit/Sentry test suites, samples, legacy/trash, nút cố ý gây crash và _BIN_DBG là mã kiểm thử/chẩn đoán phát triển, không phải chức năng ứng dụng bị khóa.
- Các biến trạng thái như paused, recording, breakWhenHit, factory_test, headless, strict_memory, lowPerformanceMode, real_hardware và hardware_id không được đổi hàng loạt: chúng phụ thuộc thao tác/model và có thể loại trừ nhau. Bật mọi boolean sẽ làm sai mô phỏng.

## Sử dụng

Menu Tools/Diagnostics xuất hiện trong debugger sau khi mở model. Nếu đã có cấu
hình cũ, bật Auto Tint ở Theme; build không ghi đè lựa chọn cá nhân. Đặt ảnh thẻ
SD của bạn tại thư mục dữ liệu ứng dụng với tên sdcard.img (bội số 512 byte, tối
thiểu 512 KiB). FakeSdCard là mô phỏng thử nghiệm, chưa được snapshot lưu trạng
thái giao dịch SPI; sao lưu ảnh trước khi dùng.

### MCP trên Linux

Plugin được cài cạnh binary tại
/usr/lib/casioemu-msvc/CasioEmuMsvc.Plugin.McpPlugin.so. Mở model trong ứng dụng
để MCP bắt đầu lắng nghe; màn hình chọn model chưa khởi động máy chủ MCP.
Máy chủ chỉ bind 127.0.0.1:3001, giữ nguyên các tool debugger của upstream.
Cấu hình client hỗ trợ Streamable HTTP:

~~~json
{
  "mcpServers": {
    "casioemu": {
      "url": "http://127.0.0.1:3001/mcp"
    }
  }
}
~~~

Kiểm tra máy chủ bằng curl http://127.0.0.1:3001/health. Chỉ mở một phiên
emulator dùng MCP tại một thời điểm vì cổng cố định là 3001. MCP có quyền thay
đổi trạng thái, thanh ghi, bộ nhớ và snapshots của model đang mở.
Loader mặc định tìm plugin cạnh executable, có thể chỉ định thư mục khác bằng
CASIOEMU_PLUGINS_DIR. Plugin phải được build cùng phiên bản API/compiler/STL;
không thể dùng DLL Windows. Thư viện được giữ trong bộ nhớ đến khi process kết
thúc vì các instruction hook còn tham chiếu mã plugin.

Không kèm ROM. CI kiểm tra codec, SPI đọc/ghi/giới hạn/vòng đời, chuyển cấu hình
Lua, cài gói, liên kết động, khởi động UI và MCP/debugger với model tổng hợp chứa
ROM toàn byte 0 đang pause. Kiểm thử MCP gồm initialize, ping, danh sách tool,
thanh ghi đọc/ghi, đọc bộ nhớ, disassembly, breakpoint, keyboard, snapshot và
single step; host kiểm thử riêng kiểm tra nạp plugin và dừng HTTP/SSE khi còn
client kết nối. Chưa kiểm thử ROM/model thật, máy
in, thiết bị âm thanh, Discord, dịch vụ online hay GPU/Wayland của máy người dùng.
