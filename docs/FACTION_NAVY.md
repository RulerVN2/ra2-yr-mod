# Tàu riêng của từng phe (bản 139, 140)

Ý tưởng, tranh, gói mẫu và cameo là của tác giả mod. Model dựng lại theo tranh bằng `tools/make_faction_navy.py`, số liệu đối chiếu với tàu cùng loại của Mental Omega (MO) trước khi chỉnh.

| | Phe | Giá, máu, tốc độ | Vũ khí | Kích thước (dài x rộng x cao) | Mốc MO |
|---|---|---|---|---|---|
| **Molniya** (`SVMLN`) | Russia | 1500$, 740, 5 | hai tia Tesla 63 x2 / 75, tầm 7,5, nhảy sang một mục tiêu cạnh bên | 134 x 31 x 59 | Trident Battleship: 2800$, 1350, 3 |
| **Akula** (`SVAKL`) | Russia | 2400$, 950, 4 | hai tên lửa 250, tầm 7 đến 20; ngư lôi 60 x2 / 100, tầm 7 | 134 x 45 x 43 | Akula Missile Sub: 2800$, 1300, 3, tầm 23; 133 x 46 x 39 |
| **Prism Vessel** (`EUPRV`) | European Coalition | 1100$, 440, 6 | tia lăng kính 78 / 60, tầm 9 | 96 x 60 x 31 | Siren Frigate: 1500$, 360, 8; 96 x 28 x 28 |
| **Cryo Shark** (`PACSH`) | Pacific Coalition | 1200$, 480, 7 | ngư lôi lạnh 46 x2 / 80, tầm 7; cối Cryo 54 x2 / 95, tầm 2,5 đến 9 | 106 x 37 x 33 | Angelshark: 1400$, 460, 8; 92 x 48 x 38 |

## Vai trò
- **Molniya**: đấu tàu tầm gần. Tầm ngắn hơn khu trục (8), không chạm được tàu ngầm và máy bay. Cần Naval Shipyard và Red Star Citadel.
- **Akula**: lặn, tới gần bờ phóng tên lửa vào công trình. Đắt hơn, mỏng hơn, tầm ngắn hơn Dreadnought; tên lửa 110 máu nên pháo phòng không dễ bắn hạ hơn. Cần Naval Shipyard và Ural Secret Center.
- **Prism Vessel**: tầm xa nhất trong các tàu bắn trực xạ, mạnh với lính và công trình ven bờ, yếu trước giáp dày. Cấp tinh nhuệ tia tách ra hai tia phụ.
- **Cryo Shark**: ngư lôi làm chậm và mềm giáp tàu địch, thấy được tàu ngầm; trên bờ dùng cối. Hiệu ứng lạnh dùng chung với Fubuki, không cộng dồn.

## Khác gói gốc
- Hai tranh và hai cameo trong gói Russia bị tráo tên cho nhau. Bộ cameo bản 2 cũng tráo nhãn ở năm tàu. `tools/relabel_cameo.py` xóa chữ cũ, viết lại đúng tên; phần tranh giữ nguyên.
- Khóa `Submersible` và các tên giọng nói trong gói không có trong game: dùng bộ khóa tàu ngầm của Typhoon và giọng tàu có sẵn.
- Akula dùng tên lửa riêng (`SVAKMS`, `Missile.Custom` của Ares) dựng đứng khỏi giếng phóng, vì tên lửa Dreadnought không phải đạn thường.
- Cryo Shark để cối ở ô chính, ngư lôi ở ô phụ (gói gốc ngược lại). `LandTargeting=2` khiến tàu không tự nhắm mục tiêu trên bờ, đã đo trong game. Đầu đạn cối 0% với giáp `ship`, `frigate`, `boat` nên gặp tàu game tự chuyển sang ngư lôi.
- Akula giữ `LandTargeting=2` như Boomer: chỉ phóng tên lửa vào bờ khi được ra lệnh, giống Dreadnought.
- Molniya giảm từ 75 xuống 63 sát thương mỗi tia, Akula tăng giá từ 2000$ lên 2400$.

## Đo trong game
Đo bằng chính game trong Wine, đơn vị thường, đứng cách nhau khoảng 6 ô. Số là giây tính từ lúc vào trận.

| Trận | Giá hai bên | Kết quả |
|---|---|---|
| 2 Molniya gặp 2 Destroyer và 1 Sea Scorpion | 3000$ / 2900$ | hạ Sea Scorpion (19), Destroyer (25), rồi mất cả hai (49, 83), địch còn 1 Destroyer |
| 3 Prism Vessel gặp 2 Destroyer | 3300$ / 2300$ | hạ cả hai (31, 59), mất một (32) |
| 3 Cryo Shark gặp Destroyer và Typhoon | 3600$ / 2150$ | hạ cả hai (22, 34), mất một (33) |
| Prism Vessel và Cryo Shark ở bờ, gặp 2 Heavy Rhino và 4 Conscript | 2300$ / 2040$ | hạ 4 Conscript và 1 Heavy Rhino, mất cả hai (38, 91) |
| 2 Akula nhận lệnh bắn 2 nhà điện trên bờ | | cả hai nhà điện sập (28, 32) |

Khi đo còn thấy cụm khói `HTRKPUFF` của bản gốc có tâm xanh lá trên thân tàu, nên `FlakTWH` đổi sang `SMKPUFF`. Cấp tinh nhuệ xem `VETERANCY.md`; máy tự mua cả bốn tàu (bản 143, `AUTO_TEST.md`).

# Tuman và Voevoda (bản 140)

| | Phe | Giá, máu, tốc độ | Vũ khí | Kích thước | Mốc MO |
|---|---|---|---|---|---|
| **Tuman** (`SVTMN`) | mọi phe Liên Xô | 900$, 450, 8; chở 5 lính | cối khói tầm 8, không sát thương, giảm 35% hoả lực địch trong 6 giây; thả thuỷ lôi | 95 x 48 x 40 | Seawolf 900$, 450, 7; SmokeCannon giảm 50% trong 2 giây |
| **Naval Mine** (`SVNMN`) | do Tuman thả | 150$ mỗi quả, 90 máu, tự tan sau 3 phút | nổ 240, lan 2 ô | | Naval Mine 400$, 800 máu, nổ 480, lan 3,5 ô, để lại phóng xạ 400 |
| **Voevoda** (`EBVVD`) | Eastern Bastion | 1200$, 640, 5 | hai nòng 56 x2 / 84, tầm 2 đến 8,5, để lại phóng xạ 45 | 129 x 34 x 60 | Horizon Destroyer 1200$, 600, 6, 90/75 tầm 8; Reaper Corvette 1300$, 110 x2 / 75, phóng xạ 90 |

Cả hai cần Naval Shipyard và Radar.

## Cách dùng Tuman
- Tự phóng khói vào tàu, xe và lính địch. Khói **không trừ máu**, không cộng dồn, không ảnh hưởng quân mình; dấu hiệu là một mũi tên cam nhỏ như Smoke Bombs của Latin Union.
- Thả thuỷ lôi: giữ Ctrl rồi bấm xuống mặt nước. Mỗi quả trừ 150$. Thuỷ lôi tàng hình với địch.
- Chở lính: tàu lướt được lên bờ như tàu vận tải (MO làm vậy với Zubr, Voyager). Đưa tàu lên bờ, cho lính lên, nhấn Deploy để thả. Trên cạn tàu chạy chậm bằng nửa dưới nước.

## Khác gói gốc
- Gói gốc thả thuỷ lôi bằng Deploy. Engine bỏ qua `DeployFire` khi `Passengers` lớn hơn 0 (`UnitClass::Mission_Unload`), nên đổi sang Ctrl + bấm.
- `CreateUnit` là khoá của hiệu ứng trong `artmd.ini`, không phải của đầu đạn: thuỷ lôi sinh ra từ hiệu ứng nước `SVMNDR`.
- Khói gốc có sát thương; ở đây `Damage=0` và `CreateAnimsOnZeroDamage=yes` để vẫn thấy khói. `Verses` phải trên 2%, từ 1% trở xuống tàu không tự bắn.
- Cụm khói `SVSMK` bằng nửa đám khói của Smoke Bombs để không che kín con tàu.
- Ảnh cameo của Tuman, Voevoda và Piranha trong bộ bản 2 bị tráo nhãn. Bản 139 gắn nhầm ảnh Tuman cho Piranha, bản này sửa lại.

## Đo trong game (bản 140)

| Trận | Kết quả |
|---|---|
| 2 Voevoda (2400$) gặp 2 Destroyer (2300$) | hạ cả hai ở giây 47, không mất tàu nào; ở mức 53 sát thương thì thua ở giây 49, tức hai bên gần ngang nhau |
| 2 Voevoda ở bờ gặp 2 Heavy Rhino và 4 Conscript | hạ 4 Conscript (6 đến 16) và 1 Heavy Rhino (40), không mất tàu |
| Tuman và Destroyer gặp 2 Destroyer | tàu địch dồn vào Tuman mất 61 giây mới hạ được, không có khói là 43 giây |
| Tuman phóng khói vào Destroyer và Sea Scorpion chỉ còn khoảng 1% máu | sau 100 giây cả hai vẫn sống: khói không trừ máu |
| Thuỷ lôi cách Destroyer 1,5 ô | nổ ngay; Destroyer còn sống |
| 5 Conscript lên Tuman trên bờ | tàu lướt lên cạn, cả 5 lính lên tàu; nhấn Deploy thì cả 5 xuống |

Voevoda tinh nhuệ xem `VETERANCY.md` (Tuman không gây sát thương nên không đo); máy tự mua cả hai tàu (bản 143, `AUTO_TEST.md`).
