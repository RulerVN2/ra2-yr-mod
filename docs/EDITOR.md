# Trình vẽ bản đồ của mod (bản 181)

FinalAlert 2 + FA2sp bản HDM (người dùng cung cấp, vốn cấu hình cho Mental Omega), chuyển sang dữ liệu mod. Chương trình FA2/FA2sp và mix của gói **không đưa vào repo**.

## Dựng
    python3 tools/make_editor.py <FA2sp .zip> <thư mục dist của pack_mod> <thư mục ra> [--mcp]

Đưa thẳng tệp `.zip`: giải nén bằng `unzip` ở locale C làm vỡ tên script tiếng Trung (lỗi có ở bản 180).
Script công cụ được đổi tên theo `editor/script_names.json`; nội dung và hộp thoại bên trong chúng vẫn là tiếng Trung.

## Điều khiển bằng lệnh (AI / máy thử, Linux)
    python3 tools/make_editor.py <zip> <dist> <ra> --mcp
    python3 tools/run_editor.py <ra> <thư mục game>            # mở, tạo map ôn đới 80x80, bật máy chủ
    python3 tools/editor_mcp.py lua editor/roce.lua kich_ban.lua
    python3 tools/editor_mcp.py overview toan_map.png
    python3 tools/play_map.py ban_do.map <thư mục game thử> <thư mục ảnh>
    python3 tools/run_editor.py --stop

`editor/roce.lua`: `roce.rect/blob/scatter` (tô nền, tự nối viền), `roce.mirror` (đối xứng 2 người), `roce.building/unit/infantry`
(chặn ID sai và đặt chồng), `roce.clear_starts/start`, `roce.dump`.

Trình vẽ hỏi xác nhận trước một số lệnh (lưu tệp, chạy chương trình): người điều khiển đọc hộp thoại rồi tự bấm, công cụ không bấm thay.

**An toàn:** máy chủ chỉ nghe ở 127.0.0.1 nhưng trả `Access-Control-Allow-Origin: *` và nhận yêu cầu `text/plain`, nên một trang web
đang mở có thể gửi Lua tới nó khi Lua Script Terminal đang mở. Bản giao người dùng để `MCP.Enable=false`; chỉ `--mcp` trên máy thử riêng.

## Đã thử (Wine)
Tạo map, vẽ bằng `roce.lua`, lưu, chơi trong game: nền, nhà, xe, hai điểm xuất phát, MCV. Chưa thử trên Windows, chưa thử map có
vách, nước, quặng, trigger; chỉ có theater ôn đới.

## Hai lỗi đã gặp khi chơi thử
- Tile bê tông khai loại đất 11 (đường): điểm xuất phát đặt trên đó không có MCV. Bê tông nền dùng 13 như `LAT Pavement` gốc.
- Xe/nhà đặt chồng cùng ô: người chơi cũng không có MCV.
