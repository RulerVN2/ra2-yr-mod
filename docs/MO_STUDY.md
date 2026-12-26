# Đối chiếu với Mental Omega

So toàn bộ file luật và art của Mental Omega 3.3.6 với mod (364 xe, 151 bộ binh, 51 máy bay, 870 vũ khí của họ). Chỉ lấy cách làm và con số để so; tên, hình, tiếng đều là của mình. `tests/test_feel.py` canh phần đã áp dụng.

## Đã áp dụng ở bản 63

| Khía cạnh | MO làm gì | Mod trước đây | Bây giờ |
|---|---|---|---|
| Xoay thân và tháp | Xe tăng 8 / 9, xe nhẹ 8 / 14, xe siêu nặng 5 / 7 | Rhino, Lasher 5 / 5, Bulldog 6 / 10: lệch phe | Cùng hạng thì bằng nhau: xe tăng 7 / 10, xe nặng 6 / 8, xe nhẹ 7 / 12, Apocalypse 5 / 7 |
| Khởi động | Mọi xe chạy ngay, không có đoạn lấy đà | Apocalypse, MCV, xe đào quặng, V3 còn ì | Chạy ngay |
| Vừa chạy vừa bắn | Flak Track, Tesla, IFV đều có | Không có | Flak Track, Tesla Groza, Bradley, IFV, Humvee |
| Tiếng trúng đạn nặng | Mọi xe tăng | Chỉ xe Mỹ và Chrono Tank | Mọi xe chiến đấu; xe Xô Viết có tiếng riêng, trầm hơn (`SVVehicleHit`) |
| Khói khi hư hại | Bốc từ nóc xe | Nhiều xe bốc từ gầm | Từ nóc xe |
| Xe nổ | Có chớp sáng hắt ra xung quanh | Không có | `ROWreckFlash`, gọi từ xác xe, không gây sát thương |
| Xe đào quặng | Có tiếng máy | Câm | `ROMinerMove` cho War Miner, Chrono Miner giữ tiếng gốc; hình và hiệu ứng: `docs/MINERS.md` |
| Flak Cannon | Nhìn xa 10 ô | 5 ô, trong khi Patriot 10 | 10 ô |
| Hàng đợi sản xuất | 49 | 29 | 49 |
| Số điểm đặt đường đi | 25 | 15 | 25 |

Máu, giá, tốc độ, sát thương không đổi.

## Đã xem và không lấy
- Quân hàm "riêng" của MO phần lớn là file rỗng để ẩn, không phải hình mới.
- Khói đuôi của máy bay trúng đạn: Ares đã tự bật, MO còn tắt đi.
- Cờ `PassiveAcquire` có ở 93% đầu đạn MO, nhưng chỉ cho lớp ngụy trang riêng của họ.
- Hơn 200 lớp giáp con: phần lớn cho anh hùng và đơn vị riêng, hoặc cho kết quả y hệt lớp gốc.
- `UnitDeathWeapon`: chỉ là hiệu ứng nổ, mod đã có hiệu ứng xác xe riêng.
- `Bounty`, `VehicleThief`, `CanBeReversed`, `EMP.Threshold`: cho cơ chế riêng của MO.
- `ExtraUnitLight` 0,08: từng bỏ qua, và đó là sai. Trong game xe sáng lóa nên từ bản 85 dùng 0,08 như MO.

## Nhịp giao tranh
Đã đưa về ngang Mental Omega ở bản 64, cùng hệ giáp, cấp bậc và AI. Xem `ARMOR.md` và `VETERANCY.md`.

Sửa lại số của bản 63: bảng cũ ghi MO "lính bắn lính 10 đến 12 giây" là sai, vì công cụ đo chưa lần theo lớp giáp con. Đúng ra là 14 đến 19 giây.

| Rhino bắn | MO | Mod trước | Bản 64 |
|---|---|---|---|
| Rhino | 24 | 19 | 25 |
| Flak Track | 15 | 9 | 15 |
| Prism Tank | 15 | 10 | 15 |
| Mirage Tank | 22 | 13 | 22 |
| Tesla Groza (MO: Tesla Cruiser) | 31 | 14 | 31 |
| Apocalypse | 60 | 39 | 60 |
| Tesla Coil | 129 | 64 | 124 |

## Vẫn khác MO, có chủ ý
- AI không xây tường: dễ tự nhốt xe của mình với bộ kịch bản gốc.
- Prism Tank tầm 10 (MO 13,5), V3 tầm 18 (MO 20).
- Lính đi chậm hơn MO: đổi tốc độ phải làm lại nhịp bước chân.
