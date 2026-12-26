# European Coalition

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

Germany, France và Great Britain gộp thành một phe chơi được. Đức (ID `Germans`) là nước đại diện trong danh sách chọn; Pháp và Anh bị ẩn nhưng vẫn còn, cùng tên và cùng quân, để map cũ không hỏng.

## Bản sắc
| | America | European Coalition |
|---|---|---|
| Lối đánh | cơ động, không quân, thả lính | tầm xa, ngụy trang, phòng thủ, nhìn và dò xa |
| Điểm yếu | xe mỏng hơn | không quân kém tới cuối trận (Prism Gunship đắt và chậm), vào trận chậm |

## Quân riêng
| Tầng | Đơn vị | Điều kiện |
|---|---|---|
| 1 | GI, Guardian GI (dùng chung với Pacific) | như game gốc, trừ Guardian GI (mục dưới) |
| 1 | Lancer (ID `EULNC`), Halberd IFV (ID `EUBST`) | War Factory |
| 1 | Radar Truck (ID `EURDT`) | War Factory |
| 2 | Sniper (ID `SNIPE`), Estoc (thay Arbalest, ID `TNKD`) | Air Force Command |
| 2 | Prism Trooper (ID `EUPRT`), Combat Medic (ID `USCMED`, chung với America) | Barracks + Armory |
| 3 | Grand Cannon (ID `GTGCAN`), cả ba phe Đồng Minh đều xây được, không giới hạn số khẩu (bản 150) | Battle Lab |
| 3 | Mirage Tank (ID `MGTK`), Prism Tank (ID `SREF`), Chrono Tank (ID `EUCHT`) | Battle Lab |
| 1 | Công trình Shield Command (ID `GASHLD`), tối đa 1 | Allied Construction Yard + Power Plant + Ore Refinery |
| 3 | Công trình Chrono Warshop (ID `GACWSP`), tối đa 1 | Battle Lab |
| 4 | Prism Gunship (ID `EUPGS`) | War Factory + Battle Lab + Chrono Warshop |

- Máy bay vẫn là Harrier. Quân riêng của Pacific xem `PACIFIC.md`.
- Grand Cannon từ bản 150 theo số của Mental Omega, xem `FACTIONS.md`.

## Lancer và Halberd (bản 126)
Thay Grizzly và IFV. Ý tưởng, tên và tranh từ gói của tác giả mod; voxel tạc lại theo tranh.

| Đơn vị | Giá / máu / giáp / tốc độ | Vũ khí | Mental Omega đối chiếu |
|---|---|---|---|
| **Lancer** | 750 / 430 / vừa / 6 (450 máu trước bản 168; 850 / 410 trước bản 152) | 62, nhịp 55, tầm 6 | Cavalier 750 / 450 / vừa / 6, 60, nhịp 45, tầm 6 |
| **Halberd IFV** | 650 / 300 / nhẹ / 8 | tên lửa 28 x2, nhịp 42, tầm 6,5 | Archon AMC 650 / 330 / vừa / 7, 25 x2, nhịp 35, tầm 6 |

- **Lancer nóng dần:** mỗi phát bắn tăng sát thương 8,5%, tối đa 5 nấc (gấp rưỡi), nguội sau 20 giây ngừng bắn. Một mũi tên cam trên xe đầy dần theo nấc (`tools/make_heat_icon.py`). Mới vào trận yếu hơn Grizzly, đánh lâu thì mạnh hơn: hợp phòng thủ.
- **Halberd** chậm hơn IFV gốc (8 so với 10) nhưng trâu và bắn xa hơn. Bốn kiểu tháp như IFV.

## Công trình chung với America
- **Armory** (ID `USARMY`): cùng hình, giá và quà 2 Combat Medic khi xây lần đầu. Chi tiết ở `ALLIED_BUILDINGS.md`. Khác nhau ở lính mở khóa: America có Mortarman, Châu Âu có Prism Trooper. Cách chia này theo Arsenal Depot của Mental Omega, nơi mở Siege Cadre.
- **Chrono Legionnaire** (ID `CLEG`): công nghệ chung của khối Đồng minh, mọi phe đều có (quyết định của tác giả mod, giống Mental Omega). Không khóa theo phe; hình mới nếu làm thì dùng chung.
- **Air Force Command** (ID `GAAIRC`): dùng chung hình HQ 4x4 với America (`GAAFHQ`). Không có nâng cấp Drop Control và F-22; hai thứ đó vẫn của riêng America.

## Shield Command
Công trình riêng của Châu Âu, nơi duy nhất có **Force Shield**. Bố cục từ gói của tác giả mod (boong-ke chỉ huy có radar, hai tháp tụ điện, hầm lõi khiên), hình dựng lại bằng bộ dựng chung.

| | Gói gốc | Mental Omega | Đang dùng |
|---|---|---|---|
| Giá / điện | 2200 / -120 | 1500 / -150 | 1500 / -150 |
| Điều kiện | cần Battle Lab | Construction Yard, điện, nhà lọc | như Mental Omega |
| Máu / giáp / số lượng | | 1000 / gỗ / không giới hạn | 1000 / gỗ / tối đa 1 (theo gói) |

**Force Shield** (`ForceShieldSpecial`): công trình phe mình và đồng minh trong 4 ô bất tử 450 khung hình, hồi 6 phút, **không tắt điện**. Ngừng hồi khi căn cứ thiếu điện.
- Battle Lab của cả ba phe gốc đều có sẵn Force Shield, nên đã đặt `SuperWeapon=none` cho `GATECH`, `NATECH`, `YATECH`. Shield Command không bị chiếm được để chiêu này không lọt sang phe khác.
- **Thẻ đúng của Ares** (đối chiếu mã nguồn): `Protect.PowerOutage=0`. Thẻ `Protect.PowerOutageDuration` trong gói không tồn tại nên game vẫn sẽ tắt điện.
- Hiệu ứng `EUSHDM`: vòm viền tổ ong dựng từ mặt đất lên trong 24 khung rồi tan, bán kính vẽ đúng 4 ô. Làm bằng `tools/make_shield_fx.py`.
- Mental Omega còn chiêu thứ hai ở nhà này (cột thu lôi). Chưa làm.

## Chrono Warshop
Công trình cuối trận, vai trò là mở khóa support power cấp cao của Châu Âu (quyết định của tác giả mod). Ý tưởng, tên và bố cục từ gói của tác giả mod; hình dựng lại bằng bộ dựng chung.

| | Gói gốc | Đang dùng |
|---|---|---|
| Giá / điện | 2500 / -150 | như gói |
| Máu / giáp | 1150 / bê tông | 1000 / gỗ (Laser Tech Center 850 / gỗ) |
| Điều kiện | Barracks, War Factory, Battle Lab | Battle Lab |
| Lính ra lò cấp Veteran, giảm giá 10% | có | bỏ |
| Tactical Chrono Shift | hồi 3,5 phút, lính lẫn xe (thiếu nửa sau nên không chạy) | hồi 5 phút, chỉ bộ binh của mình, vùng 3x3 ô |

| Support power | Giá mỗi lần | Hồi | Tác dụng |
|---|---|---|---|
| Tactical Chrono Shift | miễn phí | 5 phút | Dịch chuyển bộ binh của mình, vùng 3x3 ô |
| Chrono Overdrive | 800 | 6 phút | Lính và xe phe mình, đồng minh trong 4 ô: bắn nhanh hơn 30%, chạy nhanh hơn 40% trong 450 khung hình |
| Chrono Rewind | 1.000 | 6 phút | Lính và xe phe mình, đồng minh trong 4 ô: hồi ngay 300 máu, xóa dấu quét, dấu ngắm và choáng |

- **Mỗi chiêu một việc:** Overdrive không hồi máu, Rewind không tăng sức. Cả hai bỏ qua công trình và ngừng hồi khi thiếu điện.
- Mức số tham khảo Mental Omega (chỉ học con số): chiêu tăng tốc của họ 800 / 7 phút / bán kính 4 / 450 khung / nhanh 1,5 lần; chiêu hồi sức 800 đến 1.000 / khoảng 5 phút / bán kính 2,5 và chỉ cho lính. Rewind lo cả xe nên hồi lâu hơn.
- Hai chiêu phải khác nhau về **hình và hướng**, không chỉ khác màu, để không bấm nhầm:
  - **Overdrive bùng ra ngoài:** lõi gai năng lượng, mạng điện nứt và vệt tốc độ loang tới 4 ô. Xanh thép lên vàng trắng. Cameo: xe tăng lao đi, kéo bóng mờ thời gian. Tiếng động cơ rồ. Mỗi đơn vị một biểu tượng tĩnh.
  - **Rewind hút vào trong:** mảnh kính xoáy ngược, ghép thành mặt đồng hồ La Mã, kim quay ngược, lóe sáng rồi tan. Ngọc bạc. Cameo: đồng hồ quả quýt vỡ đang tự ghép lại, lộ bánh răng. Tiếng ba nốt đi lên. Không gắn gì lên đơn vị.
- Học từ Mental Omega (chỉ học cách làm, hình tự vẽ): cameo support power là tranh vật thật, tông thép lạnh, ít bão hòa; hiệu ứng là năng lượng bùng từ tâm rồi rỗng giữa, tắt nhanh, không dùng nét hình học phẳng.
- Tranh cameo ở `tools/make_chrono_cameos.py`, gọi qua `make_cameos.py`. Bảng màu hiệu ứng `euchfx.pal`.

- **Chỉ bộ binh:** Chronosphere vẫn dịch chuyển xe và giết bộ binh. Nếu Warshop chuyển cả hai thì Chronosphere thành thừa. Mental Omega cũng chia mỗi chiêu thời không một loại mục tiêu.
- Cách dùng: bấm nút, bấm chỗ toán lính, rồi bấm chỗ đáp. Đáp trúng ô bị chiếm thì game tự tìm ô trống gần đó. Đừng đáp xuống nước.
- **Thẻ đúng của Ares** (đối chiếu mã nguồn): `Chronosphere.KillOrganic`. Dịch chuyển cần hai mục: `Type=ChronoSphere` rồi `Type=ChronoWarp`, nối bằng `SW.PostDependent`. Cả hai dùng `Action=Custom` để không lẫn với Chronosphere gốc.
- Hình: con quay hai vòng, tinh thể và rãnh sáng dùng màu gần nhất trong bảng màu đơn vị (bảng riêng cũ bị game bỏ qua nên ra nhiễu màu, bỏ từ bản 85). Hiệu ứng là một vòng lục giác mảnh, 14 khung.
- Dựng lại: `node tools/orbital_uplink/build.js <thư mục tạm> chrono`, lọc `ggcwsp.shp` và `ggcwspmk.shp` bằng `tools/vanilla_grade.py` (không lọc `ggcwsp_a.shp`), rồi chạy `tools/fix_building_anims.py` kèm thư mục có `eucwsp.pal` vừa dựng vào `assets/allied`; hiệu ứng `python3 tools/make_chrono_fx.py assets/allied`; cameo `python3 tools/make_cameos.py <data.json> - warshop,shift,overdrive,rewind`; âm thanh `EUChronoOverdrive`, `EUChronoRewind` trong `tools/make_sounds.py`.
- Chưa thử trong game.

## Estoc (bản 128)
Pháo chống tăng điện từ, không tháp xoay. Thay Arbalest, vẫn dùng ID `TNKD` nên AI và khóa phe giữ nguyên. Estoc là kiếm châu Âu chuyên đâm xuyên giáp. Ý tưởng và tranh của chủ mod (tên trong gói là Halberd, đã dùng cho xe IFV); voxel tạc lại theo tranh (`tools/make_estoc.py`).

| | Arbalest cũ | Gói gốc | Estoc | Mental Omega (Paladin Tank Hunter) |
|---|---|---|---|---|
| Giá / máu / giáp / tốc độ | 900 / 480 / vừa / 5 | 950 / 380 / nặng / 6 | 950 / 460 / vừa / 5 | 1300 / 520 / nặng / 5 |
| Pháo | 130, nhịp 70, tầm 6,5 | 115, nhịp 68, tầm 6,75 | 130, nhịp 70, tầm 6,75 | 180, nhịp 70, tầm 8,5 |

- **Pháo điện từ:** trúng ngay, vạch sáng mảnh rất ngắn. Không bắn lính, phá nhà rất kém (15%). Tinh nhuệ mạnh gấp rưỡi.
- **Laser phòng thủ trên nóc:** lo lính và máy bay (yếu), và **bắn rụng tên lửa địch** trong 5,5 ô (Phobos `Interceptor`). Mỗi nhịp 60 khung hạ một quả. Chỉ chặn khi xe không có mục tiêu khác: đang đấu pháo thì không chặn.
- Chặn được tên lửa của xe, lính, máy bay (`Interceptable=yes`). Không chặn đạn pháo, bom, ngư lôi, drone, siêu vũ khí. Quả bị bắn trúng nổ giữa trời, không gây sát thương.
- Đo trong game thật, xe tên lửa bắn bia 600 máu: xem bảng.

| Xe tên lửa bắn | Không có Estoc | 1 Estoc canh | 3 Estoc canh |
|---|---|---|---|
| Halberd IFV | 61 giây | 80 | 164 |
| Tengu | 57 | 76 | 114 |
| Bradley | 68 | 89 | 133 |
- Dựng lại: `python3 tools/make_estoc.py <normals.json> <thư mục> [thư mục xác]`, qua `to_khoi.py` với độ sáng .84, rồi `tools/make_wrecks.py ... euest`.

## Chrono Tank
Xe khống chế bậc 3, **không gây sát thương**: khóa cứng một mục tiêu cho đơn vị khác kết liễu; có Chrono Warshop thì mục tiêu bị đồng đội bắn xuống còn nửa máu sẽ bị xóa hẳn khỏi thời gian. Ý tưởng và dáng xe từ gói của tác giả mod; hình, hiệu ứng, tiếng và luật dựng lại.

| | Gói gốc | Đang dùng |
|---|---|---|
| Giá / máu / giáp / tốc độ | 1800 / 520 / nặng / 6 | như gói (sau Warshop 560 máu, như gói) |
| Điều kiện | War Factory, Battle Lab | như gói |
| Tia đóng băng | 35 sát thương, nhịp 65, tầm 7,5 | không sát thương, nhịp 60, tầm 7,5 (tinh nhuệ 52, 8) |
| Cách đóng băng | EMP, không ăn bộ binh thường | hiệu ứng riêng 75 khung hình, khóa cả lính lẫn xe; công trình, kể cả phòng thủ, không bị đóng băng |
| Nâng cấp | ba loại xe, bấm D đổi chế độ, một nút support power | có Chrono Warshop là mọi Chrono Tank tự đổi (`EUCHUpgradeSW`, như M1 Abrams của Mỹ) |
| Xóa sổ | chỉ là sát thương, vẫn nổ và để xác | vũ khí `Temporal` thật: mục tiêu biến mất, không nổ, không xác |
| Hồi máu | cố định mỗi phát, bắn đất cũng hồi | chỉ trong lúc xóa sổ, theo máu mục tiêu bị xóa |

**Sau Chrono Warshop (`EUCHTL`):**
1. Tia đóng băng vẫn giữ mục tiêu như trước (nhịp 45, tinh nhuệ 40), và mỗi phát xét máu một lần.
2. Mục tiêu còn từ 50% máu trở xuống, tức thanh máu đã vàng, thì phát kế tiếp là tia xóa sổ. Trên mức đó xe không xóa được, phải nhờ đơn vị khác bắn xuống.
3. Thời gian xóa tính bằng khung hình là 10 × máu còn lại / 20 (tinh nhuệ 27): còn 200 máu mất 100 khung hình.
4. Suốt lúc xóa, cứ 16 khung hình (tinh nhuệ 12) một đợt máu được hút từ mục tiêu về xe theo một tia mảnh màu ngọc, hồi 16 máu cho mỗi lính, xe phe mình và đồng minh trong 3 ô quanh xe, gồm cả chính nó.

- Mỗi đợt ứng với khoảng 32 máu bị xóa nên tổng hồi vào khoảng một nửa số máu mục tiêu còn lại lúc bị xóa: xe 400 máu bị xóa ở mức 200 thì hồi 96, xe 800 máu bị xóa ở mức 400 thì hồi 192. Mục tiêu ít máu hồi ít hơn do làm tròn theo đợt. `tests/test_chrono_tank.py` tính lại các con số này.
- Đi một mình thì xe chỉ giữ chân được chứ không hạ được mục tiêu còn nhiều máu.
- Xe bị phá, đi chỗ khác hay đổi mục tiêu thì mục tiêu được thả ra với đúng số máu cũ, và việc hồi máu dừng theo.
- Nhiều xe cùng xóa một mục tiêu thì nhanh hơn, nhưng chỉ chiếc bắn đầu tiên nhận máu nên tổng hồi ít hơn.
- Trong lúc bị xóa, mục tiêu không nhận sát thương từ ai khác. Đây là luật Temporal của game, giống Chrono Legionnaire.
- Không nhắm được công trình, nên công trình phòng thủ là khắc tinh của xe này.
- Vì không hạ ai nên bản chưa nâng cấp không lên cấp được; bản có Warshop lên cấp nhờ xóa mục tiêu.
- Mất Warshop: xe đã đổi giữ nguyên, xe mới ra là bản thường. Giống Laser Tech Center.
- **Học Mental Omega** (chỉ học cách làm và con số): Blizzard Tank bắn một laser xanh mảnh tắt sau 8 đến 12 khung hình, chớp nhỏ ở hai đầu; Charon Tank dùng vũ khí `Temporal` thật, không trừ máu, mục tiêu yếu thì xóa nhanh hơn (`Temporal.HealthFactor=1.0`); Time Freeze của Paradox Engine bọc mỗi đơn vị trong một vòng sáng mờ, khép lại, gợn nhẹ khi giữ rồi mở ra. Vòng của mod tự vẽ, khép theo chiều kim đồng hồ và cùng tông xanh với tia.
- Hai tia khác nhau về hình: đóng băng là laser mảnh, xóa sổ là tia lượn sóng. Một vũ khí chỉ vẽ được một kiểu tia vì game xét `IsLaser` trước `IsRadBeam`.
- Bản sau Warshop có hai vòng con quay ôm vòm (cùng kiểu với Chrono Warshop), ba vuốt mở rộng, lõi sáng hơn. Dùng chung cameo.
- Hiệu ứng: `EUCHMZ` đầu nòng, `EUCHHT` chỗ trúng, `EUCHFZ` vòng thời gian quanh kẻ bị đóng băng, `EUCHFE` vòng mở ra khi hết giờ, `EUCHDR` và `EUCHDRE` vòng giữ lúc đang xóa (kiêm đồng hồ nhịp hút máu), `EUCHER` biến mất, `EUCHHL` sóng hồi máu, `EUCHHS` đốm sáng trên đơn vị được hồi.
- Giọng nói tạm dùng của Prism Tank. AI chưa biết đóng xe này.
- Dựng lại: `python3 tools/make_chrono_tank.py <normals.json> assets/allied`, `tools/make_chrono_tank_fx.py assets/allied`, `tools/make_wrecks.py <data.json> assets/allied assets/die euchr`, `tools/make_cameos.py <pal.json> - chronotank`.
- Chưa thử trong game.

## Radar Truck (ID `EURDT`)
Xe dò thám Tier 1, đối xứng với Humvee của America: Humvee chở được 1 lính, Radar Truck đổi chỗ chở lấy khả năng nhìn xa và dò.

| | Humvee | Radar Truck | Sensor Tower (Mental Omega) |
|---|---|---|---|
| Giá / máu / giáp | 400 / 230 / nhẹ | 600 / 240 / nhẹ | 800 / công trình đứng yên |
| Tốc độ | 11 | 10 | |
| Tầm nhìn | 9 ô | **14 ô** | 15 ô |
| Dò tàng hình, tàu ngầm | không | **9 ô** | 9 ô |
| Bóc ngụy trang (Spy, Mirage Tank) | không | **7 ô, mỗi 60 khung hình** | 9 ô |
| Súng máy (bản 100) | 32 / 20, tầm 6 | 24 / 20, tầm 5,5 | không có |
| Chở lính | 1 | không | |

- Mental Omega không có xe nào chuyên dò; xe thường của họ nhìn 6 ô, xa nhất trong số xe chế tạo được là 10. Vì vậy vai trò lấy theo Sensor Tower, nhưng chạy được nên nhìn và dò kém hơn một chút.
- Tầm nhìn 14 hợp với Grand Cannon (tầm 14) và Prism Tank: xe đứng gần tiền tuyến soi, pháo bắn từ xa.
- **Tầm nhìn quá 10 ô làm sập game gốc.** Ares thay toàn bộ phần mở bản đồ (`Hooks.Sight.cpp`) nên dùng được. Không cho `SIGHT` khi lên cấp để con số không đổi.
- **Bóc ngụy trang:** `DetectDisguiseRange` chỉ chạy cho công trình (đọc từ mã game), với xe thì `DetectDisguise=yes` chỉ giúp chính nó tự bắn Spy. Muốn cả phe thấy thì `EURDSweepAE` mang một hoạt ảnh trong suốt đếm nhịp, mỗi 60 khung hình phát `EURDScan` (`RemoveDisguise`). Không vòng sáng, không tiếng.
- **Radar quay thật:** thân xe có hai phần (`body`, `radar`), 24 khung quay trong `eurdt.hva`; `IdleRate=3` cho quay cả lúc đứng yên, một vòng 72 khung hình. Game chỉ nhớ tối đa 32 khung. Bóng của radar vẽ bằng `ShadowIndices=0,1` của Phobos.
- Hình: xe bọc thép 4x4 gầm chữ V kiểu Châu Âu, dài 63, rộng 30 (xe tải nhẹ của Mental Omega 63 x 25, Humvee của họ 54 x 28). Khi nổ thì tấm radar văng khỏi trụ.
- Giọng nói dùng chung với Humvee. AI chưa biết đóng.
- Dựng lại: `python3 tools/make_radar_truck.py <normals.json> <thư mục tạm>`, `tools/blender/to_khoi.py` hệ số 1.0 (cần bảng VPL) rồi chép vào `assets/allied`; xác xe `tools/make_radar_truck.py xac assets/allied <tạm>` rồi `tools/make_wrecks.py <data.json> <tạm> assets/die eurdt`; cameo `tools/make_cameos.py <data.json> - radartruck`; tiếng `EURadarTruckAttack`, `EURadarTruckMove`. Kiểm tra: `tests/test_radar_truck.py`.
- Chưa thử trong game.

## Prism Gunship (ID `EUPGS`)
Pháo hạm bay hạng nặng cuối trận, vai trò như Thor Gunship của Mental Omega: chậm, trâu, đi kèm và che cho quân mặt đất. Ý tưởng, tên và dáng hai đuôi từ gói của tác giả mod; model, hiệu ứng, tiếng và luật dựng lại.

| | Gói gốc | Đang dùng |
|---|---|---|
| Giá / máu / giáp | 2500 / 850 / nặng | 2000 / 780 / `airship` như Kirov |
| Điều kiện | War Factory, Air Force Command, Battle Lab | War Factory, Battle Lab, Chrono Warshop |
| Tốc độ bay | 20 | 14 |
| Tia prism | 180 mỗi 72 khung hình, tầm 9, lan 2,5 ô | 110 mỗi 60, tầm 8, lan 1 ô |
| Hệ số lên lính / xe nhẹ, vừa, nặng / nhà | gần 100% mọi thứ | 100, 90, 80 / 60, 42, 32 / 55, 50, 40, phòng thủ 35 |
| Tên lửa phòng không | 2 x 70 mỗi 50, tầm 10 | 2 x 50 mỗi 55, tầm 9 |
| Tinh nhuệ | tia 225, lan 2,8 ô | tia 125 và hai mảnh khúc xạ 35; bốn tên lửa, tầm 10 |
| Phím D | không có | màn khúc xạ |

- **Màn khúc xạ (D):** lính và xe phe mình, đồng minh trong 4 ô chịu ít hơn khoảng 23% sát thương (giáp x1,3) trong 300 khung hình. Không che công trình, không cộng dồn. Mở màn xong thì tia của xe im 120 khung hình.
- Màn có một lần dùng, nạp lại khi xe **ngừng bắn** 300 khung hình: game đặt lại đồng hồ nạp ở mỗi phát bắn (đọc từ `UnitClass::Fire`). Chưa nạp xong thì không bấm D được.
- Khác Hold the Line của MO: không làm chậm quân, nhưng che ít hơn (MO x1,5 và quân đi chậm một nửa). Khác Overdrive (nhanh hơn) và Rewind (hồi máu): chiêu này chỉ làm trâu hơn.
- Hạ mục tiêu trên giấy: GI 5 giây, Rhino 40 giây, Apocalypse 114 giây. Bị một Flak Cannon hạ trong 26 giây, một Patriot 38 giây.
- **Ba vũ khí trên một xe:** `IsGattling` một nấc, `Weapon1` đánh đất, `Weapon2` đánh máy bay, `Weapon3` chỉ gọi bằng `DeployFireWeapon=2`. Kiểu này không phát `Report` của vũ khí nên tiếng nằm ở mục art của chớp đầu nòng.
- **Hộp tên lửa nằm trên má tháp**, không ở dưới cánh như gói: game xoay mọi điểm bắn theo tháp, để dưới cánh thì tên lửa bay ra từ khoảng không khi tháp quay.
- File voxel trong gói ghi sai độ dài cột nên hình vỡ thành dải màu khi đọc theo đúng định dạng. Model mới được tạc lại từ đầu, không dùng file đó.
- Giọng nói tạm dùng của Prism Tank. AI chưa biết đóng.
- Dựng lại: `python3 tools/make_prism_gunship.py <data.json> assets/allied`, `tools/make_prism_gunship_fx.py assets/allied`, `tools/make_cameos.py <data.json> - gunship`, `tools/make_sounds.py assets/sound EUPrismGunshipAttack EUPrismGunshipScreen EUPrismGunshipMove`. Kiểm tra: `tests/test_prism_gunship.py`.
- Chưa thử trong game.

## Prism Trooper
Bộ binh công thành tầm xa, vai trò như Siege Cadre của Mental Omega: đứng ngoài tầm phòng thủ mà bắn phá, nhưng mỏng và dễ bị áp sát. Ý tưởng, tên và tranh cameo từ gói của tác giả mod; sprite dựng lại theo tranh.

| | Gói gốc | Đang dùng |
|---|---|---|
| Mở khóa | Battle Lab (Tier 3) | Barracks + Armory (Tier 2) |
| Giá / máu / giáp | 750 / 185 / flak | 600 / 150 / plate |
| Sát thương / nhịp | 115 / 75 | 45 / 55 |
| Tầm | 7,5 (tinh nhuệ 8,5) | 8 |
| Bộ binh | 30% | 70 / 55 / 45% |
| Xe nhẹ / vừa / nặng | 70 / 80 / 85% | 45 / 25 / 20% |
| Công trình gỗ / thép / bê tông | 175 / 165 / 150% | 125 / 120 / 85% |
| Tinh nhuệ | sát thương 145 | tia khúc xạ thêm 2 mảnh 25 sát thương sang mục tiêu gần |

- Tầm 8 hơn Tesla Coil (7), Gattling Cannon (6), Pillbox và Sentry Gun (5,5); bằng Prism Tower.
- Yếu với xe tăng, cùng hướng với `docs/BALANCE.md`. Bắn hạ xe tăng là việc của Estoc và Guardian GI.
- Không vào nhà dân. Trong IFV: bắn cùng loại tia, tầm 7 (ô vũ khí 18, `IFVMode=17`, tháp 3). Game gốc chỉ có 17 ô; Ares cho thêm bằng `WeaponCount` và `WeaponTurretIndex18`.
- Hiệu ứng cố ý gọn: một tia mảnh tắt sau 12 khung hình, chớp nhỏ ở đầu nòng (6 khung) và ở chỗ trúng (9 khung). Không `Bright`, không `LaserThickness`, không vòng nổ.
- Tiếng `EUPrismLanceAttack` tự tổng hợp. Giọng nói tạm dùng của GI.
- Dựng lại: `python3 tools/make_prism_trooper.py <palette.json> assets/allied`, thêm `draft` để chỉ dựng các khung chính; cameo: `python3 tools/make_infantry_cameo.py assets/allied prism`.
- Chưa thử trong game.

## SAS (ID `EUSAS`, bản 144)
Lính đặc nhiệm bơi được, cần Barracks và Air Force Command. Hình `tools/make_commandos.py`.

| | SAS | Navy SEAL (Mental Omega) |
|---|---|---|
| Giá / máu / giáp / tốc độ | 650 / 145 / flak / 7 | 600 / 170 / flak / 7 |
| MP5 giảm thanh | 48, nhịp 11, tầm 6 | 50, nhịp 12, tầm 6,5 |
| C4 | 450, nhịp 75, tầm 1,8, nhà và tàu | 1000, nhịp 100, tầm 1,83, xe, nhà và tàu |

- MP5 để 0% với nhà và tàu nên game tự chuyển sang C4. C4 nhỏ hơn SEAL và không ăn xe trên bộ: hai quả mới hạ một Power Plant.
- Không có lửa đầu nòng vì súng giảm thanh. Giọng mượn của Navy SEAL.
- Lệnh "săn địch" không tự tìm nhà để đặt C4; phải chỉ tay. AI: đội "Europe SAS Squad".

## Bulwark (ID `EUBLW`, bản 144)
Xe che chắn cấp 4, cần War Factory và Chrono Warshop. Hình `tools/make_bulwark.py`.

| | Gói gốc | Bulwark | Mental Omega |
|---|---|---|---|
| Giá / máu / tốc độ | 2000 / 780 heavy / 6 | 2000 / 720 medium / 6 | Armadillo 1200 / 790 heavy / 5 |
| Giáp cho quân quanh xe | x1,35 trong 4,5 ô | x1,3 trong 4,5 ô | Spinblade x1,3 trong 4,5 ô |
| Hồi máu | 12 mỗi giây | xe 8, lính 3 mỗi giây | Armadillo 50 mỗi 75 khung hình, một mục tiêu |
| Laser | 22, nhịp 42, tầm 6 | 26, nhịp 40, tầm 6 | |

- Không cộng dồn: đứng giữa hai Bulwark vẫn một lần giáp, một nhịp hồi, một biểu tượng khiên nhỏ góc trên trái. Công trình và máy bay không được che.
- Laser bắn rơi tên lửa đánh chặn được trong 5,5 ô (tinh nhuệ 6,5) như Estoc.
- Chuỗi hiệu ứng ba bước chép cách của Combat Medic, giải thích ngay trong `rulesmod.ini`. Lưu ý khi sửa: `Weapon=` trong hoạt ảnh luôn nổ với số `Damage` của hoạt ảnh, không phải của vũ khí, nên không hồi máu thẳng được.
- Thử trong game thật (Wine): Lancer được che sống lâu gấp đôi khi bị 3 Rhino bắn (18 và 40 giây so với 9 và 14); Apocalypse và lính cạnh xe hồi máu; Grizzly đứng sau Bulwark sống khi V3 bắn suốt trận, chiếc không có Bulwark bị hạ.
- AI: đội "Europe Bulwark Column" (1 Bulwark, 3 Lancer, 1 Halberd).

## Commander Valen (ID `EUVAL`, bản 146)
Hero của European Coalition, cần Barracks, Battle Lab và Chrono Warpshop, mỗi lần một người. Hình `tools/make_heroes.py`, mặt đồng hồ và biểu tượng `tools/make_heroes_fx.py`.

| | Commander Valen | Siegfried (Mental Omega) |
|---|---|---|
| Giá / máu / tốc độ | 1500 / 430 / 5, dịch chuyển | 1500 / 430 / 5, dịch chuyển |
| Vũ khí | 120, nhịp 40, tầm 7,5 | 100, nhịp 210, tầm 12, tối thiểu 3 |
| Làm chậm | 50% trong 60 khung | 50% trong 60 khung |
| Chiêu | Time Lock: khóa địch 3,5 ô, 75 khung | ChronoFreeze: đóng băng 3,5 ô, 240 khung, cả hai phe |
| Nạp chiêu | 360 khung | 360 khung |

- Chrono Lance mạnh với lính, tốt với xe, yếu với nhà. Kẻ trúng hiện một đồng hồ nhỏ.
- **Time Lock (phím D):** không gây sát thương. Địch trong 3,5 ô bị khóa thời gian 5 giây để quân khác kết liễu. Không khóa quân mình, nhà, công trình phòng thủ và máy bay.
- Miễn nhiễm tâm linh, không bị xe cán, tự hồi máu, phát hiện tàng hình.
- Lên IFV hoặc Halberd: bắn Chrono Lance (`IFVMode=20`, `Weapon21`), không dùng được chiêu.
- Khác gói gốc: bỏ EMP (EMP chỉ dành cho Trung Quốc), giá 1800 xuống 1500. Mượn giọng Chrono Legionnaire.

### Phím D của hai hero
- Game gốc khóa cứng lệnh D của lính khi súng đang nạp (`0x700DF7`, đúng với mọi lính có `UndeployDelay`). Yuri gốc và Siegfried cũng vậy: đang bắn thì phải ra lệnh dừng (phím S) hoặc cho bước đi, rồi mới bấm D.
- `UndeployDelay=30`, không phải 1 như Siegfried: đạn Tesla của Rhino làm choáng 15 khung; với 1 thì chiêu tắt giữa chừng và hero bắn xuống chân mình.

## Cách làm
- `ListIndex` của Ares: nhỏ đứng trước, mặc định 100, âm là ẩn. `RandomSelectionWeight=0` để lượt ngẫu nhiên trong menu không ra hai nước ẩn.
- Mọi luật khóa phe phải ghi đủ `Germans,French,British` (`tests/test_europe.py` kiểm tra).
- Câu dài không dùng `NOSTR:` được vì game cắt nhãn ở 31 ký tự. Chúng nằm trong `assets/allied/stringtable50.csf`, tạo bằng `tools/make_strings.py`; Ares tự nạp.

## Chưa làm
- Cờ, màn hình tải và cameo riêng: đang dùng của Đức.
- Model riêng cho Tier 1, Sniper và Grand Cannon.
- AI: từ bản 125 mọi đội tấn công chỉ gọi quân phe đó xây được, xem `AUTO_TEST.md`.
- Chưa thử trong game.

## Guardian GI (ID `GGI`), bản 120
Theo ý tác giả: chỉ cầm súng chống tăng và chỉ dùng vũ khí đó, như Mental Omega.

| | Game gốc | Mod | MO |
|---|---|---|---|
| Đứng | súng máy | tên lửa 40, nạp 50, tầm 5 | 40 / 50 / 5 |
| Hạ súng | tên lửa 40, nạp 40, tầm 8 | tên lửa 40, nạp 35, tầm 6 | 40 / 35 / 6 |
| Bắn máy bay | như trên | tầm cộng 3 ô | cộng 3 ô |
| Tinh nhuệ | nạp nhanh gấp đôi | sát thương x1,4 | như mod |

- Yếu với bộ binh (đầu đạn `GUARDWH` 20%): luôn cần GI hoặc xe súng máy đi kèm. Mỹ không có đơn vị này (dùng Tank Hunter).
- **Hình:** `tools/make_ggi.py` ghép nửa người lúc hạ súng của sprite gốc lên đôi chân đang đứng, đi, bắn; vẽ lại ống phóng ở các khung chết, reo mừng, xếp bao cát. Cùng cách với các bản GGI vác tên lửa phổ biến trong cộng đồng, nhưng tự dựng, không lấy file của mod khác.
- **`ggi.shp` không nằm trong repo** vì là hình gốc của game đã sửa (giống `ltnk*`), chỉ đi kèm bản đóng gói. Tự tạo: `python3 tools/make_ggi.py <ggi.shp gốc> <ggi.shp ra>`. Thiếu file này thì game dùng hình gốc.
- Cameo Tactical Chrono Shift từ bản 120 là cameo gốc của game (`CHROICON`).

## Intruder (ID `ORCA`, bản 137)
- Hình riêng `EUITR` thay hình gốc của game: máy bay cất cánh ngắn, cánh vai cụp xuống, cửa hút lớn hai bên, một đuôi đứng, bốn giá treo. Cỡ 79 x 55 x 23, mốc Harrier của Mental Omega 79 x 52 x 16, hình gốc 51 x 41 x 14.
- Chỉ đổi hình và cameo. Giá 1200$, máu 150, tên lửa 150 giữ nguyên.
- Dựng lại: `python3 tools/make_allied_jets.py <normals.json> <thư mục> euitr`, `to_khoi.py` hệ số .9.
