# Công trình phe Đồng minh

## Air Force Command HQ (hình `GAAFHQ`)
- Thay hình cho cả hai bản: Mỹ (ID `AMRADR`) và các nước Đồng minh khác (ID `GAAIRC`). Chỉ đổi `Image`, nên giá, máu, radar, 4 chỗ đáp và lính dù của Mỹ giữ nguyên.
- Lớp hình: công trình `ggafhq`, sân đỗ `ggafhqbb`, radar quay `ggafhq_a`, đèn `ggafhq_b`, dựng `ggafhqmk`, cameo `afhqicon`.
- So với gói gốc: hết lỗi màu phe loang thành nâu đỏ; sân đỗ bỏ vạch vụn, số ô lớn hơn, một vạch vàng ở giữa; cửa nhà chứa sáng đèn dưới mái che màu phe (tắt khi công trình hư hại). Dáng, kích thước, vị trí đáp và cameo giữ nguyên.
- Hoạt cảnh xây: tháp mọc dần theo độ cao trong giàn giáo, có cần cẩu; lắp ăng-ten và radar sau cùng. Có xe kéo máy bay trước cửa nhà chứa, đèn đỏ chớp ở đầu hai cánh.
- Dựng lại: `node tools/airforce_hq/build.js <thư mục tạm>`, rồi lọc từng file bằng `python3 tools/vanilla_grade.py <palette.json> <vào.shp> <ra.shp>` vào `assets/allied`.
- **Bản sân bay 4x4** (cách bố trí tham khảo Mental Omega, hình tự dựng): chiếm 4x4 ô thay cho 3x2. Cột sau là tháp và nhà chứa vòm; ba cột trước là hai đường băng, mỗi đường 2 chỗ đậu. `DockingOffset` trong art phải khớp `LANE` và `DOCK` trong `hq.js`. Áp dụng cho mọi nước Đồng minh vì chung hình.
- F-22 dài 70 đơn vị (trước là 50), hai tên lửa dưới mỗi cánh, FLH tính lại. Harrier và Black Eagle vẫn cỡ gốc.
- Chưa thử trong game.

## Orbital Uplink (ID `USORBT`, hình `GAORBT`)

Thay Spy Satellite Uplink của riêng America; các nước Đồng Minh khác vẫn dùng công trình gốc. Không còn mở toàn bản đồ.

| | |
|---|---|
| Cần | Allied Construction Yard + Air Force Command |
| Giá, điện, máu | 1.500, -100, 800; 2 x 2 ô, mỗi người chơi một trạm |
| Mở khóa | Apache; cùng Battle Lab mở M1 Abrams, PeaceTrooper, Laser Tech Center |
| Orbital Scan | Hồi 3 phút. Hé bản đồ 7 ô, xóa ngụy trang, ép lộ tàng hình 450 frame |
| Target Designator | Hồi 4 phút. Bán kính 1,5 ô, 450 frame, địch nhận khoảng 154% sát thương (`ArmorMultiplier=0.65`) |

- Phút ở đây là phút chuẩn của game (900 frame); chơi tốc độ nhanh thì ngắn hơn. Cả hai chiêu ngừng hồi khi thiếu điện.
- Orbital Scan gồm hai superweapon nối nhau bằng `SW.Next` của Phobos: `USOrbitalScanSW` gắn hiệu ứng, `USOrbitalRevealSW` hé bản đồ.
- Allied Battle Lab dùng chung cho mọi nước nên không đổi điều kiện; khóa Tier 3 đặt trên từng đơn vị của America. AI chưa biết xây trạm này.
- Hình công trình dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm>` rồi `tools/vanilla_grade.py`, hiệu ứng bằng `tools/make_orbital_fx.py`, cameo bằng `tools/make_orbital_cameos.py`. Không lấy hình của game gốc.
- Quy ước cameo support power: PCX 256 màu, 60 x 48, một biểu tượng lớn, hai tông màu, viền kính. Cameo đơn vị và công trình giữ kiểu tranh SHP để hai loại nút không lẫn nhau.

## Drop Control (ID `USDROP`, hình `GAAFDC`)
Nâng cấp gắn lên Air Force Command của America (`PowersUpBuilding=AMRADR`), giá 800, -50 điện, tối đa một cái. Thả lính không còn đi kèm sẵn Air Force Command mà chuyển hẳn sang đây.

| Support power | Thả | Hồi |
|---|---|---|
| Airborne (`AmericanParaDropSpecial`) | 5 Ranger, 2 Tank Hunter | 4 phút |
| Vehicle Drop (`USVehicleDropSW`) | 1 Bradley, 2 Humvee | 6 phút, ngừng khi thiếu điện |

- Hình nâng cấp dựng trong `tools/airforce_hq/drop.js`, vẽ chung khung với tòa nhà nên khớp vị trí; 24 khung thường, 24 khung hư hại.
- Cameo nâng cấp có thêm ô mũi tên trắng ở góc phải; dùng quy ước này cho mọi nâng cấp công trình về sau.
- `AIBuildThis=yes` để AI Mỹ vẫn có thả lính.
