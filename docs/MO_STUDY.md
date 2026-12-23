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
| Xe đào quặng | Có tiếng máy | Câm | `ROMinerMove` |
| Flak Cannon | Nhìn xa 10 ô | 5 ô, trong khi Patriot 10 | 10 ô |
| Hàng đợi sản xuất | 49 | 29 | 49 |
| Số điểm đặt đường đi | 25 | 15 | 25 |

Máu, giá, tốc độ, sát thương không đổi.

## Đã xem và không lấy
- Quân hàm "riêng" của MO phần lớn là file rỗng để ẩn, không phải hình mới.
- Khói đuôi của máy bay trúng đạn: Ares đã tự bật, MO còn tắt đi.
- `Bounty`, `VehicleThief`, `CanBeReversed`, `EMP.Threshold`: cho cơ chế riêng của MO.
- `ExtraUnitLight` 0,08 (mod 0,2): màu xe của mình pha theo ánh sáng gốc.

## Nhịp giao tranh (tính trên giấy, một chọi một, giây để hạ mục tiêu)

| Cặp | MO | Mod |
|---|---|---|
| Xe tăng thường bắn xe tăng thường | 21 đến 27 | 17 đến 25 |
| Xe tăng thường bắn Flak Track | 14 đến 16 | 9 đến 11 |
| Apocalypse bắn xe tăng thường | 16 đến 17 | 9 đến 11 |
| Lính bắn lính | 10 đến 12 | 11 đến 17 |

Xe tăng đấu nhau đã đúng nhịp. Lệch rõ nhất là xe nhẹ và xe hỗ trợ quá mỏng:

| Xe | Máu MO | Máu mod |
|---|---|---|
| Flak Track | 330 | 180 |
| IFV | 275 | 200 |
| Prism Tank | 330 | 150 |
| Mirage Tank | 440 | 200 |
| V3 | 360 | 150 |

## Chờ quyết định
- Tăng máu xe nhẹ và xe hỗ trợ cho cả hai phe.
- AI đánh dồn dập hơn: MO cho AI lập đội mỗi 200 / 1250 / 2500 khung hình (khó / vừa / dễ), mod 2000 / 2500 / 3500; trần đội 100 / 75 / 50 so với 30.
- Lên cấp chậm hơn nhưng mạnh hơn: `VeteranRatio` 4,5 so với 3.
