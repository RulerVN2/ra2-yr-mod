# Liên Xô

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

## Commissariat (ID `SVCOMM`, hình `NASCOM`; mọi nước Soviet)
Công trình đầu trận, đối xứng với Armory của Mỹ và Châu Âu. Vai trò theo Field Bureau của Mental Omega, bỏ phần nhà tù và nghiên cứu ngược.

- 800$, 1000 máu, giáp `wood`, tốn 50 điện, cần Construction Yard và Barracks, chỉ xây một.
- **Mở khóa:** Tesla Trooper, lính riêng của từng phe và chiêu Instant Shelter. Tesla Trooper vì vậy ra muộn hơn và tốn thêm 800$, đúng như Mental Omega.
- **Lính riêng:** Nga có Volt Trooper (thay Tesla Trooper) và Flame Trooper; Eastern Bastion có Tesla Trooper và Flame Trooper; Latin Union có Tesla Trooper, Firebrand và Camaleon.
- Máy tính tự xây (`AIBuildThis=yes`). Có thêm đội lính riêng cho máy từng phe. Các đội cũ có Tesla Trooper của máy chơi Nga sẽ thiếu phần lính đó.
- Dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm> commissariat`, lọc bằng `vanilla_grade.py --warm` (trừ `ngscom_a`). Cờ bay, đèn pha quét, đèn báo nháy. Khi hỏng: cờ rách, cột loa gãy, đèn tắt.

### Instant Shelter (trước bản 115 tên là Bunker Drop; chiêu `SVFieldBunkerSW`, công trình `SVBNKF`)
- Từ bản 118 chỉ Nga có chiêu này; Eastern Bastion và Latin Union có chiêu huấn luyện riêng ở Commissariat (`docs/SUPPORT_POWERS.md`).
- 800$ mỗi lần, hồi 5,5 phút, thả một Battle Bunker kèm hai Conscript. Chỉ đặt được trong 9 ô quanh Commissariat hoặc Construction Yard, trên đất liền. Mất điện thì không dùng được. Máy tính không dùng.
- Hầm thả xuống là Battle Bunker gốc: cùng tên, hình, cảnh dựng, hiệu ứng nổ, 950 máu, giáp `defense`, 5 chỗ. Tách ID chỉ để có sẵn lính bên trong. Không xây được từ thanh bên (`TechLevel=11`).
- Từ bản 77 bỏ hầm bê tông riêng của mod (Field Bunker) theo ý tác giả. Cameo của chiêu là cameo Battle Bunker gốc của game (`SidebarImage=BNKRICON`).

### Lính riêng từng phe
| | Tesla Trooper | Volt Trooper (`SVVOLT`) | Flame Trooper (`SVFLMT`) | Firebrand (`SVBRAND`) |
|---|---|---|---|---|
| Phe | Eastern Bastion, Latin Union | chỉ Nga | Nga, Eastern Bastion | chỉ Latin Union |
| Giá, máu, tốc độ | 500, 250, 4 | 550, 300, 4 | 350, 225, 5 | 400, 200, 6 |
| Vũ khí | tia 50 mỗi 60 khung hình, tầm 5 | tia 80 mỗi 75 khung hình, tầm 5,5, nhảy sang một mục tiêu gần (20) | lửa 20 mỗi 20 khung hình, tầm 5, lan 1 ô | lửa 18 mỗi 20 khung hình, để lại vết cháy trên đất |
| Mạnh với | xe | xe, và đám đông nhờ tia nhảy | lính (125 đến 150%), nhà (55%) | lính đứng yên, chặn đường, đánh úp |
| Yếu với | nhà | nhà | xe (20%) | xe (20%) |

- **Volt Trooper** theo Shock Trooper của Mental Omega: đắt hơn Tesla Trooper 50$, thêm 50 máu, hạ Rhino nhanh hơn khoảng 25%, có đầu đạn riêng `SVVoltWH` mạnh với xe hơn và yếu với lính hơn, thấy tàu ngầm và đơn vị tàng hình trong 7 ô. Vẫn nạp điện được cho Tesla Coil và không bị xe cán. Tinh nhuệ: tia nhảy sang hai mục tiêu.
- **Flame Trooper** theo Pyro của Mental Omega. **Firebrand** nhanh hơn, mỏng hơn, vết cháy dùng chung `SVNapalmRad` và `SVFireSpreadWH` với Blast Runner và Morzh bản Latin.
- Giáp `flame` (con của `flak`): lính phun lửa chỉ ăn 5% sát thương từ lửa của mod, nên không chết vì vết cháy của chính mình.
- Hình tự dựng (`tools/make_soviet_troops.py`). Volt: mũ tròn màu phe, khe nhìn sáng, giáp ngực và ủng thép trên đồ ô liu, cáp điện, thương hai chấu. Flame Trooper: áo choàng, mặt nạ phòng độc, hai bình sáng. Firebrand: mũ nồi và khăn màu phe, tay trần, một thùng napalm tròn màu cam. So với hình của MO chỉ để học độ tương phản, không dùng file của MO.
- Chỗ trúng của Volt: `SVVTH` (`tools/make_tesla_fx.py`).
- Máy tính: thêm một đội Flame Trooper cho Libya và Iraq, cạnh đội Volt của Nga và đội Firebrand của Cuba.

### Desolator và Liquidator
| | Desolator (`DESO`) | Liquidator (`SVLIQ`) |
|---|---|---|
| Phe | Nga, Latin Union | chỉ Eastern Bastion |
| Điều kiện | Barracks, nhà nghiên cứu của phe (`SVLAB`) | Barracks, Nuclear Heart |
| Giá, máu, tốc độ | 700, 190, 4 | 900, 240, 4 |
| Tia phóng xạ | 125 mỗi 50 khung hình, tầm 6 | 125 mỗi 45 khung hình, tầm 6,5, mạnh với xe hơn một chút, để lại một ô nhiễm xạ nhỏ |
| Tinh nhuệ | 160, tầm 7 | 170 mỗi 45, tầm 7,5 |
| Triển khai (D) | mức 400, bán kính 9 ô | mức 500, bán kính 10 ô |
| Xe cán | được, trừ khi đang triển khai | không |

- Bản gốc: chỉ Iraq có Desolator, 600$, cần Radar, vùng triển khai mức 500 bán kính 10 ô, tinh nhuệ 200 sát thương tầm 8. Vì giờ hai phe lớn cùng có nên lùi về Battle Lab, đắt hơn 100$ và giảm sức, theo hướng Mental Omega làm với Desolator và Eradicator.
- Ô nhiễm xạ (`SVFalloutRad`): tắt dần trong 225 khung hình, đứng yên từ đầu đến cuối mất dưới 60 máu, hại cả quân mình. Bắn dồn một chỗ thì mạnh dần tới mức 90 rồi dừng.
- Màu xanh lá vàng (`170,255,40`) để phân biệt với xanh điện của Tesla và cam của napalm. Desolator giữ màu xanh lá gốc.
- `IsDesolator=yes` của Ares bật kiểu triển khai vốn chỉ dành cho ID `DESO`; `ImmuneToRadiation=yes` khiến game chỉ phát lại khi vùng phóng xạ đã nguội (đọc từ `0x52138C`).
- Hình tự dựng (`tools/make_liquidator.py`): giữ dáng vác máy trên vai và quỳ cắm máy của Desolator; đồ bảo hộ than, tạp dề chì, giáp vai màu phe, mặt nạ mắt xanh, lò phóng xạ sau lưng. Hiệu ứng `tools/make_liquidator_fx.py`, tiếng `SVLiquidatorAttack` và `SVLiquidatorField`.
- Cameo từ tranh của tác giả mod (`tools/cameo_src/liquidator.jpg`). Giọng nói mượn của Desolator.
- Máy tính: Nga và Cuba có thêm đội hai Desolator, Libya có đội hai Liquidator, đội Desolator cũ của Iraq đổi sang Liquidator.
- Kiểm tra: `tests/test_liquidator.py`. Chưa thử trong game.

### Battle Bunker và Flak Trooper
- Battle Bunker mở khóa như bản gốc, chỉ cần Construction Yard, không cần Commissariat.
- Flak Trooper vào được Battle Bunker, kể cả hầm từ chiêu Instant Shelter (`Occupier=yes`). Cờ này của game áp dụng cho mọi nhà chiếm được, nên Flak Trooper cũng vào được nhà dân, giống Mental Omega.
- Ở trong nhà dùng `SVUCFlak`: 36 mỗi 25 khung hình như khi đứng ngoài, tầm 6, chỉ bắn mặt đất.

- Luồng lửa (`tools/make_flame_fx.py`): hạt lửa nhỏ kéo theo cụm lửa `SVFPF` mỗi khung hình, mỗi khung một hình riêng để luồng không lặp hoa văn; trúng đích dùng `SVFHX`.
- Cameo từ tranh của tác giả mod (`tools/cameo_src/volt.jpg`, `flame.jpg`, `firebrand.jpg`; `python3 tools/make_infantry_cameo.py assets/soviet volt flame firebrand liquidator`). Giọng nói mượn của Tesla Trooper và Conscript.
- Kiểm tra: `tests/test_commissariat.py`. Chưa thử trong game.

## Airbase (ID `SVAIRB`, hình `NASAPB`; mọi nước Soviet)
Sân bay dùng chung cho Russia, Eastern Bastion và Latin Union, theo đúng cách của Mental Omega (Soviet Airbase). Đóng vai trò tách khỏi Radar: không cho bản đồ nhỏ, bù lại rẻ hơn Air Force Command.

| | Air Force Command (Đồng Minh) | Airbase | Soviet Airbase của Mental Omega |
|---|---|---|---|
| Giá, máu | 1000, 1300 | 800, 1100 | 1000, 1100 |
| Radar | có | không | không |
| Số ô, chỗ đậu | 4x4, 4 | 3x5, 4 | 3x5, 4 |

- Cần Refinery và Construction Yard, tốn 50 điện, giáp `wood`. Máy tính tự xây (`AIBuildThis=yes`).
- Bốn chỗ đậu so le trên một đường băng. `DockingOffset` trong `artmod.ini` bằng `DOCK` trong `airbase.js` nhân 256 / 42,43.
- Máy bay mọi phe đậu được ở mọi sân bay (`Dock` của Intruder, Black Eagle, F-22, Thunderbird có thêm `SVAIRB`), nên chiếm được sân đối phương vẫn dùng bình thường.
- Đường băng là lớp sàn riêng (`ngsapbbb`), máy bay luôn nằm trên. Radar và ống gió: `ngsapb_a` (24 khung). Đèn chạy dọc đường băng: `ngsapb_b` (15 khung), tắt khi mất điện.
- Dựng lại: `node tools/orbital_uplink/build.js <tạm> airbase` chép vào `assets/soviet`, `dump.js`, `tools/blender/nha.py`, `tools/blender/ghep.py` (xem `WORKFLOW.md`), rồi `tools/make_airbase_lamps.py <unit.pal> <thư mục dump>`; cameo `tools/make_cameos.py <data.json> - airbase`.
- Kiểm tra: `tests/test_airbase.py`. Chưa thử trong game.

## Sapsan (ID `SVSPS`; mọi nước Soviet)
Máy bay cường kích chung của Airbase, vai trò như Foxtrot của Mental Omega. Hình tự thiết kế: hai đuôi đứng, cánh mũi nhỏ, cụm ống phóng dưới cánh.

| | F-22 Raptor | Sapsan | Foxtrot của Mental Omega |
|---|---|---|---|
| Giá, máu | 1400, 170 | 1300, 190 | 1350, 230 |
| Mỗi lần xuất kích | 2 tên lửa 105, trúng một điểm | 4 rocket 70, mỗi quả nổ lan 1 ô | tên lửa tách đầu đạn 70, nổ lan |
| Mạnh với | xe | đám lính, cụm xe nhẹ | đám lính, cụm xe nhẹ |
| Yếu với | lính | công trình (15 đến 22%) | công trình (10 đến 20%) |

- Tinh nhuệ: 6 rocket 75, tầm 7, bay nhanh hơn. Giáp `aircraft`, tự hồi máu như máy bay khác.
- Giọng mượn của phi công Krechet và phi công MiG trong game gốc. Tiếng rocket `SVSapsanAttack` tự tổng hợp.
- Máy tính Soviet có đội 3 chiếc khi đã có Airbase (đội `0F71A01A-G`, kịch bản của Harrier gốc).
- Dựng lại: `python3 tools/make_sapsan.py <normals.json> <tạm>`, rồi `tools/blender/to_khoi.py` hệ số .95, cập nhật dấu trong `tools/fit_units.json`; cameo `tools/make_cameos.py <data.json> - sapsan`.
- Kiểm tra: `tests/test_airbase.py`. Chưa thử trong game.

## Apocalypse Tank (ID `APOC`, hình `SVAPX`)
- Giá, máu, giáp, tốc độ và sức mạnh mỗi phát pháo giữ như bản gốc; thêm loạt tên lửa bắn đất. Từ bản 109 chỉ Russia có xe này, giống Mental Omega: Latin Union dùng Iron Garra, Eastern Bastion dùng Svarog Cannon.
- Hình tạc lại lần hai ở bản 104 (`tools/make_apocalypse.py`) theo tranh và gói V2 của chủ mod: bốn cụm xích rời bốn bánh, chắn bùn sọc màu phe, biển sao, mũi dốc bốn hàng gạch giáp có cáp kéo vòng quanh, hàng gân húc bùn, sáu ống khói mỗi vai, tháp boong-ke vát cạnh đinh tán có sao hai má, hai khối phóng tên lửa bốn ống ở hai sườn tháp, vòm chỉ huy kính xanh, hộp ngắm, hai ăng-ten, khoang tụ Tesla hai bên thân, hai thùng dầu nằm ngang sau đuôi.
- Khác gói V2: tạc mới từ đầu chứ không chép voxel của gói (gói có nhiều hạt lạc màu và dài 130 đơn vị). Bản này dài 108, bằng Apocalypse của Mental Omega (106); nòng ngắn và thon theo `docs/WORKFLOW.md`; thép ô liu sẫm cùng nhà với Rhino, Medved, Groza, Svarog. Chỉ số của gói (1150 máu, pháo 130, tầm 8, tên lửa 75) chưa lấy, vì giáp và sát thương đang theo thang chung của mod (`docs/ARMOR.md`).
- Cuộn Tesla trên nòng và bên thân hiện chỉ là trang trí.
- Hình cũ (khối phóng cao in búa liềm trên nóc) nằm ở commit `ffa4915` trở về trước.
- Cameo từ tranh của chủ mod (`tools/cameo_src/apoc.jpg`, lật ngang cho xe quay phải; `python3 tools/make_infantry_cameo.py assets/soviet apoc`).
- Đối chiếu Mental Omega chỉ để so cỡ, tông màu và mức chi tiết; không dùng hình hay file của MO.
- Hiệu ứng riêng (`tools/make_apoc_fx.py`): lửa nòng `VF`/`VX` nhỉnh hơn cỡ của Rhino (bản 61 thu lại theo tỷ lệ của MO, xem `docs/TANK_SHOTS.md`), chỗ trúng `SVAPH`/`SVAPHE` có quả lửa, vòng bụi tạt ngang và mảnh vỡ, chỗ tên lửa rơi `SVAPM`. Lửa nòng giật thân xe (`SVApocKick`), xe trúng đạn lắc mạnh hơn Rhino một bậc (`SVApocHitWH`), đều không thêm sát thương.
- Điểm bắn: pháo đôi `344,46,199`, tên lửa `2,130,215` (mặt hai khối phóng bên sườn).

### Loạt tên lửa bắn đất
- Học cách Mental Omega cài: `IsGattling` với `Gattling.Cycle` của Ares. Đồng hồ cộng 1 mỗi khung hình khi xe còn nhắm, bắn hoặc nạp đạn, trừ 1 khi nghỉ (đọc từ gamemd.exe `0x737086`, `0x70DE70`).
- Nhịp khi bắn liên tục: ba loạt pháo, rồi khoảng tám tên lửa phóng từng cặp, rồi lại pháo. Đổi mục tiêu giữa chừng thì số tên lửa có thể ít hoặc nhiều hơn.
- Mỗi tên lửa 40 sát thương (tinh nhuệ 50), Mental Omega là 75. Đạn bắn cầu vồng, rơi lệch tối đa 0,6 ô nên dễ trượt mục tiêu đang chạy. Tầm bằng pháo (7,5).
- Tính theo mô phỏng trong `tests/test_apocalypse.py`, so với bản gốc và coi như tên lửa trúng hết: xe giáp nặng khoảng +10%, xe giáp nhẹ khoảng +20%, lính khoảng +50% (gốc chỉ 25% sát thương lên lính), công trình khoảng -5%. Bản tinh nhuệ gần như không đổi.
- Xe kiểu này không phát `Report` của vũ khí, nên tiếng pháo và tên lửa đặt ở mục art của lửa đầu nòng.
- Tên lửa phòng không giữ như gốc.

- Trục y của voxel và FLH: số dương nằm bên trái xe (lính tay phải của game gốc có FLH ngang âm). Phù hiệu có chiều phải tính theo đó.
- Model khoảng 112.000 voxel, gần gấp đôi Rhino. Chưa thử trong game: cần xem FPS khi đông xe, xe đứng sát nhau, đi qua cầu, tên lửa bắn máy bay.

## Xe tăng chủ lực riêng của từng phe (bản 122)
Giống Mental Omega, mỗi phe Xô Viết một chiếc: Russia giữ Rhino, Latin Union có Jaguar, Eastern Bastion có Bogatyr. Cả ba chỉ cần War Factory.

| | Rhino (`HTNK`) | Jaguar (`LTJAG`) | Bogatyr (`EBBGT`) | Mental Omega: Rhino / Jaguar / Qilin |
|---|---|---|---|---|
| Phe | Russia | Latin Union | Eastern Bastion | |
| Giá (bản 168) | 850 | 700 | 850 | 850 / 750 / 900 |
| Máu, giáp | 480, medium | 380, medium | 470, medium | 480 / 435 / 510, medium |
| Tốc độ | 6 | 7 | 6 | 5 / 6 / 4 |
| Xoay thân / tháp | 7 / 10 | 8 / 14 | 7 / 10 | 8 / 9 |
| Sát thương / nhịp / tầm | 95 / 65 / 6 | 66 / 48 / 6 | 88 / 60 / 6 | 95 / 65 / 6; 85 / 65 / 6; 2 x 65 / 65 / 6 |
| Tinh nhuệ | 2 x 72 / 65 / 6 | 86 / 42 / 6,5 | 114 / 52 / 6,5 | |
| Nét riêng | phát thứ ba là đạn Tesla | rẻ, nhanh, tháp quay lẹ, bắn dày | phát thứ tư có nòng phụ bắn kèm, tổng +50% | |
| Pháo Rhino hạ trong | 25 giây | 19 giây | 24 giây | |

- **Bản 168 cân lại với tăng Đồng Minh**, số đo ở `BALANCE.md`. Dòng dưới là lịch sử của bản 122.
- **Số đã chỉnh so với bản chủ mod đưa:** Jaguar 650 → 700$, 340 → 360 máu, 65 → 60 sát thương; Bogatyr 850 → 900$, 420 → 440 máu, nhịp 58 → 60. Tốc độ tăng một bậc vì Rhino của mod chạy 6 chứ không phải 5. Tính máu nhân hỏa lực chia bình phương giá thì hai xe lời hơn Rhino khoảng 17% và 10% (bản đầu lời tới 38%); bù lại Rhino làm choáng được. `tests/test_mbt.py` giữ mức này dưới 25%.
- **Nòng phụ của Bogatyr** đếm bằng `SVRhinoCountAE` như Rhino. Đủ ba viên thì đổi sang `EBBogatyrPair`: nòng chính rồi 5 khung hình sau tới nòng phụ, mỗi viên 66 (64 trước bản 168). Không được xóa số đếm ngay trong loạt hai viên, vì xe sẽ đổi vũ khí giữa chừng; `EBBogatyrRestAE` chờ 15 khung hình rồi mới xóa.
- **Nuclear Enchantment** tác động lên mọi xe của người chơi nên Bogatyr nhận đủ: +30% sát thương, bắn nhanh hơn 10%, chạy nhanh hơn 15%, đổi lại giáp yếu đi, trong 20 giây.
- **Hình:** `tools/make_jaguar.py`, `tools/make_bogatyr.py`, rồi `tools/blender/to_khoi.py` hệ số .93 và .92. Dựng lại từ tranh, vì tháp pháo trong gói gốc bị sọc màu. Cỡ (dài kể cả nòng x ngang x cao): Jaguar 79 x 40 x 39, Bogatyr 89 x 45 x 40, Rhino 87 x 44 x 35. Bản 123 bỏ hai thùng dầu nằm ngang sau đuôi Jaguar theo ý chủ mod (cả model lẫn cameo), màu phe chuyển sang chắn bùn sau. Khung thanh uran xanh sau tháp Bogatyr là phần thêm vào cho hợp phe hạt nhân.
- **Cameo:** tranh của chủ mod (`tools/cameo_src/jaguar.jpg`, `bogatyr.jpg` kèm mặt nạ), nền trời xám chung của khối. Tên hai tranh trong gói bị đảo: tranh rừng cọ là Jaguar, tranh khu nhà máy là Bogatyr. Bogatyr lật ngang để nhìn về phía ngược với Svarog.
- Âm thanh `LTJaguarAttack`, `EBBogatyrAttack`, `LTJaguarMove`, `EBBogatyrMove`; giọng nói mượn xe Xô Viết.
- **Máy tính:** năm đội Rhino dùng chung của mọi phe Xô Viết chia thành ba bộ, mỗi phe gọi xe của mình; đội đi kèm Vulcan, Svarog, Strazh cũng đổi theo.
- Muốn trả Rhino cho cả ba phe: xóa hai dòng `Owner`, `RequiredHouses` trong `[HTNK]`.
- Chưa thử trong game.

## Rhino Tank (ID `HTNK`, hình `SVRHN`)
- Giữ nguyên giá, máu, giáp, tốc độ, sát thương, tầm và nhịp bắn của bản gốc. Chỉ đổi hình, cameo, tiếng, hiệu ứng và cảm giác bắn.
- Giữ nét nhận ra ngay: thân thấp bè ngang, tháp vòm, cặp thùng dầu màu phe ở hai góc sau, một khẩu pháo. Lấy cảm hứng từ tông ô liu và cách đặt màu phe của Rhino trong Mental Omega; khối tự dựng, không lấy file của Mental Omega hay game gốc.
- Nặng hơn: xích rộng hở bánh lớn, váy thép năm tấm chồng mép, gạch giáp ở mũi và má tháp, khúc gỗ chống lầy sau đuôi, nòng dày có loa giảm giật. Sao vàng trên nền màu phe để cùng nhà với Apocalypse.
- Tiếng riêng: pháo `SVRhinoAttack` trầm, cụt, có tiếng khóa nòng; động cơ `SVRhinoMove` là máy dầu nổ chậm.
- Khi bị phá: tháp bật tung, sau đó hai thùng dầu nổ tiếp (`SVRHNDIE`, `SVRHNDI2`).

### Sức nặng khi bắn
- `TurretRecoil` không dùng được: game chỉ đọc giật nòng khi vẽ công trình và xe thân SHP, không đọc khi vẽ xe thân voxel (xem mã máy của gamemd.exe).
- Thay bằng `Rocker` của đầu đạn. Lửa đầu nòng `KH`/`KX` nổ `SVRhinoKick` một lần ngay miệng nòng nên thân xe bị hất ngược hướng bắn, tính ra khoảng 2,5 độ.
- `ExtraWarheads=SVRhinoHitWH` làm xe trúng đạn lắc khoảng 2 độ, xe nhẹ lắc nhiều hơn. `CellSpread=0` nên chỉ xe trong đúng ô đó bị lắc.
- Xe đứng ngay trước đầu nòng, trong khoảng 2 ô, cũng rung nhẹ theo. Muốn mạnh hay nhẹ hơn thì sửa `Rocker.AmplitudeOverride`; công thức ghi trong `rulesmod.ini`.
- `Weight` không khai thì game lấy 1, quá nhẹ, nên các xe chiến đấu của mod đều đã khai (3,5 cho xe tăng, 2 đến 2,5 cho xe nhẹ). Chỉ số này chỉ ảnh hưởng độ lắc.
- Dựng lại: `python3 tools/make_rhino.py <normals.json> assets/soviet`, rồi `tools/make_wrecks.py ... svrhn` và `tools/make_cameos.py ... rhino`. Kiểm tra: `tests/test_rhino.py`. Chưa thử trong game.

### Phát thứ ba là đạn Tesla

Mỗi xe tự đếm phát bắn của riêng nó: hai phát thường, rồi một phát Tesla, rồi đếm lại. Số đếm giữ nguyên khi xe chạy, nghỉ hay đổi mục tiêu.

- **Tầm bắn, tốc độ bắn, sát thương lên xe và công trình:** bằng phát thường.
- **Mạnh hơn với lính (như Mental Omega):** 60% sát thương lên mọi loại lính, phát thường chỉ 25% (15% với giáp plate); lan 0,6 ô thay vì 0,3. Xe tinh nhuệ vốn đã 100% với lính nên chỉ thêm phần lan.
- **Choáng:** lính và xe địch đứng im, không bắn được trong 15 khung hình, tức khoảng 0,5 giây khi game chạy 30 khung hình mỗi giây. Game chạy nhanh hơn thì ngắn hơn. Công trình, phòng thủ, đồng minh và mục tiêu đang được Iron Curtain che thì không bị choáng.
- **Tinh nhuệ:** bắn 2 viên mỗi loạt nên đếm theo loạt; phát Tesla là một viên 180, bằng cả loạt.
- **Cách làm:** `FeedbackWeapon` gắn `SVRhinoCountAE` lên chính xe; `AttachEffect.CheckOnFirer` khóa vũ khí chính khi đủ số và mở vũ khí phụ `SVRhinoTesla`; bắn xong `SVRhinoReset` xóa số đếm.
- **Chỉnh thời gian choáng:** sửa `Duration` của `SVRhinoStunAE`.
- **Hình thức theo cách Mental Omega làm:** không có tia sét nối hai xe. Lửa nòng và đường đạn y hệt phát thường; chỉ cú nổ ở đích đổi thành chớp điện xanh có vài tia ngắn rồi tan thành khói (`SVTHT`, tinh nhuệ `SVTHTE` to hơn), kẻ bị choáng nhảy vài tia lửa nhỏ. Bản đầu dùng `IsElectricBolt`, người dùng bảo không đúng.
- Đầu đạn `SVRhinoTeslaWH`/`SVRhinoTeslaEWH` chép từ `AP`/`RHINAPE` gốc, chỉ khác phần đánh lính và tầm lan.
- Hiệu ứng vẽ bằng `tools/make_tesla_fx.py`; tiếng `SVRhinoTeslaAttack` tổng hợp bằng `tools/make_sounds.py`.

## Tesla Groza (ID `TTNK`, hình `SVGRZ`, chỉ Nga; trước là Tesla Tank)
- Groza (Гроза) nghĩa là giông bão, cùng cách đặt tên Nga với Medved và Krechet.
- Giá, máu, giáp, tốc độ, tầm, nhịp bắn và giọng nói giữ như bản gốc. Chỉ đổi tên, hình, cameo, tia điện, tiếng và hoạt ảnh phá hủy.
- Hình tự tạc (`tools/make_groza.py`): giữ dáng cũ là hai cuộn Tesla kẹp hai bên tháp trên thân bè. Cuộn ngắn và mập, có lõi đồng, ba đĩa sứ và quả cầu phóng điện to (bản đầu nòng dài, người dùng thấy thiếu lực); mũi bọc giáp, xích trước lộ ra. Chi tiết: tấm giáp hông đinh tán có dấu tia sét vàng, xẻng, cuộn cáp, mắt xích dự phòng ở mũi, đèn pha, quạt tản nhiệt, ống xả, ống phóng khói và hộp nối dây trên tháp; sau xe là máy phát với cánh tản nhiệt và ba cột sứ.
- Mỗi loạt là 2 tia, mỗi cuộn một tia, cách nhau 4 khung hình. Tổng sát thương 2 × 68 = 136 thay cho 135, tinh nhuệ 2 × 75 = 150 như cũ. Đạn tinh nhuệ gốc tách 2 tia phụ; giờ mỗi tia tách 1 nên tổng vẫn là 2 (`SVGrozaBounce`).
- Sức nặng khi bắn: chớp và sét chỗ trúng to, tiếng có cú đấm trầm, xe trúng đạn lắc nhẹ (`SVRhinoHitWH`, không gây thêm sát thương).
- `SVGrozaWH`/`SVGrozaEWH` chép từ `Electric` gốc, chỉ đổi hình chỗ trúng và thêm ánh chớp xanh. Màu tia đặt bằng `Bolt.Color1..3` của Ares.
- Hiệu ứng `SVGZM` (chớp ở đầu cuộn), `SVGZH`/`SVGZHE` (sét bò sát đất) vẽ bằng `tools/make_tesla_fx.py`. Khác đạn Tesla của Rhino: Rhino là đạn pháo, không có tia nối; Groza là tia điện thật.
- Khả năng nạp điện cho Tesla Coil (`AssaultBolt`) giữ nguyên. Kiểm tra: `tests/test_groza.py`. Chưa thử trong game.

## Krot Repair Truck (ID `SVKROT`, cả ba phe, bản 169)
Xe sửa chữa 6x6, mẫu và tranh của tác giả mod. Lấp chỗ thiếu sau khi bỏ Service Depot: Đồng Minh có Engineer trong xe IFV, Xô Viết trước đó không có gì.

| | Repair Drone (Mental Omega) | Gói gốc | Bản 169 |
|---|---|---|---|
| Giá | 900 | 600 | 600 |
| Máu / giáp / tốc độ | 280 / riêng / 9, bay là là | 240 / light / 7 | 240 / light / 7 |
| Hồi mỗi khung | 50 / 80 = 0,63 | 20 / 15 = 1,33 | 20 / 30 = 0,67 |
| Tầm | 5 | 4 | 4 |
| Cỡ model (dài x ngang x cao) | 35 x 37 x 37 | 51 x 28 x 34 | 70 x 32 x 40 |

- Nhịp hồi giảm một nửa so với gói: ở mức 1,33 một xe 600$ gần xóa sạch sức bắn của một Rhino (95 / 65 = 1,46), hai xe đứng cạnh nhau là bất tử.
- Chỉ sửa xe phe mình và đồng minh; không sửa lính, nhà, chính nó. Không có súng, không lên cấp (như Mental Omega). Đứng yên thì tự tìm xe hỏng trong 6 ô.
- **Bẫy của game:** xe có vũ khí hồi máu ở chế độ Guard thường chỉ quét 2 ô quanh nó (số cứng trong `gamemd.exe`, 0x6F9030). `DefaultToGuardArea=yes` (cách của Repair Drone) cho nó về Area Guard sau mỗi lệnh đi nên quét đủ rộng.
- Thử trong game (Wine): bấm cho đi rồi để yên, Krot tự lái tới sửa Rhino còn 23% rồi Apocalypse về đầy; lính bị thương và xe địch bên cạnh không được sửa.
- Đánh 7 Bulldog (4900$), quân hai bên lao vào nhau: 5 Rhino thua cả hai chiều (đối phương còn 2 và 3 đến 4 xe); 5 Rhino + 1 Krot (4850$) thắng một chiều (còn 1 đến 2), thua chiều kia (đối phương còn 4); 6 Rhino (5100$) thắng cả hai (còn 3). Trong một trận chớp nhoáng thêm xe tăng vẫn lợi hơn, Krot đáng tiền ở quãng giữa hai trận.
- Mở ngay ở War Factory. Máy tính chơi Xô Viết có ba đội "Repair Column": 4 đến 5 xe tăng chủ lực kèm một Krot.
- Hình dựng lại vì model gói ngắn hơn Medved, tháp che gần hết xe và thân gần trắng: `tools/make_krot.py`, `tools/blender/to_khoi.py` hệ số .76, xác xe `make_wrecks.py svkrot` (`svkrtdie`, `svkrtdi2`).
- Cameo: `tools/cameo_src/xe/svkrt.jpg` qua `make_vehicle_cameos.py`; xe giữ nguyên, nền đổi sang trời xám và đất tuyết của bộ Xô Viết, quay đầu sang trái.
- Âm thanh `SVKrotWeld` tự tổng hợp. Kiểm tra: `tests/test_krot.py`.

## Medved APC (ID `SVMDV`, chỉ Nga)
- Thay hẳn Flak Track cho Nga (`[HTK] ForbiddenHouses=Russians`). Các nước Soviet khác giữ Flak Track. Mở khóa cùng lúc, cùng nhà xây.
- Tham chiếu cặp Halftrack / Tigr APC của Mental Omega: ở đó Tigr đắt hơn 9%, nhiều máu hơn 17% và lên một bậc giáp, chở 3 lính thay vì 2, chậm hơn một nấc. Flak Track gốc đã là giáp `heavy` nên phần bậc giáp đổi thành máu.

| | Flak Track | Medved APC |
|---|---|---|
| Giá | 500 | 600 |
| Máu | 180 | 240 |
| Chở lính | 2 | 3 |
| Tốc độ | 8 | 7 |
| Bắn đất (số từ bản 100) | một súng máy 12,7 mm, 36 mỗi 20 khung hình, tầm 6 | cặp đại liên 14,5 mm, 40 mỗi 20 khung hình, tầm 6 |
| Bắn máy bay | flak | flak, y hệt |

- So với phát flak bắn đất của Flak Track gốc: đại liên ngang về sát thương một mục tiêu là lính không giáp, mất phần nổ lan, bù lại ăn được xe nhẹ. Súng máy của Flak Track mới yếu hơn cặp này khoảng 17%. `OpportunityFire=yes`: vừa chạy vừa tự bắn mục tiêu trong tầm.
- Lính trong xe thoát ra khi xe nổ theo cách mặc định của Ares, không đặt tỉ lệ như Mental Omega vì sẽ làm yếu đi.
- Hình tự tạc (`tools/make_medved.py`): giữ bánh trước và xích sau của Flak Track; thân hộp giáp vát, lỗ châu mai, váy thép, cản húc, bạt cuộn sau đuôi. Hai nòng flak chếch lên hai bên tháp để nhìn là biết bắn được máy bay.
- Giọng nói mượn của Flak Track. Máy tính chơi phe Nga chưa biết xây xe này. Kiểm tra: `tests/test_medved.py`. Chưa thử trong game.

## Flak Track (ID `HTK`, hình `SVFLT`; mọi nước Soviet trừ Nga)
- Chở 2 lính (bản gốc 5), Medved chở 3. `mod/aimod.ini` hạ ba đội của máy đi bằng xe này cho vừa chỗ: 5 Terrorist, 5 Engineer, 3 Crazy Ivan thành 2 mỗi loại.
- Đổi hình, cameo, hoạt ảnh phá hủy và vũ khí bắn đất. Giá, máu, flak bắn máy bay và giọng nói giữ nguyên bản gốc.
- **Súng máy tự vệ 12,7 mm** thay cho phát flak bắn đất của bản gốc: 36 sát thương mỗi 20 khung hình (bản 100, cũ 25), tầm 5, trúng ngay và không lan. Với một lính thấp hơn flak cũ khoảng 17% (1,25 so với 1,5 mỗi khung hình) và mất phần nổ lan, đổi lại không còn bắn tản; với xe nhẹ và xe tăng thì khá hơn. Vẫn yếu hơn cặp 14,5 mm của Medved.
- Hình tự tạc (`tools/make_flaktrack.py`): giữ dáng xe tải nửa xích mũi dài, ca bin trước, thùng hở sau và một khẩu flak trên thùng. Thêm ca bin bọc thép, vách thùng loe có tấm màu phe, lá chắn hai cánh mang sao, súng máy nằm ngang bên phải lá chắn, băng đạn đứng, tời cáp ở cản trước.
- Không lẫn với Medved: Medved là hộp giáp kín, nhiều nòng ở giữa xe; Flak Track là thùng hở, một nòng dài có lá chắn ở phía sau.
- `TurretOffset=-80` giữ như bản gốc, điểm bắn nằm đúng đầu nòng mới: súng máy `123,40,173`, flak `139,0,207`.
- Hai phe Eastern Bastion và Latin Union theo thiết kế sẽ dùng chung xe này; khi tách phe có thể sơn riêng.
- Kiểm tra: `tests/test_flaktrack.py`. Chưa thử trong game.

## Bombardier (ID `SVBMB`; chỉ Eastern Bastion, tạm: Libya, Iraq)
Bộ binh pháo nặng có khiên, tier 2. Mẫu gốc và tranh cameo do tác giả mod làm.

- 650$, 260 máu, giáp `plate`, tốc độ 3, không bị xe cán, chiếm 2 chỗ trong xe chở quân. Cần Barracks và Radar.
- Pháo không giật: 115 sát thương mỗi 72 khung hình, tầm 6 (tinh nhuệ 140 mỗi 64, tầm 6,8). Không bắn được máy bay.
- **Khiên:** đứng yên thì chống khiên, giáp nhân 1,3 (bớt khoảng 23% sát thương). Bước đi là mất, đứng lại 30 khung hình thì có lại. Dùng `AttachEffect` của Phobos với `DiscardOn=move,entry`, không có vòng sáng hay biểu tượng.
- **Vai theo bảng hệ số của mod:** xe 100 / 95 / 90%, công trình phòng thủ 95%, nhà thường 45 đến 60%, lính 25 đến 35%. Bản mẫu cho lính ăn 75 đến 85% và nhà 100 đến 125%, tức mạnh với mọi thứ, nên đã hạ.
- Vào được nhà dân và Battle Bunker, nhưng dùng vũ khí riêng nhẹ hơn (80 sát thương) vì hầm chứa 5 người.

| Giây để hạ (chưa lên cấp) | Rhino | Abrams | Apocalypse | Tesla Coil | GI |
|---|---|---|---|---|---|
| Bombardier (650$) | 20 | 25 | 46 | 40 | 17 |
| Tank Hunter của Mỹ (300$) | 27 | 36 | 67 | 79 | 51 |
| Volt Trooper của Nga (550$) | 29 | 32 | 60 | 161 | 10 |

- Hình: `tools/make_bombardier.py`, 197 khung, không bò. Khi rảnh thì quỳ, chống khiên xuống đất và nạp đạn. Vụ nổ `svbmh`: `tools/make_bombardier_fx.py`. Âm thanh `SVBombardierAttack`. Cameo: `tools/cameo_src/bombardier.jpg`. Giọng nói mượn Conscript.
- Máy tính: đội 3 Bombardier và 4 Conscript khi đã có Radar.
- Kiểm tra: `tests/test_bombardier.py`. Chưa thử trong game.

## Morzh (ID `SVMRZ`, `SVMRZL`; hình `SVMRZ`, dưới nước `SVMRZW`; mọi nước Soviet)
Tên tiếng Nga nghĩa là hải mã. Xe lội nước bọc thép chở lính và phun lửa, đối xứng với Borillo của Mental Omega.

- 1000$, 700 máu, giáp nặng, tốc độ 6, chở 6 lính (không chở xe), cần War Factory và Radar. Thấy được tàu ngầm và đơn vị tàng hình trong 7 ô. Cán được lính.
- Vũ khí: hai ống phun lửa ở mũi, mỗi loạt 2 x 12 sát thương, nhịp 18 khung hình, tầm 5, lan 1,5 ô. Tổng gần bằng Mental Omega (45 mỗi 35 khung hình). Lính ăn 125 đến 150%, nhà 50%, phòng thủ 65%, xe chỉ 20%. Không bắn được máy bay.
- **Bản Latin Union** (tạm: Cuba): sát thương mỗi loạt thấp hơn một chút (2 x 11) nhưng để lại vết xăng cháy trên đất, dùng chung `SVNapalmRad` và `SVFireSpreadWH` với Blast Runner.
- Xe không có tháp, phải quay mũi về phía địch. Điểm yếu là pháo chống tăng tầm xa và máy bay.
- Đi dưới nước theo kiểu Robot Tank (`SpeedType=Hover`, `MovementZone=AmphibiousDestroyer`), chạy bằng cơ chế xe xích. `WaterImage=SVMRZW` (Ares) đổi hình khi ở dưới nước: thân chìm đến vây thép, tấm chắn sóng dựng lên, ống thở kéo cao, có bọt sóng.
- Hình tự tạc (`tools/make_morzh.py`): thân thuyền ôm hai xích, hai ống phun lửa như cặp ngà, hai cửa nóc dài cho lính. Xác xe: thêm `xac` vào lệnh để tách buồng lái cho `make_wrecks.py`. Âm thanh `SVMorzhAttack`, `SVMorzhMove`.
- Giọng nói mượn giọng xe Soviet chung. Máy tính có đội ba Morzh và đội hai Morzh kèm hai V3 (Latin: hai Vulcan) từ bản 143. Kiểm tra: `tests/test_morzh.py`. Chưa thử trong game.

## V3 Launcher (ID `V3`, hình `SVV3`; mọi nước Soviet)
- Vẫn là xe xích phóng một quả tên lửa đặt nghiêng trên lưng như bản gốc. Hình tự tạc (`tools/make_v3.py`): hai ca bin trước, giàn nâng, thùng dụng cụ; sau khi phóng xe còn lại giàn trống (`SVV3WO`).
- Tên lửa sơn tối màu thép súng, mũi và cánh màu phe đã dịu lại; dùng chung cho lúc nằm trên xe và lúc bay (`SVV3R`).

| | Bản trước | Bản này |
|---|---|---|
| Tên lửa: tốc độ, máu | 15, 50 | 22, 120 |
| Thời gian nạp quả mới | 400 khung hình | 340 |
| Tầm | 5 đến 18 | 6 đến 18 |
| Đường bay | nâng mũi 60 khung hình, trần 768 | nâng mũi 24 khung hình, tăng tốc gấp 5, trần 1024 |

- Sát thương mỗi quả (250), giá và máu xe giữ như bản 66. Mental Omega cho tên lửa nhanh hơn nữa (26, máu 220); ở đây để thấp hơn để phòng không vẫn kịp bắn hạ.
- Thông số đường bay nằm trong `[General] V3Rocket*`, chỉ tác động tới V3. Khói phóng và vệt khói đặt bằng `Missile.TakeOffAnim`, `Missile.TrailerAnim` của Ares. Hiệu ứng vẽ bằng `tools/make_v3_fx.py`.
- Âm thanh riêng: `SVV3Launch`, `SVV3Impact`. Có xác nổ hai kiểu. Cameo `svv3ic.pcx`, `svv3el.pcx`.
- Kiểm tra: `tests/test_v3_sentry_tanya.py`. Chưa thử trong game.

## Ba xe cảm tử: Demolition Truck, Warhead Carrier, Blast Runner
Mỗi nước Soviet một bản. Eastern Bastion và Latin Union chưa tách thành nước riêng nên **tạm** đặt vào chỗ của Libya, Iraq và Cuba; không có ý gắn các nước đó với hai khối này.

| | Bản gốc | Demolition Truck | Warhead Carrier | Blast Runner |
|---|---|---|---|---|
| ID, hình | `DTRUCK` | `DTRUCK`, `SVDMT` | `SVWHC` | `SVBRN` |
| Phe | Libya | Nga | Eastern Bastion (tạm: Libya, Iraq) | Latin Union (tạm: Cuba) |
| Giá, máu, tốc độ | 1500, 150, 5 | 1300, 350, 6 | 1600, 480, 5 | 800, 200, 9 |
| Sát thương ở tâm, bán kính | 300, 8 ô | 180, 8 ô | 210, 8 ô | 130, 5 ô |
| Lính ăn | 100% | 15 đến 20% | 20 đến 25% | 40 đến 55% |
| Để lại | phóng xạ 100 | không | phóng xạ 200 | xăng cháy, bán kính 5 ô |

- **Hạ sức theo Mental Omega:** Demolition Truck dùng đúng sát thương, độ lan và hệ số giáp của bản đó (180; 20/20/15/100/90/80/110/140/40; phòng thủ 160%). Một xe không diệt nổi một xe tăng lành: Rhino mất 35%, Abrams 27%, Apocalypse 14%. Vai chính là phá phòng thủ và nhà.
- **Không nổ dây chuyền:** lớp giáp riêng `bomb` chỉ ăn 25% ba vụ nổ này (bản gốc một xe nổ là cả đoàn nổ theo).
- **Phím triển khai** cho nổ tại chỗ (`Deployer`, `DeployFire`, `DeployFireWeapon=0`). Bị bắn hỏng cũng nổ như vậy. Không tự lao vào địch khi chưa có lệnh. `Size=6` nên không lên được xe chở quân.
- Vùng xăng cháy của Blast Runner dùng cơ chế phóng xạ tùy biến của Phobos (`[RadiationTypes] SVNapalmRad`, màu cam, đầu đạn `SVNapalmWH`), chỉ hại lính và xe nhẹ, không hại công trình. Bảy vệt lửa là hình (`SVFireSpreadWH` qua `ExtraWarheads`).
- Hình tự tạc (`tools/make_demo_trucks.py`): xe tải mũi dài chở quả bom có cánh đuôi thò ra sau; xe tám bánh mang thùng chì đứng, khe sáng xanh, nắp vẽ dấu phóng xạ; xe khung ống bốn bánh buộc thùng xăng và thuốc nổ. Vụ nổ `tools/make_demo_fx.py`: quả lửa, nấm hạt nhân nhỏ, lửa xăng. Âm thanh `SVDemoBlast`, `SVNukeBlast`, `SVNapalmBlast`.
- Máy tính: đội cảm tử của Libya chuyển sang Warhead Carrier. Từ bản 143 máy Russia gọi Demolition Truck, Latin gọi đôi Blast Runner.
- Kiểm tra: `tests/test_demo_trucks.py`. Chưa thử trong game.

## Svarog Cannon (ID `EBSVG`, chỉ Eastern Bastion)
Xe pháo hạt nhân dựng theo tranh của chủ mod. Chậm, trâu, bắn được bộ binh, xe, tàu và công trình; không bắn được máy bay.

| | Svarog Cannon | Apocalypse | Nuwa Cannon (Mental Omega) |
|---|---|---|---|
| Giá, máu, tốc độ | 2100, 1120, 3 (1250 máu trước bản 152) | 2000, 1000, 4 | 2000, 1180, 4 |
| Vũ khí | 200 mỗi 120 khung hình, tầm 2 đến 9 | 2 x 110 mỗi 80, tầm 7,5 | 130 mỗi 120, tầm 1 đến 8,5 |
| Nổ lan, phóng xạ | 2 ô, 80 | không | 2 ô, 100 |
| Giây hạ Rhino / Abrams / Tesla Coil | 15 / 19 / 30 | 11 / 14 / 22 | |

- **Thay chỗ Apocalypse ở Eastern Bastion** từ bản 109 (Apocalypse chỉ còn ở Russia). Hai đội Apocalypse của máy tính đổi thành hai Svarog kèm hai Bogatyr (khó) và một Svarog (vừa).
- **Vai trò:** phá đội hình đông và công trình từ xa. Đấu tay đôi vẫn thua Apocalypse. Một phát hạ một GI; nổ lan trúng cả quân mình.
- **Điểm yếu:** pháo cố định nên phải xoay cả xe (`ROT=3`), đạn bay cầu vồng nên xe đang chạy có thể né, không bắn được mục tiêu sát dưới 2 ô, sợ máy bay và tâm linh.
- Bị phá thì lò phản ứng rò rỉ: nổ nhẹ 65, phóng xạ 80 (Nuwa Cannon cũng vậy).
- So với gói gốc của chủ mod: bỏ khiên ERA 350 máu, hiệu ứng làm mềm giáp 25% và diệt lính trong nhà, vì cộng dồn thì quá mạnh so với Nuwa Cannon; giữ giá, máu, mã `EBSVG`.
- Hình tự dựng (`tools/make_svarog.py`, rồi `tools/blender/to_khoi.py` hệ số .95). Model trong gói dài khoảng 50 đơn vị và dùng bảng màu khác nên vào game sẽ nhỏ và sai màu. Loa giảm giật rộng 20% thân xe, hơn mức 15% của xe tăng, vì khẩu pháo lớn là nét riêng của xe này.
- Bản 137 thu còn 90% (hệ số trong `tools/fit_units.py`): 92 x 50 x 45, mốc Nuwa Cannon của Mental Omega 73 x 47 x 33.
- Xác nổ hai kiểu, pháo bật khỏi bệ: thêm `xac` vào lệnh rồi `make_wrecks.py`. Đạn, vệt và vụ nổ: `tools/make_svarog_fx.py`. Âm thanh `SVSvarogAttack`, `SVSvarogImpact`. Giọng nói mượn Apocalypse.
- Cameo từ tranh của chủ mod (`tools/cameo_src/svarog.jpg`).
- Máy tính Eastern Bastion có Nuclear Heart thì gọi đội một Svarog Cannon và hai Bogatyr.
- Kiểm tra: `tests/test_svarog.py`. Chưa thử trong game.

## Strazh (ID `EBSTR`; chỉ Eastern Bastion)
Xe phòng không phóng xạ. "Strazh" (страж) là lính canh, người gác. Ý tưởng của chủ mod: dựa trên Sentinel của Mental Omega, hai khẩu súng bắn tia phóng xạ, vừa gây sát thương vừa làm yếu giáp máy bay địch.

| | Strazh | Sentinel (Mental Omega) | Linebacker (mod này) |
|---|---|---|---|
| Giá, máu, giáp | 1400, 500, vừa | 1500, 540, vừa | 1200, 400, vừa |
| Tốc độ, tầm bắn | 6, 10,5 | 5, 10,5 | 6, 10 |
| Vũ khí | 2 luồng tia, một đợt 20 x 12 trong 57 khung hình, nghỉ 30 | 6 đạn x 70 mỗi 121 khung hình | tên lửa nhả dần |
| Sát thương mỗi giây | 41, lên 55 khi giáp bị ăn mòn | 52 | |
| Làm yếu giáp | có, mọi đơn vị phe mình đều hưởng | không | không |
| Bắn mặt đất | không | không | không |
| Chọn mục tiêu | nhiều máu trước | nhiều máu trước | gần trước |

- **Ăn mòn giáp (`EBStrazhAE`):** trúng tia thì mục tiêu chịu thêm 33% sát thương từ mọi đơn vị trong 10 giây. Không cộng dồn: trúng lại chỉ tính lại 10 giây, dù bao nhiêu xe cùng bắn. Dấu hiệu là một mũi tên xanh nhỏ chỉ xuống, đứng yên bên phải mục tiêu, không phủ màu lên thân; theo cách của Mental Omega (`AE-X-D`), hình tự vẽ.
- **Cách dùng:** một hai chiếc đi cùng Flak Track hoặc Flak Trooper lợi hơn cả đoàn Strazh. Một mình thì mạnh ngang Sentinel; có thêm hỏa lực phòng không khác thì hơn.
- **Khắc chế:** không tự vệ được trước xe tăng và lính.
- **Tia đốt liên tục:** lấy ý từ Shadray Torch Tank của Mental Omega (1600$, luồng sóng `IsMagBeam` giữ trên mục tiêu, bắn máy bay lẫn mặt đất). Game chỉ cho mỗi xe giữ một luồng sóng, không đủ cho hai súng, nên Strazh dùng `IsRadBeam` bắn nối: mỗi 3 khung hình một phát, đổi bên, mỗi tia sống 8 khung hình. Kết quả là hai luồng liền mạch bám theo máy bay, đốt gần 4 giây rồi nghỉ 2 giây. Đầu nòng có quầng sáng nhỏ (`EBSBM`), chỗ tia chạm có đốm cháy (`EBSBH`).
- **Cách làm:** game lấy điểm bắn của tia từ vũ khí `Primary`, nên súng này phải nằm ở `Primary`; hai điểm bắn đặt bằng `Burst0/Burst1`, các phát sau game tự đổi bên theo số lẻ chẵn. Tiếng bắn gọi theo từng phát nên phải để `Limit=2`. Đạn có `AA=yes, AG=no`. Vùng nổ chỉ nửa ô để không ăn mòn nhầm máy bay phe mình bay cạnh.
- **Hình:** `tools/make_strazh.py`, rồi `tools/blender/to_khoi.py` hệ số .95. Cỡ 75 x 34 x 44, Sentinel 67 x 32 x 29 (Strazh cao hơn vì súng nâng sẵn và có chảo dẫn bắn), Rhino 87 x 44 x 35. Màu xanh của ống phóng dùng số 173 đến 175: các số 168 đến 172 bị bảng đổ sáng của game đẩy thành trắng.
- Xác nổ hai kiểu, cameo dựng từ chính khối này (`make_cameos.py`, mục `strazh`), mũi tên `tools/make_strazh_fx.py`, âm thanh `EBStrazhAttack`. Giọng nói mượn Flak Track.
- Máy tính Eastern Bastion có Nuclear Heart thì cho Strazh đi cùng Bogatyr, và thêm một chiếc vào đội hai Svarog Cannon.
- Kiểm tra: `tests/test_strazh.py`. Chưa thử trong game.

## Camaleon (ID `LTCML`, lúc cải trang `LTCMLD`; chỉ Latin Union)
Du kích rừng: nửa SEAL (biệt kích bắn lính), nửa Arsonist (cải trang đốt nhà) của Mental Omega. Mẫu gốc và tranh cameo do tác giả mod làm.

| | Camaleon | SEAL (MO) | Arsonist (MO) |
|---|---|---|---|
| Giá, máu | 800, 160 | 600, 170 | 1000, 140 |
| Bắn lính (giáp `flak`, mỗi giây) | 38, gấp 2,5 lần GI của mod | 72, gấp 8 lần GI của MO | không có súng |
| Đánh nhà | bom cháy, nổ sau 540 khung hình, kỹ sư gỡ được | C4 1000, nổ sau 100, không gỡ được | bom cháy, 540, gỡ được |
| Cải trang | có, nhưng khi đó không bắn được | không | luôn luôn |
| Lội nước | không | có | không |

- **Phím triển khai đổi chế độ.** Cầm súng: AK tầm 6, chỉ giỏi bắn lính. Cải trang: bấm vào một lính bất kỳ để lấy hình của người đó, bấm vào nhà địch để đặt bom.
- **Đặt bom xong là lộ mặt**, tự trở lại cầm súng. Muốn đốt nhà nữa phải triển khai và cải trang lại từ đầu.
- **Một quả bom:** nổ 150, rồi đám lửa đốt thêm 10 lần 50: 650 lên nhà gỗ và thép, 520 lên bê tông, 390 lên công trình phòng thủ. Nhà nhỏ thì sập, nhà lớn như Construction Yard hay War Factory cần hai quả. Để lại vết xăng cháy `SVNapalmRad`.
- **Khắc chế:** chó và mọi đơn vị nhận ra gián điệp (`DetectDisguise`), Radar Truck; kỹ sư gỡ bom; xe tăng.
- **Cách đổi chế độ:** `Convert.Deploy` của Ares chỉ chạy với xe. Lính thì "triển khai để bắn", phát bắn có `FeedbackWeapon` (Phobos, từ 0.4.0.1) nổ lên chính người bắn bằng đầu đạn có `Convert.From/To`. Ghi chú chi tiết nằm ngay trên `[LTCML]` trong `mod/rulesmod.ini`. Đừng bỏ loại trung gian `LTCMLX`: thiếu nó thì hai chế độ đổi qua đổi lại mãi.
- Hình: `tools/make_camaleon.py`, 221 khung mỗi chế độ, không bò. Cải trang thì khăn che mặt, súng khoác lưng, tay xách bình cháy; chỉ người chơi sở hữu mới thấy hình này. Cameo: `tools/cameo_src/camaleon.jpg`. Giọng nói và tiếng AK mượn Conscript.
- Máy tính Latin Union có Radar thì gọi đội hai Camaleon và năm Conscript, chỉ dùng chế độ cầm súng.
- Kiểm tra: `tests/test_camaleon.py`. Chưa thử trong game.

## Iron Garra (ID `LTMST`; chỉ Latin Union)
Xe tăng hạng nặng Tier 3 theo tranh và khối mẫu của chủ mod. "Garra" là "vuốt" trong tiếng Tây Ban Nha, theo dãy vuốt trước mũi và vết cào trên giáp. Đối chiếu Catastrophe Tank của Mental Omega.

| | Iron Garra | Catastrophe Tank (Mental Omega) | Apocalypse (mod này) |
|---|---|---|---|
| Giá, máu, tốc độ | 1600, 640, 5 | 1600, 620, 4 | 2000, 1000, 4 |
| Pháo | 150 mỗi 80 khung hình, tầm 7,5 | 150 mỗi 80 khung hình, tầm 7,5 | 2 x 110 mỗi 80 khung hình, tầm 7,5 |
| Phòng không | 4 tên lửa x 30 mỗi 70 khung hình, tầm 8 | 55 mỗi 25 khung hình, tầm 8,5 | có |
| Chỗ ngồi | 1, chỉ Firebrand | 1, mọi bộ binh | không |

- **Chỉ Firebrand lên được** (`Passengers.Allowed=SVBRAND` của Ares). Ngồi trong thì phun lửa qua ống cạnh nòng (`AlternateFLH0`), tầm 6 ô thay vì 5, sát thương nhân 1,1 như mọi xe hở nóc.
- `OpenTopped.IgnoreRangefinding=yes` (Phobos): xe giữ tầm bắn của pháo. Thiếu nó thì có Firebrand trong xe là xe chỉ tự bắn trong tầm súng phun lửa.
- Pháo chỉ còn 15 đến 20% sát thương với bộ binh, nên xe không người rất sợ lính đông; lửa của Firebrand bù đúng chỗ đó.
- Xe nổ thì Firebrand có 90% cơ hội thoát ra, cựu binh 95%, tinh nhuệ 100%. Xe lên cấp thì người trong xe cũng lên theo.
- **Thay chỗ Apocalypse:** từ bản 108 Latin Union không đóng được Apocalypse, giống Mental Omega. Hai đội Apocalypse của máy tính Latin đổi thành bốn Iron Garra (khó) và một Iron Garra (vừa).
- Máy tính Latin Union có Latin War Lab còn gọi đội hai Iron Garra và ba Firebrand; Firebrand của máy chạy bộ, không tự lên xe.
- Bản 137 thu còn 90%: 94 x 51 x 52, mốc Catastrophe Tank của Mental Omega 75 x 48 x 22.
- Hình: `tools/make_irongarra.py`, rồi `tools/blender/to_khoi.py` hệ số .95. Cameo: `tools/cameo_src/irongarra.jpg` kèm mặt nạ. Âm thanh `LTGarraAttack`. Giọng nói và tiếng động cơ mượn Apocalypse.
- Kiểm tra: `tests/test_irongarra.py`. Chưa thử trong game.

## Colibri (ID `LTCLB`; chỉ Latin Union)
Trực thăng nhẹ đột kích, đóng ở War Factory khi đã có Radar. "Colibri" là chim ruồi: nhỏ, nhanh, đứng yên được trên không. Ý tưởng của chủ mod: máy bay nhỏ hai cánh quạt, buồng lái hở, có người lái.

**Lai lịch.** Quân Nga từng đặt làm trực thăng trinh sát rồi loại khỏi biên chế: vỏ mỏng, buồng lái hở, không hợp với lối đánh thiết giáp nặng. Latin Union mua lại cả lô, treo thêm hai súng 14,5 mm và ba bình napalm, rồi lấy nó làm nòng cốt đột kích trên không.

| | Colibri | Vulture (Mental Omega) | Apache (mod này) |
|---|---|---|---|
| Giá, máu, tốc độ | 1100, 260, 38 | 1450, 380, 34 | 1350, 310, 34 |
| Súng | 2 x 22 mỗi 16 khung hình, tầm 6,5 | 2 x 20 mỗi 12 khung hình, tầm 7,5 | 4 x 17 mỗi 32 khung hình, tầm 6,5 |
| Bắn máy bay | có, nửa sát thương | có, 30 đến 50% | không |
| Bom | tích 3 quả, mỗi quả 110, nạp 200 khung hình | 1 lượt, 80 trên 3 ô, nạp 195 khung hình | không |
| Cách thả | tự thả khi đánh công trình | người chơi bấm phím triển khai | |

- **Tích bom:** ba vạch dưới thanh máu là ba bình treo dưới bụng. Mỗi 200 khung hình nạp thêm một quả, kể cả khi đang bay hay đang bắn; không cần về sân bay.
- **Đánh công trình:** bay tới đỉnh đầu và thả liên tiếp tới khi hết bom, sau đó bắn súng cho tới lúc nạp xong quả kế. Gặp lính, xe, máy bay thì chỉ dùng súng. Bắn cưỡng bức xuống đất cũng dùng súng.
- **Sát thương ba quả:** khoảng 280 lên nhà gỗ, 250 lên thép, 200 lên bê tông, 265 lên công trình phòng thủ. Một chiếc không sập nổi Power Plant, bốn chiếc thì sập. Vết napalm `SVNapalmRad` đốt lính và thợ sửa đứng cạnh.
- **Khắc chế:** mỏng nhất trong các trực thăng, phải bay thẳng lên đầu mục tiêu mới thả được bom, nên cụm phòng không nào cũng chặn được.
- **Cách làm:** bom ở `Primary` với `CanTarget=building` (Phobos), súng ở `Secondary` với `Ammo=0` (Ares), hết bom thì `NoAmmoWeapon=1` ép dùng súng. Đừng đổi chỗ hai vũ khí: để súng ở `Primary` thì nó bắn luôn cả nhà và bom không bao giờ rơi.
- Máy tính Latin Union có Radar thì gọi hai chiếc (dễ) hoặc bốn chiếc (vừa, khó) đánh War Factory.
- Hình: `tools/make_colibri.py`, rồi `tools/blender/to_khoi.py` hệ số .95. Cameo dựng từ chính khối này (`make_cameos.py`, mục `colibri`). Âm thanh `LTColibriAttack`, `LTColibriMove`. Giọng nói mượn Siege Chopper gốc.
- Kiểm tra: `tests/test_colibri.py`. Chưa thử trong game.

## Vulcan (ID `LTVUL`, chế độ rải rộng `LTVUM`; chỉ Latin Union)
Xe công thành Tier 3: thân xích và hộp phóng bọc giáp như TTS-1 của Rise of the East, vũ khí và hai chế độ bắn như Buratino của Mental Omega.

| | Vulcan | Buratino (Mental Omega) |
|---|---|---|
| Giá, máu, tốc độ | 1350, 360, 5 | 1350, 360, 5 |
| Tầm | 5 đến 14 | 5 đến 15 |
| Bắn chụm, mỗi 150 khung hình | 8 x 40, lệch 0,25 đến 0,5 ô | 8 x 45 |
| Rải rộng | 8 x 50, lệch 1 đến 2 ô | 8 x 60 |
| Số loạt hạ Pillbox / Tesla Coil / Rhino (chụm) | 3 / 4 / 6 | 2 / 4 / 6 |

- Số loạt tính khi cả tám quả đều trúng; trong game đạn tản nên thường cần nhiều hơn.
- **Đổi chế độ bằng phím triển khai** (Ares `Convert.Deploy`). Bắn chụm thì hộp phóng nằm thấp, rải rộng thì dựng cao, nên nhìn xe là biết chế độ, không cần biểu tượng nổi.
- Mỗi quả nhẹ hơn Buratino một chút vì còn để lại vết xăng cháy, dùng chung `SVNapalmRad` và `SVFireSpreadWH` với Blast Runner, Firebrand, Morzh bản Latin.
- **Mạnh:** bộ binh đông, công trình phòng thủ, chặn đường. **Yếu:** xe tăng (15 đến 40%), mục tiêu sát dưới 5 ô, máy bay; giáp nhẹ.
- V3 Launcher vẫn giữ cho Latin Union: mở từ Radar, một tên lửa đơn tầm 18 nhưng bắn rơi được. Vulcan mở ở Latin War Lab, tầm 14, không bắn rơi được.
- Hình: `tools/make_vulcan.py`, rồi `tools/blender/to_khoi.py` hệ số .95; tám ống phóng có điểm bắn riêng (`PrimaryFireFLH.BurstN`). Vụ nổ: `tools/make_vulcan_fx.py`. Âm thanh `LTVulcanAttack`, `LTVulcanImpact`, `LTVulcanMode`. Giọng nói mượn V3 Launcher.
- Máy tính Latin Union có Latin War Lab thì gọi đội một Vulcan và ba Jaguar, luôn ở chế độ bắn chụm.
- Kiểm tra: `tests/test_vulcan.py`. Chưa thử trong game.

## Sentry Gun (ID `NALASR`, hình `NASSNT`, tháp `NASSNL`)
- Lô cốt gạch thép tròn thấp, tháp nhỏ quay 32 hướng với cặp đại liên nằm ngang. Dùng chung vật liệu với Flak Cannon nhưng khác dáng: Flak Cannon bốn chân, nòng chếch lên trời.
- Vũ khí riêng `SVSentryGun`: mỗi loạt 2 viên x 25, nhịp 22 khung hình, tầm 6. Mạnh hơn bản gốc 18%, vẫn yếu trước xe tăng (đầu đạn `SA`).
- Không cần điện: mất điện vẫn bắn, giống Mental Omega và Pillbox. Tháp quay 16 (cũ 10). Giá 500, máu 550 giữ nguyên.
- Dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm> sentry` rồi `vanilla_grade.py --warm`. Âm thanh `SVSentryAttack`. Cameo `svsntic.pcx`.
- Kiểm tra: `tests/test_v3_sentry_tanya.py`. Chưa thử trong game.

## Krechet (ID `SCHP`, trước là Siege Chopper; mọi nước Soviet)
Hai chế độ tách hẳn nhau: đang bay chỉ bắn máy bay, hạ xuống chỉ bắn mặt đất.

| | Siege Chopper gốc | Krechet |
|---|---|---|
| Giá, máu | 1100, 300 | 1300, 340 |
| Khi bay | đại liên 35 sát thương mỗi 40 khung hình, tầm 6, bắn cả trời lẫn đất | 2 tên lửa 60 sát thương mỗi 55 khung hình, tầm 9, chỉ bắn máy bay |
| Khi hạ xuống | pháo 90 mỗi 100 khung hình, tầm 12 | pháo 120 mỗi 90 khung hình, tầm 12, không bắn được mục tiêu sát dưới 2 ô |
| Tinh nhuệ | pháo bắn 2 viên | 4 tên lửa tầm 10, pháo bắn 2 viên |

- Sức pháo so với bản gốc (sát thương theo thời gian): lính +63%, xe nhẹ +85%, xe vừa và xe nặng hơn gấp đôi. Công trình giữ xấp xỉ bản gốc để V3 vẫn là thứ phá nhà.
- Cơ chế: khi đã hạ xuống, `UnitClass::SelectWeapon` luôn trả về `DeployFireWeapon` (mặc định 1, vũ khí phụ). Khi bay, `NoSecondaryWeaponFallback=yes` (Phobos) giữ ở vũ khí chính; tên lửa `SVSeeker` có `AG=no` nên lệnh đánh mặt đất bị từ chối và nó không tự đuổi theo quân đất.
- Hình tự tạc (`tools/make_krechet.py`): giữ thân kiểu Hind, hai cửa hút gió màu phe, ba chân, cánh quạt gập của bản gốc. Khi bay thấy khẩu pháo nằm dọc lưng và hộp tên lửa dưới cánh.
- `SVKRC` là hình khi bay, `SVKRD` là hình khi đã hạ, `SVKRCDEP` là hoạt ảnh mở chân 22 khung dựng từ cùng khối nên nối liền với xe; lúc cất cánh game phát ngược.
- Giọng nói vẫn là của Siege Chopper. Máy tính dùng kịch bản gốc: bay tới gần công trình, hạ xuống rồi bắn. Kịch bản đó chưa thử với Krechet.
- Kiểm tra: `tests/test_krechet.py`. Chưa thử trong game.

## Quân mới bản 144
Mẫu, tranh và ý tưởng của tác giả mod; hình dựng lại bằng `tools/make_commandos.py` (lính), `tools/make_tier4.py` (xe), `tools/make_ban144_fx.py` (nổ, đạn). Luật ở cuối `rulesmod.ini`, kiểm tra bằng `tests/test_ban144.py`.

### Spetsnaz (ID `SVSPZ`; chỉ Russia) và Rad Breacher (ID `EBRSG`; chỉ Eastern Bastion)
| | Spetsnaz | Rad Breacher | Riot Trooper (Mental Omega) |
|---|---|---|---|
| Giá / máu / giáp / tốc độ | 550 / 220 / plate / 5 | 550 / 185 / flak / 5 | 950 / 265 / plate / 6 |
| Súng | súng trường 36, nhịp 14, tầm 6,2 | shotgun 62, nhịp 36, tầm 4,8 | shotgun 60, nhịp 30, tầm 8,5 |
| Vũ khí hai | lựu đạn 95, tầm 6,2, 120 khung hình (8 giây) một quả | mỗi phát để lại phóng xạ mức 30 | lựu đạn 500, nhịp 105, tầm 8,5 |
| Cần | Barracks, Red Star Citadel | Barracks, Nuclear Heart | |

- Spetsnaz đổi vũ khí như Abrams: ném xong thì `FeedbackWeapon` gắn `SVSpetsNadeAE` 120 khung hình lên chính nó, lựu đạn bị khoá và game dùng súng.
- Rad Breacher miễn nhiễm phóng xạ, không vào nhà dân được. Gói gốc để phóng xạ mức 120, mạnh hơn cả Desolator, nên hạ còn 30.

### Atomgrad (ID `EBATG`, chế độ phòng không `EBATGA`; chỉ Eastern Bastion) và Caldera (ID `LTCLD`; chỉ Latin Union)
Hai xe cấp 4, đối trọng của Apocalypse bên Russia. Mental Omega cũng không cho ba phe Xô Viết ba chiếc Apocalypse giống nhau: đối trọng là pháo và tên lửa tầm xa, mỏng hơn.

| | Atomgrad | Caldera | Apocalypse | Scud Launcher / Sentinel / Iron Dragon (MO) |
|---|---|---|---|---|
| Giá / máu / giáp / tốc độ | 2100 / 720 / heavy / 4 (800 máu trước bản 152) | 2000 / 740 / medium / 4 | 2000 / 1000 / heavy / 4 | 1600 / 360 / 4; 1500 / 540 / 5; 2000 / 640 / 4 |
| Đánh đất | 2 x 115, nhịp 125, tầm 3 đến 10, phóng xạ 60 | 180, nhịp 105, tầm 4 đến 13, lửa cháy | 2 x 110, nhịp 80, tầm 7,5 | Scud tầm 7 đến 20; Iron Dragon 80, nhịp 160, tầm 7 đến 14 |
| Đánh trời | phím D: 2 x 70, nhịp 95, tầm 12 | không | có tên lửa | Sentinel 6 x 70, nhịp 121, tầm 10,5 |
| Cần | War Factory, Nuclear Converter | War Factory, Napalm Storage | War Factory, Ural Secret Center | |

- Atomgrad hạ giàn bắn đất, dựng giàn bắn máy bay, đổi bằng `Convert.Deploy` như Vulcan (cách của Colossus trong Mental Omega). Mỗi lúc chỉ làm được một việc. Tên lửa bị vũ khí đánh chặn bắn rơi được.
- Caldera ăn Latin Surge như Vulcan (`Crit.*` trong `LTCalderaWH`).
- Cả hai có tầm tối thiểu: bị áp sát là không bắn được.
- AI: "Russia Spetsnaz Squad", "Eastern Rad Breachers", "Eastern Atomgrad Column" (2 Atomgrad, 3 Bogatyr), "Latin Caldera Column" (2 Caldera, 4 Jaguar).

Đo trong game thật (Wine):

| Trận | Kết quả |
|---|---|
| Atomgrad hoặc Caldera một mình với Apocalypse | thua, ở cả tầm xa lẫn tầm gần |
| một mình với 3 Rhino (2700$) | Atomgrad hạ hai rồi chết; Caldera hạ một rồi chết |
| 2 Apocalypse, 2 Rhino lao vào 2 Apocalypse, 2 Rhino đứng chờ (đối chứng) | bên đứng chờ thua, hạ được 2 Rhino |
| cùng nhóm đó lao vào 2 Atomgrad, 2 Bogatyr | y như đối chứng: thua, hạ 2 Rhino |
| cùng nhóm đó lao vào 2 Caldera, 3 Jaguar | thua, hạ 2 Rhino và 1 Apocalypse |

## Commissar Orlov (ID `EBORL`, bản 161)
Hero của Eastern Bastion, cần Barracks, Nuclear Heart và Nuclear Converter, mỗi lần một người. Hình và cameo tạm `tools/make_orlov.py`, vòng Core Surge `tools/make_heroes_fx.py`, tiếng `tools/make_sounds.py`.

| | Commissar Orlov | Commander Valen | Krukov (Mental Omega) | Volkov (Mental Omega) |
|---|---|---|---|---|
| Giá / máu / tốc độ | 1500 / 480 plate / 5 | 1500 / 430 plate / 5, dịch chuyển | 1500 / 360 / 6 | 1500 / 600 / 6 |
| Vũ khí | tia phóng xạ 80, nhịp 30, tầm 7 | 120, nhịp 40, tầm 7,5 | tia phóng xạ 150, nhịp 30, tầm 7 | 60, nhịp 30, tầm 8 |
| Hiệu ứng | ăn mòn giáp 25% trong 150 khung | làm chậm 50% trong 60 khung | phóng xạ mức 100 | bom 150, nổ 1,5 ô |
| Chiêu | Core Surge: 150 sát thương, 3,5 ô, đất nhiễm xạ | Time Lock: khóa địch 3,5 ô | không | không |

- Ăn mòn giáp dùng chung `EBStrazhAE` với Strazh: một mũi tên xanh cạnh mục tiêu, không cộng dồn, không ăn vào nhà. Kẻ dính chịu thêm 33% sát thương từ mọi đơn vị, nên sát thương gốc của Orlov ngang Valen chứ không hơn.
- **Core Surge (phím D):** giống báng súng xuống đất, sóng phóng xạ chỉ hại địch và ăn mòn giáp cả đám. Đất còn nhiễm xạ một lúc, làm đau cả lính mình; Orlov, Liquidator và Rad Breacher miễn nhiễm. Nạp lại 360 khung (24 giây). Đang bắn thì phải dừng (phím S) rồi mới bấm D, như hai hero kia.
- Miễn nhiễm tâm linh, không bị xe cán, tự hồi máu, phát hiện tàng hình.
- Lên IFV hoặc Halberd: bắn tia phóng xạ (`IFVMode=22`, `Weapon23`), không dùng được chiêu.
- Khác gói gốc: giá 1800 xuống 1500 và súng 78 mỗi 22 khung xuống 80 mỗi 30 khung cho ngang các hero khác; phóng xạ mỗi phát 35 xuống 20; chiêu nạp theo đạn thay vì theo nhịp bắn; tên chiêu "Chernobyl Surge" đổi thành Core Surge để khỏi gọi tên một thảm họa có thật. Mượn giọng Boris.
- AI: đội "Eastern Commissar Orlov" (1 Orlov, 2 Rad Breacher).
- Bản 162: Eastern Bastion không còn Boris (`RequiredHouses=Russians,Confederation`), vì mỗi phe chỉ nên có một hero. Từ bản 163 Latin Union cũng không còn; Boris là hero riêng của Russia, xem mục dưới.
- Thử trong game thật (Wine), không dùng chiêu: gặp 1 Rhino và 9 Conscript thì Orlov hạ 4 lính rồi ngã ở giây 19, Valen hạ 6 lính rồi ngã ở giây 18. Gặp 2 Rhino thì Orlov hạ cả hai (3 trên 3 lượt), Valen hạ một. Vậy Orlov thiên về chống xe, Valen thiên về chống lính. Core Surge, mũi tên ăn mòn và ghế Halberd đều chạy đúng.

## Boris (ID `BORIS`, bản 163)
Hero riêng của Russia, cần Barracks, Red Star Citadel và Ural Secret Center, mỗi lần một người. Giữ ID và giọng của Boris gốc, thay hình, vũ khí và chỉ số. Từ bản 165 hình lính vẽ lại theo mẫu và tranh của tác giả mod (`tools/make_boris.py`), cameo là tranh của tác giả; quả cầu điện `tools/make_tesla_fx.py`, tiếng `tools/make_sounds.py`.

**Cốt truyện:** sau một trận đánh suýt mất mạng, Boris được đưa về Ural Secret Center. Các kỹ sư giữ lại nửa người còn sống và dựng nửa kia bằng thép: chân piston, lồng ngực bọc giáp, nửa mặt trái là thép với một mắt điện xanh, tay phải thép ôm khẩu súng điện Tesla quấn vòng đồng, hai cuộn Tesla nhô sau vai. Bộ râu và cái tính cũ thì vẫn vậy.

| | Boris | Volkov (Mental Omega) | Commissar Orlov | Commander Valen |
|---|---|---|---|---|
| Giá / máu / tốc độ | 1500 / 520 plate / 5 | 1500 / 600 / 6 | 1500 / 480 / 5 | 1500 / 430 / 5, dịch chuyển |
| Vũ khí chính | sét 52, nhịp 30, tầm 7,5 | sét 60, nhịp 30, tầm 8 | tia phóng xạ 80, nhịp 30, tầm 7 | 120, nhịp 40, tầm 7,5 |
| Sét nhảy | 24 rồi 14, trong 3 ô | 35, 25, thêm một lần nữa, trong 4 ô | không | không |
| Hiệu ứng | khựng 15 khung, như đạn Tesla của Rhino | EMP 30 khung | ăn mòn giáp 25% | làm chậm 50% |
| Vũ khí phụ | cầu điện 120, nhịp 50, nổ 1,3 ô, chỉ bắn nhà | bom 150, nhịp 50, nổ 1,5 ô | Core Surge (phím D) | Time Lock (phím D) |

- **Hai vũ khí tự chọn, không có phím D:** sét không ăn vào nhà, nên gặp nhà game tự chuyển sang cầu điện, đúng cách Volkov chuyển từ VolkovBolt sang VolkovBomb.
- **Không dùng EMP**, vì EMP là của Trung Quốc. Chỉ kẻ trúng trực tiếp bị khựng, kẻ dính sét nhảy thì không.
- Không còn gọi MiG và không còn cầm AK, như Volkov.
- Bản 165, khác gói mẫu của tác giả: gói ghi giá 1800, 420 máu, sét 95 nhịp 24, EMP 15 khung và vẫn gọi MiG. Mod giữ số đã cân ở bản 163: 95 mỗi 24 khung là gấp 2,3 lần sát thương hiện tại, đã quá mạnh từ mức 60 mỗi 30 khung; EMP dành cho Trung Quốc; vũ khí phụ là cầu điện phá nhà thay cho MiG.
- Tesla Overload tác dụng lên Boris (+25%), như Overcharge của Mental Omega với Volkov.
- Lên IFV, Humvee, Halberd hoặc Tengu: bắn sét (`IFVMode=23`, `Weapon24`).
- AI: đội "Russia Boris" (1 Boris, 2 Volt Trooper). Đội "Latin Boris" đã bỏ.
- Từ bản 164 Latin Union có hero riêng là Comandante Reyes, xem mục dưới.
- Mỗi hero kia có thêm một chiêu phím D; Boris không có, bù lại sét nhảy sang kẻ bên cạnh.
- Thử trong game thật (Wine), cấp thường, mỗi trận một mình: gặp 1 Rhino và 9 Conscript thì hạ 8 lính rồi ngã ở giây 30 (Valen 6 lính, Orlov 4 lính, đều không dùng chiêu). Gặp 2 Rhino thì hạ cả hai ở giây 22 và 38 rồi còn sống (Orlov 22 và 42). Gặp một Sentry Gun thì phá xong ở giây 18 và còn sống. Bắn từ Halberd, Tengu và Humvee đều chạy đúng.
- Bản nháp đầu mạnh hơn (sét 60, 540 máu, hạ sạch 9 Conscript ở giây 26, 2 Rhino ở giây 17 và 30) nên đã giảm.

## Comandante Reyes (ID `LTREY`, bản 164)
Hero của Latin Union, cần Barracks, Latin War Lab và Napalm Storage, mỗi lần một người. Mẫu, tranh cameo và ý tưởng của tác giả mod; hình dựng lại bằng `tools/make_reyes.py`, vòng lửa `tools/make_heroes_fx.py`, viên đạn `tools/make_ban144_fx.py`, tiếng `tools/make_sounds.py`.

| | Comandante Reyes | Morales (Mental Omega) | Commander Valen | Boris |
|---|---|---|---|---|
| Giá / máu / tốc độ | 1500 / 420 flak / 5 | 1500 / 240 / 7 | 1500 / 430 plate / 5, dịch chuyển | 1500 / 520 plate / 5 |
| Vũ khí chính | súng phóng napalm 88, nhịp 44, tầm 7,5, nổ 1,7 ô, để lại đất cháy | súng bắn tỉa 300, nhịp 180, tầm 15 | 120, nhịp 40, tầm 7,5 | sét 52, nhịp 30, tầm 7,5 |
| Cấp tinh nhuệ | 114, nhịp 42, tầm 8 | | | 68, nhịp 28, tầm 8 |
| Vũ khí phụ | Firestorm Ring (phím D) | gọi máy bay | Time Lock (phím D) | cầu điện |

- **Vì sao không theo Morales:** Morales là lính bắn tỉa, còn Latin Union của mod này xoay quanh napalm (Vulcan, Caldera, Firebrand). Chỉ lấy của Morales khung hero: giá, giới hạn một người, cấp công nghệ 10, miễn nhiễm tâm linh.
- **Súng phóng napalm:** đạn bay vòng qua tường và qua lính đứng trước, không bắn được máy bay. Rất mạnh với lính đứng cụm, khá với nhà, kém với giáp dày.
- **Firestorm Ring (phím D):** vòng lửa bung ra 3,5 ô quanh người, 150 sát thương ở giữa, 70% ở mép, chỉ hại địch. Đất còn cháy một lúc và làm đau cả lính mình. Nạp lại 360 khung (24 giây) như ba hero có chiêu kia; phải bấm S trước nếu Reyes đang bắn.
- Giáp `flame` là giáp flak chịu được lửa, nên Reyes đi qua đất cháy của chính mình. Phóng xạ vẫn làm đau như thường.
- Lên IFV, Humvee, Halberd hoặc Tengu: bắn napalm (`IFVMode=24`, `Weapon25`).
- AI: đội "Latin Comandante Reyes" (1 Reyes, 3 Firebrand).
- Khác gói gốc: giá 1800 xuống 1500 cho bằng các hero khác; súng 85 nhịp 52 thành 88 nhịp 44, đạn bay nhanh hơn để không trượt lính đang chạy; chiêu nạp theo đạn; đạn thường đốt được cả quân mình khi ép bắn, như mọi súng khác; hình vẽ lại 408 khung.
- Thử trong game thật (Wine), cấp thường, một mình, không dùng chiêu: gặp 1 Rhino và 9 Conscript thì 8 lính chết trước khi Reyes ngã ở giây 24, lính thứ chín cháy ở giây 25 (Boris 8, Valen 6, Orlov 4). Gặp 2 Rhino thì đổi mạng với một chiếc ở giây 34 (Boris và Orlov hạ cả hai, Valen một). Vậy Reyes chuyên trị lính đứng cụm. Firestorm Ring, thanh lính của Latin Union và bắn từ Halberd, Tengu, Humvee đều chạy đúng. Mỗi cảnh đo một lượt với số cuối cùng.
- Ba bản nháp trước yếu hơn (đạn bay 45 đến 60, hạ 3 đến 5 lính) vì đạn vòng cung trượt lính đang chạy.

## Red Star Citadel (Soviet Battle Lab, ID `NATECH`, hình `NASLAB`)
- Tên hiển thị trong game là **Red Star Citadel**. Chỉ thay hình, tên và cameo; giá, máu, điện, điều kiện xây giữ nguyên. Từ bản 113 chỉ Russia xây; hai phe kia có nhà nghiên cứu riêng, xem mục dưới.
- Giữ dáng quen thuộc: thân gạch chia tầng, vòm củ hành nan vàng, ngôi sao đỏ trên đỉnh, hai cuộn Tesla ở hai góc.
- Chất quân sự: tường vát có trụ chống, lỗ châu mai bọc thép thay cửa sổ, cổng thép chống nổ có sọc cảnh báo ở góc trước, ụ chắn trên mép tường, rào bê tông, tên lửa trên giá và thùng đạn trong sân.
- Phần chuyển động (`ngslab_a`, 16 khung): lõi plasma trong vòm, tia điện nhảy luân phiên sang hai cuộn dây, đèn báo cổng. Khi hư hại: vòm gãy hai nan, mất ngôi sao, một cánh cổng vỡ, đèn tắt, lõi chỉ còn chớp.
- Bản đầu giống cung điện quá (ý người dùng), bản hai thử bốn càng thép và ống khói thì xa bản gốc quá; bản này là điểm giữa. Khi làm nhà khác: giữ đường nét nhận ra ngay của bản gốc, chỉ đổi vật liệu và chi tiết.
- Học từ Mental Omega: tông gạch nâu hồng, chia tầng, đai màu phe. Hình và bố cục tự dựng, không lấy sprite của Mental Omega hay game gốc.

## Nhà nghiên cứu riêng từng phe (bản 113)
Theo cách của Mental Omega: mỗi phe một nhà nghiên cứu, đồ dùng chung cả khối nhận nhà nào cũng được. Dáng, tên và hình tự làm.

| | Ural Secret Center | Latin War Lab | Napalm Storage | Nuclear Heart | Nuclear Converter |
|---|---|---|---|---|---|
| ID, hình | `SVURAL`, `NAURAL` | `LTWLAB`, `NALWAR` | `LTNAPS`, `NANAPS` | `EBNHRT`, `NANHRT` | `EBNCNV`, `NANCNV` |
| Phe | Russia | Latin Union | Latin Union | Eastern Bastion | Eastern Bastion |
| Cần | Red Star Citadel | War Factory, Radar | Latin War Lab | War Factory, Radar | Nuclear Heart |
| Giá, máu, điện | 1500, 1250, -150 | 2000, 1500, -100 | 1200, 900, -50 | 2000, 1500, -100 | 1500, 1000, -150 |
| Số ô, tối đa | 3x3, 1 | 3x3 | 2x2, 1 | 3x3 | 2x2, 1 |
| Tác dụng | mở Apocalypse Tank | mở tier 3 | nâng cấp Colibri, Firebrand | mở tier 3 | nâng cấp Bombardier, Liquidator |

Mental Omega để tham chiếu: ba nhà nghiên cứu Xô Viết đều 5000$, 1500 máu, -300 điện, 3x3; Nuclear Converter là nâng cấp 800$ gắn vào lò phản ứng. Ở đây giữ giá Citadel để ba phe Xô Viết cân nhau.

- **Điều kiện dùng chung `SVLAB`** (`[GenericPrerequisites]` của Ares) = Citadel, War Lab hoặc Nuclear Heart. Áp dụng cho Desolator, Kirov, Dreadnought, Giant Squid, Industrial Plant, Nuclear Reactor, Iron Curtain, Nuclear Missile Silo.
- **Đồ riêng:** Apocalypse cần Ural Secret Center. Iron Garra, Vulcan cần War Lab. Svarog, Strazh, Liquidator cần Nuclear Heart.
- Phe khác chiếm Construction Yard Soviet vẫn xây được Citadel như bản gốc (`ForbiddenHouses` chỉ chặn Latin Union và Eastern Bastion).
- **Chiêu hỗ trợ**: xem `SUPPORT_POWERS.md`. Nga đã có từ bản 115, Eastern Bastion từ bản 116; Latin Union làm sau, `SuperWeapon` và `SuperWeapon2` của hai nhà Latin vẫn trống.
- Máy tính tự xây cả năm nhà. Các đội Kirov, Dreadnought, Desolator, Svarog, Vulcan, Iron Garra, Strazh đã đổi sang nhìn nhà của đúng phe; đội Apocalypse của Nga nhìn Ural Secret Center.

### Napalm Storage
- Colibri thành `LTCLBN`: 4 bình napalm thay vì 3, hình `ltcln` treo đủ bốn bình. Chiếc đang mang 3 quả thì nạp thêm quả thứ tư.
- Firebrand thành `SVBRANDN`: sát thương 18 → 24, tinh nhuệ 24 → 31 (khoảng +30%), vết cháy mạnh hơn, dễ bén lửa hơn. Vẫn lên được Iron Garra.
- Nâng cấp đổi mọi chiếc đang có và mọi chiếc ra sau, mỗi 45 khung hình (3 giây). Mất kho thì quân đã nâng cấp vẫn giữ, quân ra sau thì không có.
- Bị phá thì kho cháy lan quanh chân (`LTNapsBurst`), nhẹ hơn nhiều so với Nuclear Reactor.

### Nuclear Converter
- Bombardier thành `SVBMBN`: sát thương mỗi phát giữ nguyên, vùng nổ 0,8 → 1,2 ô, để lại một ô nhiễm xạ mức 30 (tinh nhuệ 40), vụ nổ nấm nhỏ `EBNBX` bằng nửa cỡ của Svarog. Miễn nhiễm phóng xạ để không tự hại mình.
- Liquidator thành `SVLIQN`: có vòng phóng xạ quanh người, làm như Eradicator của Mental Omega (từ bản 114).

| Vòng phóng xạ | Liquidator (có Converter) | Eradicator của Mental Omega |
|---|---|---|
| Cách làm | hoạt ảnh `EBLQA` gắn lên người bằng AttachEffect của Phobos, tự gây sát thương | hoạt ảnh gắn lên người bằng AttachEffect của Ares, tự gây sát thương |
| Có từ khi nào | sau Nuclear Converter | có sẵn |
| Nhịp | 10 sát thương mỗi khung hình hoạt ảnh (3 khung hình game) | như trái |
| Bán kính, ở rìa | 2,7 ô, còn 75% | như trái |
| Mỗi giây ở tâm: lính không giáp, xe giáp nặng | 25, 10 | 25, 10 |
| Công trình, máy bay | không ảnh hưởng | không ảnh hưởng |
| Ai bị | chỉ địch | chỉ địch |

- Bản 113 dùng nhịp 3 giây một lần, yếu hơn khoảng bốn lần và không bám theo người; đã bỏ.
- Hình: vòng tia ngắn bắn tỏa ra, giữa rỗng, theo dáng chuyển động của MO; nét vẽ riêng, dẹt theo mặt đất, màu xanh phóng xạ của mod. Chỗ người lính đứng để trống nên không bị che.
- Mất Converter thì Liquidator đã nâng cấp vẫn giữ vòng, giống các nâng cấp khác.

### Hình
| | Kích thước (px) | Màu phe | Tham chiếu Mental Omega |
|---|---|---|---|
| Ural Secret Center | 160 x 166 | 4,3% | |
| Latin War Lab | 163 x 172 | 5,5% | nhà nghiên cứu Latin 174 x 164, 8,4% |
| Nuclear Heart | 158 x 136 | 8,1% | Atomheart 156 x 141, 6,8% |
| Napalm Storage (2x2) | 108 x 106 | 5,8% | |
| Nuclear Converter (2x2) | 105 x 123 | 6,7% | |

- Độ sáng trung bình 94 đến 99, nằm trong khoảng của Mental Omega (83 đến 103) và gần Citadel (101); chỉnh bằng `dich` trong `build.js`.
- Ánh xanh hạt nhân: bảng màu game chỉ có vài màu xanh lá, nên `ghep.py` trộn hạt theo lưới cố định để lõi có khối.
- Mẫu: `tools/orbital_uplink/{ural,warlab,napalm,heart,converter}.js`, vật liệu chung `sovkit.js`. Dựng như mọi nhà khác: `build.js`, `dump.js`, `tools/blender/nha.py`, `tools/blender/ghep.py`. Nhà hạt nhân đặt `green:true` để ánh xanh lá không bị ép về gạch.
- Hiệu ứng: `python3 tools/make_nuclear_fx.py assets/ebloc`. Cameo: `python3 tools/make_cameos.py <data.json> - ural,warlab,napalm,heart,converter`.
- Kiểm tra: `tests/test_faction_labs.py`. Chưa thử trong game.

## Tesla Cannon (ID `NATCAN`, hình `NASTCN`, tháp `NASTCT`, bản 148)
Pháo phòng thủ cấp 3, dùng chung cho cả ba phe Xô Viết. Ý tưởng, tên và tranh của tác giả mod; hình dựng lại theo tranh.

| | Tesla Cannon (bản 151) | Grand Cannon (bản 150) | Hammer Defense (Mental Omega) |
|---|---|---|---|
| Giá, máu, điện | 1800 / 1650 / -150 | 1800 / 1650 / -150 | 1800 / 1650 / -150 |
| Sát thương, nhịp | 140 / 140 | 145 / 140 | 140 / 140 |
| Tầm | 4 đến 14 | 4 đến 14 | 4 đến 14 |
| Lính / xe / công trình | 50, 50, 45 / 95, 90, 60 / 15% | 35, 35, 30 / 110, 105, 60 / 15% | 35, 35, 30 / 110, 105, 60 / 15% |
| Cần | một trong ba nhà nghiên cứu | Battle Lab | nhà nghiên cứu |

- Không giới hạn số khẩu (bản 148 đến 150: tối đa 3 khẩu, 2200$, 1700 máu, 150 / 125, lính 75, 70, 65%). Không bắn máy bay.
- Khác Hammer Defense có chủ ý: có choáng và đau hơn với lính, bù lại yếu hơn với xe nhẹ và xe vừa.
- Trúng đạn thì lính và xe địch trong 1,5 ô choáng nửa giây, cùng hiệu ứng với Rhino (`SVRhinoStunAE`). Gói gốc dùng EMP; bỏ vì EMP chỉ dành cho Trung Quốc.
- Đo trong game trên cùng bia (bản 151): hạ lính 13 giây (Grand Cannon 24), hạ xe 32 (23), phá công trình 260 (251).
- Hình: 110 x 120 px (Hammer Defense 126 x 111), nền 2x2. Dựng: `node tools/orbital_uplink/build.js <tạm> teslacannon`, `dump.js`, `tools/blender/nha.py`, `tools/blender/ghep.py`. `SC.scale` phóng cả cảnh.
- Hiệu ứng `tools/make_tesla_fx.py` (`svtco` quả cầu, `svtcm` đầu nòng, `svtch` chỗ trúng); tiếng `SVTeslaCannonAttack`, `SVTeslaCannonImpact`. Cameo: tranh gốc, `tools/make_infantry_cameo.py teslacannon`.
- `PrimaryFireFLH=408,0,160` chỉnh theo ảnh chụp trong game: độ cao tính từ hình học (379) làm chớp lửa nằm trên đầu nòng 34 px.
- Máy tự xây (`[AI] SovietBaseDefenses`). Kiểm tra: `tests/test_ban148.py`.

## Flak Cannon (ID `NAFLAK`, hình `NASFLK`, tháp `NASFLT`)
- Bệ gạch thép bốn chân hình chữ thập trong 1 ô, tháp pháo hai khẩu nòng kép và kính ngắm tròn.
- Tháp pháo là ảnh vẽ sẵn 32 hướng (`TurretAnimIsVoxel=no`), không còn là voxel, nên nét và sáng đồng bộ với bệ. Khung 0 nòng chỉ lên trên màn hình, quay ngược chiều kim; bệ và tháp vẽ chung khung nên `TurretAnimX/Y=0`.
- Cảnh xây: bệ mọc trước, tháp pháo trồi lên sau và dừng ở hướng bắc, đúng hướng game đặt khi xây xong.
- Vũ khí `SVFlakTwin`: bắn lần lượt hai nòng, `Burst=2`, mỗi viên 20 sát thương. Tổng 40 mỗi loạt, bằng bản gốc; tầm và nhịp bắn giữ nguyên. Tách khỏi `FlakWeapon` vì Sea Scorpion vẫn dùng vũ khí đó.
- `PrimaryFireFLH=140,55,220`: 140 và 55 đo từ hình, 220 giữ theo bản gốc. Cần xem trong game chớp lửa có đúng đầu nòng không.

### Dựng lại hai công trình
Dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm> sovlab` (hoặc `flak`), rồi lọc từng file trừ `ngslab_a` bằng `python3 tools/vanilla_grade.py <palette.json> <vào.shp> <ra.shp> --warm`. `soviet.js` là bộ vật liệu chung cho nhà Soviet; `--warm` giữ tông gạch và đồng, nhà Đồng Minh không dùng. Chưa thử trong game.

## Bản 176: Krechet chỉ của Nga

`SCHP` có `RequiredHouses=Russians`. Máy Nga vẫn gọi đội "Soviet SChop"; đội tương ứng của Latin Union đổi sang Colibri, của Eastern Bastion sang Kirov (`THAY` trong `tools/make_ai_teams.py`).
