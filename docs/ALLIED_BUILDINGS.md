# Công trình phe Đồng minh

## Air Force Command HQ (hình `GAAFHQ`)
- Thay hình cho cả hai bản: Mỹ (ID `AMRADR`) và các nước Đồng minh khác (ID `GAAIRC`). Chỉ đổi `Image`, nên giá, máu, radar, 4 chỗ đáp và lính dù của Mỹ giữ nguyên.
- Lớp hình: công trình `ggafhq`, sân đỗ `ggafhqbb`, radar quay `ggafhq_a`, đèn `ggafhq_b`, dựng `ggafhqmk`, cameo `afhqicon`.
- So với gói gốc: hết lỗi màu phe loang thành nâu đỏ; sân đỗ bỏ vạch vụn, số ô lớn hơn, một vạch vàng ở giữa; cửa nhà chứa sáng đèn dưới mái che màu phe (tắt khi công trình hư hại). Dáng, kích thước, vị trí đáp và cameo giữ nguyên.
- Hoạt cảnh xây: tháp mọc dần theo độ cao trong giàn giáo, có cần cẩu; lắp ăng-ten và radar sau cùng. Có xe kéo máy bay trước cửa nhà chứa, đèn đỏ chớp ở đầu hai cánh.
- Dựng lại: `node tools/airforce_hq/build.js <thư mục tạm>`, rồi lọc từng file bằng `python3 tools/vanilla_grade.py <palette.json> <vào.shp> <ra.shp>` vào `assets/allied`.
- **Bản sân bay 4x4** (cách bố trí tham khảo Mental Omega, hình tự dựng): chiếm 4x4 ô thay cho 3x2. Cột sau là tháp và nhà chứa vòm; ba cột trước là hai đường băng, mỗi đường 2 chỗ đậu. `DockingOffset` trong art phải khớp `LANE` và `DOCK` trong `hq.js`. Áp dụng cho mọi nước Đồng minh vì chung hình.
- **Hình bản 3 (chuẩn chung):** nhà điều hành là một khối bê tông tường vát chạy suốt cột sau, trụ chống và mái hắt liền; tháp mọc lên từ giữa khối, cửa chính sáng đèn dưới mái sọc vàng. Nhà chứa bỏ mảng ca-rô, thành vòm thép có gân. Kính tối, xám trung tính. Đường băng, chỗ đáp, cánh hai bên và phù hiệu giữ nguyên.
- F-22 dài 70 đơn vị (trước là 50), hai tên lửa dưới mỗi cánh, FLH tính lại. Harrier và Black Eagle vẫn cỡ gốc.
- Chưa thử trong game.

## Orbital Uplink (ID `USORBT`, hình `GAORBT`)

Thay Spy Satellite Uplink của riêng America. Không còn mở toàn bản đồ. Từ bản 147 các phe Đồng Minh khác cũng không xây Spy Satellite nữa.

| | |
|---|---|
| Cần | Allied Construction Yard + Air Force Command |
| Giá, điện, máu | 1.500, -100, 800; 2 x 2 ô, mỗi người chơi một trạm |
| Mở khóa | Apache; cùng Battle Lab mở M1 Abrams, PeaceTrooper, Laser Tech Center |
| Orbital Scan | Hồi 3 phút. Hé bản đồ 7 ô; lính và xe địch bị xóa ngụy trang, ép lộ tàng hình 450 frame. Không dính lên công trình |
| Target Designator | Hồi 4 phút. Bán kính 1,5 ô, 450 frame, địch nhận khoảng 154% sát thương (`ArmorMultiplier=0.65`) |

- Phút ở đây là phút chuẩn của game (900 frame); chơi tốc độ nhanh thì ngắn hơn. Cả hai chiêu ngừng hồi khi thiếu điện.
- Hiệu ứng theo khuôn của Mental Omega, hình tự vẽ: radar nhỏ quét giữa vùng cùng một vòng mỏng, nằm sát đất (`Flat=yes`) nên nhà và xe vẽ đè lên trên; mục tiêu bị quét không gắn gì; mục tiêu bị đánh dấu có một thoi ngắm đỏ tĩnh. Quy tắc chung ở `WORKFLOW.md`.
- Orbital Scan gồm hai superweapon nối nhau bằng `SW.Next` của Phobos: `USOrbitalScanSW` gắn hiệu ứng, `USOrbitalRevealSW` hé bản đồ.
- Allied Battle Lab dùng chung cho mọi nước nên không đổi điều kiện; khóa Tier 3 đặt trên từng đơn vị của America. AI chưa biết xây trạm này.
- **Hình bản 2 (chuẩn chung):** một pháo đài 2x2 liền khối. Chảo lớn trên bệ xoay là dáng chính, lòng chảo có độ lõm thật; tháp phát vát cạnh liền thân; buồng điều khiển tròn ở góc trước chiếu địa cầu xanh.
- Hình công trình dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm> orbital` rồi `tools/vanilla_grade.py`, hiệu ứng bằng `tools/make_orbital_fx.py`, cameo bằng `tools/make_orbital_cameos.py`. Không lấy hình của game gốc.
- Quy ước cameo support power: PCX 256 màu, 60 x 48, một biểu tượng lớn, hai tông màu, viền kính. Cameo đơn vị và công trình giữ kiểu tranh SHP để hai loại nút không lẫn nhau.

## Drop Control (ID `USDROP`, hình `GAAFDC`)
Nâng cấp gắn lên Air Force Command của America (`PowersUpBuilding=AMRADR`), giá 800, -50 điện, tối đa một cái. Thả lính không còn đi kèm sẵn Air Force Command mà chuyển hẳn sang đây.

| Support power | Thả | Hồi |
|---|---|---|
| Airborne (`AmericanParaDropSpecial`) | 5 Ranger, 2 Tank Hunter | 4 phút |
| Vehicle Drop (`USVehicleDropSW`) | 1 Bradley, 2 Humvee | 6 phút, ngừng khi thiếu điện |

- Điểm thả có pháo khói xanh (`USFLAR`), như pháo khói của Mental Omega.
- Hình nâng cấp dựng trong `tools/airforce_hq/drop.js`, vẽ chung khung với tòa nhà nên khớp vị trí; 24 khung thường, 24 khung hư hại.
- Cameo nâng cấp có thêm ô mũi tên trắng ở góc phải; dùng quy ước này cho mọi nâng cấp công trình về sau.
- `AIBuildThis=yes` để AI Mỹ vẫn có thả lính.

## Mở đầu trận (cả ba phe)
- Có nhà chính là xây được ngay **Barracks** và **Lò quặng**, không cần nhà điện trước.
- Nhà chính cấp sẵn 60 điện (gốc là 0), vừa đủ cho Lò quặng (-50) và Barracks (-10).
- War Factory, Air Force Command / Radar Tower / Psychic Sensor, Patriot, Flak Cannon, Gattling Cannon nay ghi thẳng `POWER`. Trước đây chúng cần nhà điện gián tiếp qua Barracks và Lò quặng; không thêm thì có thể bỏ qua hẳn nhà điện.
- Pill Box, Sentry Gun và tường không dùng điện nên chỉ cần Barracks: phòng thủ sớm hơn game gốc.

## Armory (ID `USARMY`, hình `GAARMY`)
Công trình đầu trận của America và European Coalition. Vai trò theo Arsenal Depot của Mental Omega (mở lính hỗ trợ sớm); tên và hình tự làm.

| | |
|---|---|
| Cần | Barracks + Power Plant |
| Giá, điện, máu | 1.000, -50, 800; 3 x 2 ô, mỗi người chơi một cái |
| Mở khóa | Cả hai phe: Combat Medic. America: Mortarman. Châu Âu: Prism Trooper |
| Xây xong lần đầu | Tặng 2 Combat Medic (`USMedicArrivalSW`, `SW.Shots=1`) |

- Không có support power: Field Resupply hai cấp đã bỏ vì không hợp concept của mod (quyết định của tác giả mod). Đừng thêm lại chiêu tiếp tế ở đây.
- Hình: `node tools/orbital_uplink/build.js <thư mục tạm> armory` (cảnh ở `armory.js`), rồi lọc bằng `tools/vanilla_grade.py`. Cameo: `tools/make_armory_art.py`.
- Hình bản 2 (3x2 ô), soi theo tiêu chuẩn công trình của Mental Omega, dáng tự thiết kế: một khối boongke liền bằng bê tông xám trung tính thay cho nhiều món rời. Cửa chống nổ có dốc và sọc vàng; mâm 6 tên lửa xoay chậm trên nóc; vòm bọc thép đầu hồi kính sáng; khối quân y chữ thập đỏ. Màu phe chỉ khoảng 4% diện tích.
- Bài học áp dụng cho công trình sau: một dáng chính đọc được từ xa, tường vát, xám trung tính (không ngả tím), màu phe là điểm nhấn dưới 10%, góc khuất tối rõ, một chi tiết chuyển động.
- Vật liệu và chi tiết dùng chung của phe Mỹ (tường vát, trụ chống, cửa chống nổ, lam gió, bảng màu xám) nằm ở `tools/orbital_uplink/mat.js`. `tests/test_us_buildings.py` canh bốn nhà theo cùng chuẩn.
- AI chưa biết xây. Chưa thử trong game.

## Ore Purifier (ID `GAOREP`, hình `GAPURF`)
Dùng chung cho mọi phe Đồng Minh. Bố cục từ gói của tác giả mod (nhà luyện bậc thang, hai ống khói, bồn áp suất, miệng nhận quặng), hình dựng lại bằng bộ dựng chung, cơ chế theo Mental Omega.

| | |
|---|---|
| Cần | Battle Lab + Ore Refinery + Construction Yard |
| Giá, điện, máu | 3.000, -200, 1.100 giáp bê tông; 4 x 3 ô, tối đa 1, không bị chiếm |
| Thưởng quặng | +25% như bản gốc |
| Nhận quặng | War Miner và Chrono Miner vào đổ được như Ore Refinery; không tặng xe |
| Thu đều | 20 mỗi 100 khung hình |

- **4 x 3 ô thay vì 3 x 3:** chỗ đỗ của xe đào bị game cố định ở ô (3,1). Mental Omega dời được bằng `DockUnloadCell`, thẻ này không có trong Ares 3.0p1 và Phobos đang dùng. Cột ô ngoài là sân xe chạy, vẽ riêng ở `ggpurfbb.shp` (`BibShape`) để xe nằm trên sân.
- Không vẽ gì cao trong ô đỗ; `tests/test_shield_purifier.py` canh việc này.

## Patriot Missile (ID `NASAM`, hình `GAPTRT`, tháp `GAPTRL`)
Thay hình Patriot gốc cho mọi nước Đồng Minh. Dáng theo mẫu "Patriot Mk.II" của người dùng, dựng lại bằng vật liệu chung của nhà Đồng Minh.

- Giữ từ mẫu: đế tròn 1x1 có 8 ngoàm, vòm giáp bạc chia khe, hai cụm 4 ống phóng, mắt ngắm xanh, radar nhỏ trên đỉnh, hoạt cảnh trồi lên từ giếng.
- Sửa so với mẫu: mẫu xếp 32 hướng quay vào file công trình, nhưng game đọc các khung đó là trạng thái thường / hư hại nên tháp sẽ không quay. Nay tách bệ (`ggptrt`) và tháp (`ggptrl`, `TurretAnim`). Màu phe giảm còn khoảng 5% trên bệ. Bỏ hiệu ứng ngôi sao và vòng tròn ở đầu nòng, điểm nổ.
- Không lấy phần chỉ số của mẫu (công trình riêng sau Battle Lab, giá 1.350, tầm 12,5, dò tàng hình) vì yêu cầu là thay Patriot gốc. Giá, máu, điện, tầm, nhịp bắn giữ nguyên.
- `RedEye2` (chỉ Patriot dùng): bắn nối tiếp từ hai cụm ống, 2 x 38 = 76, bản gốc 1 x 75.
- Tên lửa `ALPTRM`, vệt khói và chớp phóng theo bộ chung ở `docs/MISSILES.md`.
- `PrimaryFireFLH=60,57,105`: 60 và 57 đo từ hình, 105 suy ra từ bản gốc; cần xem trong game.
- Dựng lại: `node tools/orbital_uplink/build.js <thư mục tạm> patriot`, lọc cả ba file bằng `tools/vanilla_grade.py`.
- Chưa thử trong game.
