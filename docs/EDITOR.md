# Trình vẽ bản đồ của mod (bản 180)

FinalAlert 2 + FA2sp bản HDM (người dùng cung cấp, vốn cấu hình cho Mental Omega), chuyển sang dữ liệu mod bằng:

    python3 tools/make_editor.py <thư mục FA2sp đã giải nén> <thư mục dist của pack_mod> <thư mục ra>

- Bỏ các tệp cấu hình `_MO`, log, sao lưu, lịch sử tệp của máy người dùng.
- Thêm `ModData/roce_ini.mix`, `ModData/roce_art.mix` (từ `dist/release`) và `FAData_Customized.ini`: nạp hai mix đó, khai báo 3 nền LAT để tự nối viền.
- Chương trình FA2/FA2sp và mix của gói **không đưa vào repo**.

Đã thử trong Wine: mở, tạo bản đồ ôn đới, 19 bộ ROCE có trong danh sách, ba nền tự nối viền, đặt được công trình và xe của mod.
Chưa thử trên Windows, chưa thử lưu rồi chơi bản đồ vẽ bằng trình này, chưa thử các theater khác (tile mới chỉ có ôn đới).
