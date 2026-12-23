# Yuri

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

## Lasher Tank (ID `LTNK`): nâng cấp hình, tông tối
- Sửa trên model gốc của game: thép tối ánh tím, cạnh sáng, đường nối giáp, tấm chắn xích, loa nòng, đèn trước. Chỉ số giữ nguyên.
- Bản 2: phóng to 20%, thêm đinh tán, hộp dụng cụ, ống xả, lưới tản nhiệt phát sáng, ống phóng khói, súng máy trên nóc (chỉ trang trí), ăng-ten. Điểm bắn mới `236,0,164`.
- Tạo bằng `tools/darken_lasher.py` từ `ltnk.vxl`, `ltnktur.vxl` lấy trong `ra2md.mix` của chính người chơi.
- **Không đưa 4 file `ltnk*` vào repo** vì repo công khai và đó là file gốc của game đã sửa.
- Cài: đặt 4 file `ltnk*` cạnh `gamemd.exe`. Bỏ: xóa 4 file đó và mục `[LTNK]` trong `mod/artmod.ini`.

## Stingray Tank, Tier 1 (đang dự trữ, chưa bật)
- Thiết kế gốc của mod, lấy ý từ cá đuối: thân dẹt xòe cánh, hai thùy trước mũi, tháp giọt nước, đuôi ăng-ten. Không dùng lại hình của Lasher.
- Chỉ đổi tên và hình. Giá 700, máu 300, tốc độ, vũ khí giữ nguyên. Giọng nói vẫn là giọng cũ.
- 6.258 voxel (thân 4.968, xích 280, tháp 1.010). Xích có 8 khung chuyển động.
- Điểm bắn: `217,0,118`.
- File: 6 file `yust*` trong `assets/yuri/`. Model sinh bằng `tools/make_stingray.py`; sửa hình thì sửa script rồi chạy lại.
- Chưa thử trong game.
- Bật: chép mục trong `mod/reserve/stingray.ini` vào `mod/rulesmod.ini`; khi đó nó thay Lasher Tank.

### Làm dịu màu (`tools/calm_units.py`)
- Stingray (dự trữ): thân tối hơn cho hợp tông Yuri. Lasher không đổi.
- Chỉ đổi màu và hướng sáng, hình khối và điểm bắn giữ nguyên. File trước khi đổi nằm ở commit `561e79f`. Chưa thử trong game.
