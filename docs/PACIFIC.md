# Pacific Coalition

Nhật Bản, Hàn Quốc và Đông Nam Á (không gồm Việt Nam, Trung Quốc). Chỗ mượn trong rules: `Alliance`. Bản sắc: công nghệ cao, pháo binh, hải quân, tên lửa, và từ bản 129 là **vũ khí Cryo** (EMP để dành cho Trung Quốc).

## Xe riêng (bản 126)
Ý tưởng, tên và tranh từ gói của tác giả mod. Voxel trong gói sai bảng màu và thô nên cả bốn xe được tạc lại theo tranh.

| Tầng | Đơn vị | Thay cho | Giá / máu / giáp / tốc độ | Vũ khí | Mental Omega đối chiếu |
|---|---|---|---|---|---|
| 1 | **Mizuchi** (ID `PAMIZ`), xe tăng lội nước | Grizzly | 750 / 420 / vừa / 8 (900$ trước bản 152) | 78, nhịp 57, tầm 6 | Kappa Hover Tank 750 / 420 / vừa / 10, pháo 60, nhịp 45, tầm 6 |
| 1 | **Tengu** (ID `PATNG`), người máy đổi vũ khí theo lính | IFV | 650 / 290 / nhẹ / 8 (750$ trước bản 152) | tên lửa 26 x2, nhịp 36, tầm 6,5; chở lính súng thì dùng súng máy 30, nhịp 15 | Stryker IFV 600 / 275 / nhẹ / 8, 25 x2, nhịp 35, tầm 6 |
| 2 | **Arashi** (ID `PAZEP`), pháo tự hành tầm xa | chưa có | 1300 / 340 / nhẹ / 4 | 135, nhịp 120, tầm 4 đến 13, nổ lan 1,4 ô | Zephyr Artillery 950 / 360 / vừa / 5, 85, nhịp 110, tầm 5 đến 14 |
| 3 | **Battle Fortress** (ID `PABFR`), pháo đài chở 4 lính bắn ra | Battle Fortress gốc | 2100 / 1120 / nặng / 4 | pháo mũi 70, nhịp 60, tầm 6; tên lửa 32 x2, nhịp 48, bắn cả máy bay | Battle Tortoise 1900 / 1250 / nặng / 4, 4 lính, tên lửa 40 x2, nhịp 60 |

- **Mizuchi:** `SpeedType=Amphibious`. Địa hình đất thường (`Clear`) cho loại này chạy 80%, nên trên đất nó như xe tốc độ 6,4 (Grizzly 7); dưới nước đủ 8.
- **Tengu:** bốn kiểu tháp như IFV (tên lửa, súng, sửa chữa, công nghệ). Chân bước bằng hoạt ảnh HVA của thân, xem `WORKFLOW.md`.
- **Arashi:** phải có Robot Control Center (bản 143, trước là Air Force Command). Đạn cầu vồng nhìn thấy được, tản tối đa 0,6 ô; yếu khi địch áp sát dưới 4 ô.
- **Battle Fortress:** không có tháp xoay, theo cách của Battle Tortoise. Pháo mũi không gây sát thương cho lính nên xe tự đổi sang tên lửa. Cán được mọi xe thường, tự hồi máu. Chở 4 lính thay vì 5 như bản gốc.
- Grizzly, IFV và Battle Fortress gốc không phe nào xây được nữa; AI chuyển sang quân mới (`tools/make_ai_teams.py`), có thêm đội "Pacific Siege Column" (2 Arashi, 3 Mizuchi, 2 Fubuki; bản 129).

## Hayate Scout (bản 170)
Robot trinh sát Tier 1, ID `PAHAY`, mở ngay ở War Factory. Ý tưởng, tên và tranh từ gói của tác giả mod; hình dựng lại theo tranh (`tools/make_hayate.py`, `tools/blender/to_khoi.py` hệ số .7). Hayate nghĩa là gió mạnh.

| | Gói gốc | Hayate Scout | Humvee (America) | Radar Truck (European Coalition) | Ranger (MO) | Airborne Humvee (MO) |
|---|---|---|---|---|---|---|
| Giá / máu / giáp | 450 / 175 / nhẹ | 400 / 200 / nhẹ | 400 / 260 / nhẹ | 600 / 240 / nhẹ | 400 / 200 / nhẹ | 500 / 260 / nhẹ |
| Tốc độ / tầm nhìn | 10 / 10 | 12 / 12 | 11 / 9 | 10 / 14 | 8 / 5 | 9 / 6 |
| Súng | 9 x3, nhịp 23, tầm 4,5 | 12 x3, nhịp 18, tầm 5,5 | 32, nhịp 20, tầm 6 | 24, nhịp 20, tầm 5,5 | 25, nhịp 25, tầm 6 | 35, nhịp 20, tầm 6 |
| Riêng | không lên cấp | miễn điều khiển tâm trí và phóng xạ | chở 1 lính | dò tàng hình 9 ô | | chở 2 lính |

- Vai trò: xe nhanh nhất nhóm, soi đường cho Arashi (bắn xa 13 ô, tự nhìn không tới). Không dò được tàng hình, không bắn máy bay.
- Súng gắn chết dưới cằm như tranh: cả xe quay về mục tiêu, nên không vừa chạy vừa bắn ngang được. Game nghỉ vài khung hình giữa ba phát của một loạt nên nhịp thật chậm hơn con số.
- Đo trong game (Wine), một xe bắn bia 500 máu: giáp nhẹ 53 giây (Humvee 47), Conscript 32 giây (Humvee 29).
- Đánh thật: 5 Hayate (2000$) và 4 Humvee (1600$) mỗi bên thắng một phía bản đồ; 6 đấu 6 thì Humvee thắng trắng; 4 Hayate thắng 13 G.I. còn 3 xe; 5 Hayate thắng 3 Radar Truck; 5 Hayate thua 4 Terror Drone.
- Lên cấp như các xe khác (gói gốc khóa lên cấp): cựu binh trâu hơn và nhìn xa hơn, tinh nhuệ tự sửa và chạy nhanh hơn.
- Hình: mẫu gói 38 x 31, nhỏ hơn Humvee; bản 170 dài 49, ngang 37. Màu phe chỉ còn ở chắn bùn và viền vành. Xác xe `pahaydie`, `pahaydi2`: vỏ thân bật khỏi khung bánh.
- Cameo: `tools/cameo_src/xe/pahay.jpg` qua `make_vehicle_cameos.py`; xe giữ nguyên, nền kéo về trời xám xanh như bộ Pacific, quay sang phải vì Mizuchi và Tengu quay trái.
- Âm thanh `PAHayateAttack`, `PAHayateMove` tự tổng hợp; giọng dùng của Robot Tank có sẵn trong game.
- AI: đội "Pacific Hayate Raid" (3 Hayate). Kiểm tra: `tests/test_hayate.py`.

## Fubuki (bản 129)
Xe tia băng, ID `PAFBK`. Ý tưởng, tranh và chỉ số ban đầu từ gói của tác giả mod; voxel tạc lại theo tranh. Fubuki nghĩa là bão tuyết; không dùng tên "Blizzard Tank" vì đó là tên xe của Mental Omega.

| | Gói gốc | Fubuki | Blizzard Tank (MO) |
|---|---|---|---|
| Giá / máu / giáp / tốc độ | 1050 / 340 / vừa / 7 | 1200 / 400 / vừa / 7 | 1300 / 530 / vừa / 6 |
| Tầng | 2 | 2, cần Air Force Command | 3 |
| Tia mặt đất | 45, nhịp 45, tầm 6,75 | 16, nhịp 10, tầm 7,5 (tinh nhuệ 22, tầm 8) | 16, nhịp 10, tầm 9 |
| Phòng không | tên lửa đôi | tia Cryo đôi 16 x2, nhịp 10, tầm 8 | cùng tia chính |
| Trúng tia | chậm 35%, giáp -20%, 8 giây | chậm 30%, giáp -15%, 3 giây, không cộng dồn | làm chậm |

- Tia sáng liền mạch (`LaserDuration=12`, nhịp 10). Lính chết đông thành khối băng rồi vỡ. Bông tuyết nhỏ cạnh đơn vị báo đang bị lạnh.
- Không có tháp: mỗi xe trong game chỉ có một hướng bắn, nên cả xe quay về mục tiêu. Hai súng trên nóc chỉ bắn máy bay.
- Hầu như không làm gì được công trình. Vai trò là làm chậm và làm mềm giáp cho Mizuchi và Arashi kết liễu.
- Đo trong game: Grizzly 430 máu 36 giây (tinh nhuệ 28), lính 7 giây, khí cầu 600 máu 28 giây, lô cốt gần 7 phút.
- AI: đội "Pacific Frost Column" (3 Fubuki, 4 Mizuchi).

## Hwarang Grenadier (bản 131)
Lính phóng lựu cấp 2, ID `PAGRN`. Ý tưởng, tên và tranh từ gói của tác giả mod; hình dựng lại theo tranh (`tools/make_hwarang.py`).

| | Gói gốc | Hwarang Grenadier | Siege Cadre (MO) |
|---|---|---|---|
| Giá / máu / giáp | 400 / 145 / flak | 400 / 145 / flak | 450 / 155 / plate |
| Cần | Barracks, Radar | Barracks, Air Force Command | tầng 2 |
| Súng | 45 x2, nhịp 42, tầm 5,75 | 45, nhịp 44, tầm 6,5, nổ lan 1 ô | 40, nhịp 50, tầm 9 |

- Mạnh với bộ binh đứng cụm và công trình, yếu với xe tăng (30%, 25%). Không bắn được máy bay. Tầm ngắn hơn Siege Cadre vì phe đã có Arashi bắn xa.
- Có Cryo Nexus Spire thì tự đổi sang lựu đạn Cryo (ID `PAGRNC`): cùng sát thương, thêm làm chậm 30%.
- Thử trong game thật (Wine): 3 Hwarang hạ 6 Conscript không mất ai; hạ một Rhino sau 48 giây, mất một người (có Nexus còn 42 giây); thua một Flak Track. AI tự mua ở khoảng giây 350.
- AI: đội "Pacific Hwarang Squad" (4 Hwarang, 3 G.I.).

## Missile Command (bản 129)
ID `PAMISC`, 1500$, -150 điện, cần Air Force Command, mỗi người một nhà. Giữ Cryo Strike (hoặc Cryo Storm) và Rocket Rain, xem `SUPPORT_POWERS.md`. Không chiếm được.

## Robot Control Center (bản 143)
ID `GAROBO`, công trình cấp 2 **chỉ Pacific xây được**, nối Air Force Command với cấp 3. Vai trò như Orbital Uplink của America. Dùng hình và cameo gốc của game.

| | Bản gốc | Bản 143 | Robot Ops Control Center (MO, chỉ Pacific Front) |
|---|---|---|---|
| Giá / máu / điện | 600 / 600 / -100 | 1500 / 1000 / -150 | 1500 / 1000 / -150 |
| Cần | War Factory | Air Force Command | nhà cấp radar |
| Mở | Robot Tank | Robot Tank, Arashi; cùng Battle Lab mở Battle Fortress và Cryo Nexus Spire | Zephyr Artillery; cùng Battle Lab mở Battle Tortoise, Blizzard Tank, Hailstorm |

- Mất điện hoặc mất nhà thì Robot Tank tắt máy, như bản gốc. Robot Tank của Pacific nay lên cấp được.
- Trận tự nhiên ba máy mức Khó (Wine): máy Pacific tự lên Air Force Command (355), Battle Lab (637), Robot Control Center (782), Cryo Nexus Spire (2101) rồi mua Tachira (3043). Máy không xét điều kiện nhà khi gọi quân (như bản gốc), nên vẫn có thể ra Arashi trước đó.
- Fubuki, Hwarang, Cryo Shark và Missile Command vẫn chỉ cần Air Force Command, nên chưa xây nhà này vẫn có quân cấp 2.
- European Coalition không còn nhà này và Robot Tank; máy chơi Châu Âu gọi Estoc thay vào. Robot Tank của America là xe riêng, không cần nhà này.

## Cryo Nexus Spire (bản 130)
ID `PACRYO`, công trình cấp 4, đối xứng với Laser Tech Center (America) và Chrono Warshop (European Coalition). Ý tưởng, tên và tranh từ gói của tác giả mod; hình dựng lại từ đầu (`tools/orbital_uplink/nexus.js`).

| | Gói gốc | Cryo Nexus Spire | Chrono Warshop |
|---|---|---|---|
| Giá / máu / giáp / điện | 2800 / 1450 / bê tông / -180 | 2500 / 1000 / gỗ / -150 | 2500 / 1000 / gỗ / -150 |
| Cần | Battle Lab, War Factory | Battle Lab, Robot Control Center (bản 143) | Battle Lab |

- Đổi Cryo Strike thành Cryo Storm; tên lửa vẫn phóng từ Missile Command nên phải giữ cả hai nhà. Mất nhà thì về lại Cryo Strike.
- Tự nâng cấp Arashi (đạn làm chậm), Fubuki (hơi lạnh lan ra quân đứng cạnh, tầm thêm 0,5 ô) và Hwarang (lựu đạn làm chậm).
- Gói đặt Cryo Storm ngay tại nhà này, hồi 5 phút, 120 sát thương. Bản này giữ chiêu đã có, không sát thương, như Cryospear của MO.

## Tachira Fortress (bản 141)
ID `PATCF`, xe cấp 4, cần War Factory, Battle Lab và Cryo Nexus Spire. Model, tranh cameo và ý tưởng của tác giả mod; đối xứng với Aegis AI Tank của America.

| | Gói gốc | Tachira Fortress | Centurion Siege Crawler (Mental Omega) | Battle Fortress |
|---|---|---|---|---|
| Giá / máu / tốc độ | 3000 / 1650 / 4 | 3000 / 1500 / 4 | 3000 / 2250 / 3 | 2100 / 1120 / 4 |
| Pháo chính | 6 x 115, nhịp 135, tầm 9,5 | 6 x 80, nhịp 110, tầm 8,5 | 135, nhịp 180, tầm 18 | 70, nhịp 60, tầm 6 |
| Dài (đơn vị voxel) | 150 | 118 | 107 | 86 |
| Lính trong xe | 4 | 4 | 3 | 4 |

- **Khoá rồi mới bắn**: súng dò tầm ở hộp kính ngắm cạnh tháp bắn một phát, khung đỏ chụm lại quanh mục tiêu 2,3 giây, sau đó pháo dập 6 viên. Đủ hạ một Rhino còn nguyên máu. Nhiều Tachira đứng gần dùng chung một khung khoá.
- Gói gốc dùng `DelayedFire`, Phobos 0.4.0.2 chưa có. Thay bằng hiệu ứng gắn trên mục tiêu: `PATachiraRange` gắn `PATachiraLockAE`, `PATachiraCannon` chỉ bắn khi có nó.
- **Không khoá được lính**: gặp lính chỉ dùng súng dò tầm, nên cần chở lính hoặc có xe hộ tống. Không bắn được máy bay.
- **Lưỡng cư** như Archelon và Gharial của Mental Omega: bánh xích với `SpeedType=Hover`. Pháo chỉ còn 50% sát thương lên tàu, để nó đổ bộ chứ không thay hạm đội.
- Hình: thu còn 79%, tô lại khối bằng `to_khoi.py` hệ số .8; mép dưới thêm bánh tì và mắt xích, tấm giáp hông gọn lại, ba đèn ngắn thay dải đèn dài (`tools/fit_tachira.py`). Xác xe `patcfdie`, `patcfdi2`; khung khoá `tools/make_tachira_fx.py`.
- AI: đội "Pacific Tachira Assault" (1 Tachira, 2 Mizuchi, 2 Tengu) và "Pacific Loaded Tachira" (chở sẵn 2 Guardian G.I., 2 SEAL, như Battle Tortoise của MO; bản 143), cần có Cryo Nexus Spire.
- Thử trong game thật (Wine), xe rỗng, không có lính bên trong: thắng 3 Rhino (2700$) còn dưới nửa máu; hạ được Apocalypse rồi thua chiếc Rhino đi kèm (2900$); một mình đánh chìm hai Heavy Destroyer (2300$), còn trên nửa máu, dù pháo đã giảm một nửa lên tàu; bơi từ biển lên bờ rồi bắn tiếp; 4 Conscript lên xe và xuống bằng Deploy. Bản 143: hai G.I., một Conscript và một Guardian G.I. ngồi trong xe đều bắn được, tên lửa và lửa nòng xuất phát từ hông xe. Cấp tinh nhuệ xem `VETERANCY.md`.

## Samurai (ID `PASAM`, bản 144)
Lính đặc nhiệm lướt trên mặt nước, cần Barracks và Air Force Command. Hình `tools/make_commandos.py`.

| | Samurai | Dunerider (Mental Omega) | Navy SEAL (Mental Omega) |
|---|---|---|---|
| Giá / máu / tốc độ | 700 / 165 / 7 | 600 / 150 / 9 | 600 / 170 / 7 |
| Súng | 38, nhịp 12, tầm 6, lính và xe | | 50, nhịp 12, tầm 6,5 |
| Kiếm năng lượng | 95, nhịp 16, tầm 1,8, nhà và tàu | | C4 1000, nhịp 100 |

- Lướt nước theo cách của Dunerider: bộ di chuyển đi bộ, `SpeedType=Hover`. `OnlyUseLandSequences=yes` để đứng và chém trên nước thay vì bơi.
- Súng 0% với nhà và tàu nên game tự rút kiếm. Kiếm chém nhanh nhưng tổng sức phá chậm hơn C4 của SAS một chút.
- Lệnh "săn địch" không tự tìm nhà để chém; phải chỉ tay. AI: đội "Pacific Samurai Squad".

## Frost Ashigaru (ID `PAFAG`, bản 145)
Bộ binh cấp 3, cần Barracks và Battle Lab. Hình `tools/make_ashigaru.py`, vệt băng `tools/make_ashigaru_fx.py`. Mental Omega không có lính băng, nên mốc là tia của Blizzard Tank đặt lên thân của ba lính cấp cao.

| | Frost Ashigaru | Shock Trooper (MO) | Riot Trooper (MO) | Tia Blizzard (MO) |
|---|---|---|---|---|
| Giá / máu / tốc độ | 550 / 200 / 5 | 500 / 320 | 950 / 265 / 6 | |
| Vũ khí | 55, nhịp 40, tầm 5,75 | 80, nhịp 90, tầm 5,5 | 60, nhịp 30, tầm 8,5 | 16, nhịp 10, tầm 9 |

- Tia băng làm chậm 30% và giảm giáp 15% trong 3 giây (cùng hiệu ứng với Fubuki, không cộng dồn). Mạnh với lính, vừa với xe, gần như vô dụng với nhà.
- **Vệt băng:** tia trúng thì mặt đất phía sau mục tiêu đóng băng dài 2,5 ô trong khoảng 3 giây. Địch đứng trên đó mất máu dần và bị làm chậm; quân mình đi qua không sao.
- Cách làm: đạn của tia có `ReturnWeapon=PAFrostStreak`. Đạn này bay thẳng với `Trajectory.Speed` âm nên đi ra xa người bắn. `Trailer=` nằm ở mục art `[PAFRB]` (game không đọc nó trong rules), thả các mảng `[PAFRT]`; mỗi mảng tự bắn `PAFrostStreakTick`.
- Cryo Nexus đổi sang `PAFAGC`: làm chậm cả vùng, tầm +0,5.
- Lên IFV hoặc Tengu: bắn đúng tia băng (`IFVMode=19`, `Weapon20`). SAS và Samurai trước đây lên IFV lại bắn tia lăng kính; đã sửa sang tiểu liên.
- Trận thử cùng tiền (3300$): 6 Ashigaru và 3 Rhino + 10 Conscript gần như hòa. 4 Ashigaru thắng 4 Volt Trooper, thua sát nút 2 Rhino.
- AI: đội "Pacific Ashigaru Squad".

## Yukino (ID `PAYUK`, bản 146)
Hero của Pacific Coalition, cần Barracks, Battle Lab và Cryo Nexus, mỗi lần một người. Hình và cameo dựa trên mẫu người dùng gửi, dựng lại bằng `tools/make_heroes.py`; đòn băng `tools/make_heroes_fx.py`.

| | Yukino | Norio (Mental Omega) |
|---|---|---|
| Giá / máu / tốc độ | 1500 / 300 / 6 | 1500 / 290, bay |
| Vũ khí | 2 tia x 55, nhịp 36, tầm 7,5 | 6 tên lửa x 45, nhịp 40, tầm 8,5 |

- Tia băng mạnh với lính, vừa với xe, gần như vô dụng với nhà. Kẻ trúng chậm 30% và giảm giáp 15% trong 3 giây (`PAChillWH`, không cộng dồn).
- **Ice Nova (phím D):** đóng băng địch trong 3,5 ô và gây 140 sát thương; lính yếu vỡ thành băng, xe đứng yên không bắn được 4 giây. Nạp lại 360 khung (24 giây). Không đụng quân mình, nhà, công trình phòng thủ và máy bay.
- Lướt trên mặt nước (cùng cách với Samurai). Miễn nhiễm tâm linh, không bị xe cán, tự hồi máu.
- Lên IFV hoặc Tengu: bắn tia băng (`IFVMode=21`, `Weapon22`), không dùng được chiêu.
- Khác gói gốc: bỏ EMP (EMP chỉ dành cho Trung Quốc), giá 1800 xuống 1500, bỏ bộ di chuyển Hover vốn dành cho xe.
- Giọng nói đang là tiếng chuông băng tạm, chưa có lời thoại.

## Black Eagle (ID `BEAG`, bản 137)
Tiêm kích hai động cơ sơn đen, hai vạch băng trên lưng, hai tên lửa Cryo to dưới cánh. Hình tự dựng: `tools/make_allied_jets.py`, `to_khoi.py` hệ số .6.

| | Black Eagle | Black Eagle (Mental Omega) | Bản trước |
|---|---|---|---|
| Giá / máu | 1300 / 200 | 1300 / 260 | 1200 / 200 |
| Tên lửa | 2 x 100, tinh nhuệ 2 x 150 | 2 x 100 | 1 x 200, tinh nhuệ 300 |
| Cỡ | 82 x 70 x 22 | 81 x 73 x 14 | 61 x 46 x 15 |

- Trúng thì mục tiêu chậm 30% và giáp kém 15% trong 3 giây, không cộng dồn, hiện bằng bông tuyết nhỏ như các vũ khí Cryo khác (`PAChillWH`). Lính chết đông thành băng.
- Hai quả phóng lần lượt từ hai cánh; quả sau hưởng giáp đã giảm. Trong game thật, hai chiếc hạ một Rhino sau một lượt bay.
- Vụ nổ `PACMB` nằm trong `tools/make_pacific_fx.py`.

## Đã thử trong game thật (Wine)
- Bản 130: có Cryo Nexus Spire thì thanh chiêu hiện Cryo Storm, Fubuki và Arashi tự đổi sang bản nâng cấp ngay; không có thì hiện Cryo Strike và xe giữ bản thường. Trong một trận ba máy Pacific, máy tự xây Nexus ở khoảng giây 2160, sau Weather Controller; trận chạy hết, không văng.
- Bản 129, với `ra2.mix` thật: tia ra đúng mũi xe; Cryo Strike giữ chân lính, Cryo Storm giữ cả xe tăng rồi thả ra; băng nằm dưới chân quân; Rocket Rain gây sát thương; Kagami tự hết giờ.
- Sát thương từng xe lên xe, lính, lô cốt và Kirov khớp tính toán, cả hai cấp.
- Mizuchi đi được trên địa hình chỉ cho loại `Amphibious` qua (Bulldog bị kẹt). Chưa thử trên ô nước thật của bản đồ.
- Tengu bước đi, đổi tháp khi có lính; 4 lính trong Battle Fortress bắn ra.
