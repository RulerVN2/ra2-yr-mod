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

## Đơn vị mới (bản 171)
Ý tưởng, tên, tranh và phần lớn hình từ các gói của chủ mod (bản V2 được ưu tiên). Mốc so sánh là đơn vị cùng vai của phe Epsilon trong Mental Omega; chỉ lấy số làm mốc, không lấy hình hay tiếng.

| Đơn vị | ID | Giá / máu | Vai | Mốc MO |
|---|---|---|---|---|
| Crossbowman | `YXBOW` | 250$ / 150 | lính: tên xuyên giáp, tự đổi tên nổ để bắn máy bay | Archer 200$ / 150 |
| Scorpio Stinger | `YSCOR` | 600$ / 300 | xe diệt bộ binh, chở 1 lính; chở kỹ sư thì thành xe sửa | Stinger 550$ / 330 |
| Omen Siege Craft | `YOMEN` | 1750$ / 400 | tàu bay bắn chùm 7 hạt, cần Battle Lab | Basilisk 1750$ / 360 |
| Nautilus | `BSUB` (hình `YNAUT`) | 2000$ / 1000 | thay Boomer: ngư lôi đôi và mìn từ 150$ | Nautilus 2000$ / 1000 |
| Erebus | `YEREB` | 2800$ / 1000 | tàu công thành, tầm 21 (tối thiểu 7), chỉ phá nhà | Resheph 2800$ / 950 |

- Erebus không tự bắn: phải ra lệnh tấn công công trình. Quả cầu tâm linh bay chậm và bắn hạ được.
- Mìn từ: giữ Ctrl rồi bấm ô nước trống cạnh tàu. Mìn tự mất sau một thời gian.
- Nautilus không còn bắn tên lửa lên bờ. AI và bản đồ cũ dùng Boomer để đánh công trình trong đất liền sẽ không còn tác dụng đó.
- Omen: đơn vị jumpjet không tháp pháo phải có `OmniFire=yes` và không được đặt `MobileFire=no`, nếu không chỉ bắn một phát rồi treo trên mục tiêu (đã thử trong game).
- AI: bốn đội mới (nỏ, Scorpio, Omen, Erebus). Chưa xem AI thật sự mua trong trận.
- Chưa có xác xe, chưa thử cân bằng kỹ.

## Đổi hình đơn vị cũ (bản 171)
- Mastermind, Floating Disc, Chaos Drone: hình mới hoàn toàn (`assets/yuri/mind`, `disk`, `caos`).
- Lasher, Gatling Tank, Magnetron: bản vẽ lại dựa trên model gốc của game, **chỉ nằm trong bản cài, không đưa vào repo** (`ltnk*`, `ytnk*`, `tele*`). `artmod.ini` chỉ giữ điểm bắn mới.
- `tools/fix_yxbow.py`: làm sáng chân và gọt bóng của sprite Crossbowman.

Kiểm tra: `tests/test_yuri.py`.
