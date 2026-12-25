# America: Tier 3

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

## M1 Abrams V2 (ID `USM1`)
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Allied Battle Lab + Orbital Uplink |
| Giá / máu / giáp / tốc độ | 1.600 / 650 / heavy / 6 |
| Vũ khí 1 | Pháo 120 mm: 120 sát thương, ROF 60, tầm 7, bắn xe và công trình |
| Vũ khí 2 | Hai súng máy trên nóc: 4 viên x 15, tầm 6, chỉ bắn bộ binh |
| Phòng không | Không có |

- Nguồn: gói `USA_M1_Abrams_V2`, giữ nguyên thông số. Không dùng `USA_Full` của gói vì trong đó còn sprite bộ binh cũ.
- **Bản laser (ID `USM1L`):** thay súng máy bằng hai tia đỏ, 2 x 32 sát thương, tầm 7,5; bắn cả xe và công trình trong lúc pháo nạp (`LASER.md`). Không mua được trực tiếp; mở khi có Laser Tech Center; trước đây chờ trạm nghiên cứu.
- Cần Ares và Phobos (`CanTarget`, `Convert.From/To` trên superweapon).
- Cân bằng cần để ý: tầm 7 và tốc độ 6 hơn Apocalypse (5,75 và 4), nên Abrams có thể vừa lùi vừa bắn.
- Chưa thử trong game. AI chưa biết sản xuất (`aimd.ini` chưa sửa).

### Hình bản 3, dựng lại từ đầu (`tools/make_abrams.py`, bản 96)
- Mẫu cũ chỉ có 16.800 voxel, mỗi voxel rộng hơn một đơn vị, nên tô lại kiểu gì cũng loang. Bản mới nét gấp đôi (mỗi voxel nửa đơn vị) và là hình tạc riêng.
- Đối chiếu với chiếc Abrams của Mental Omega (chỉ đo số, không dùng hình): cả xe 89 so với 86, mặt trên 61 so với 63, hông 116 so với 124, hướng chói nhất 100 so với 98.
- **Giữ của mẫu gốc:** đại bàng trên mũi và hai sườn, hai trạm súng trên nóc, cuộn bạt cát sau tháp, bảy bánh tì, sọc xéo màu phe, đầu nòng màu phe, cờ trên ăng-ten. Kích cỡ và mọi điểm bắn không đổi.
- **Mới:** tháp dẹt mặt vát hai má, ba tấm thoát nổ trên nóc, kính ngắm pháo thủ và kính toàn cảnh, cụm ống khói, lưới xả rộng ở đuôi, hai quạt tản nhiệt, bánh sao sau để hở, sao trắng hai bên tháp.
- **Bản laser:** hai trạm súng đổi thành đầu phát đỏ có vòng tản nhiệt.
- Dựng: `python3 tools/make_abrams.py <normals.json> <tạm>`, rồi `tools/blender/to_khoi.py` hệ số .9, hai lần (bản thường và bản laser), chép vào `assets/usa_t3/`, làm lại xác xe `usm1`.
- `tools/polish_abrams.py` là bước tô của bản cũ, giữ lại vì các công cụ khác dùng hàm đọc ghi VXL trong đó.

## Laser Tech Center (ID `USLRLAB`)
- Cần Allied Construction Yard, Allied Battle Lab và Orbital Uplink. Giá 2.000, tốn 150 điện, 850 máu, 3 x 3 ô, mỗi người chơi một trạm.
- Cấp `M1LaserUpgrade`, tự chạy theo chu kỳ (xe của máy chỉ đổi khi vào trận, xem `AUTO_TEST.md`), đổi xe của chủ trạm (đang có và mới sản xuất):
  - M1 Abrams thành `USM1L`: súng máy thành hai tia đỏ.
  - Apache thành `USAPCHL`: súng máy mũi thành laser 2 x 33 (Elite 2 x 34, bản 143), bắn mọi mục tiêu mặt đất, xen giữa hai loạt tên lửa. Tên lửa giữ nguyên.
  - Robot Tank thành `USROBOL`: pháo chính thành laser 72 sát thương (bản 99, cũ 80).
  - Linebacker thành `USLBKL`: bốn nòng súng thành bốn tia laser phòng không.
- Mất trạm: xe đã nâng cấp giữ laser, xe mới chờ xây lại. Thiếu điện không ảnh hưởng.
- `AIBuildThis=yes` từ bản 131: AI cần nhà này để có Aegis AI Tank.
- **Hình bản 2 (chuẩn chung):** dựng lại từ mã nguồn của gói gốc. Giữ dấu nhận diện: tinh thể đỏ giữa hai vòng từ, vòm kính, phù hiệu đại bàng. Thân là pháo đài hai tầng, ba càng thép ôm vòng từ; giàn tản nhiệt và rãnh năng lượng đỏ. Cameo giữ nguyên. Dựng: `node tools/orbital_uplink/build.js <thư mục tạm> laser`, rồi `tools/vanilla_grade.py` (không dùng `--pad`).
- Nòng laser Apache dựng bằng `tools/make_apache_laser.py`.
- Chưa thử trong game.

## Aegis AI Tank (ID `USAIT`, bản 131)
Xe tăng không người lái cấp 4 của riêng America, cần War Factory, Battle Lab và Laser Tech Center. Ý tưởng, tên, tranh và chỉ số ban đầu từ gói của tác giả mod; voxel tạc lại theo tranh (`tools/make_aegis.py`). Tên trùng một phần với Aegis Cruiser nên cameo ghi "AEGIS AI".

| | Gói gốc | Aegis AI Tank | Apocalypse (MO) | Aeroblaze (MO) |
|---|---|---|---|---|
| Giá / máu / giáp / tốc độ | 2200 / 880 / nặng / 5 | 2200 / 900 / nặng / 5 | 2000 / 1050 / nặng / 4 | 1450 / 355 / vừa / 6 |
| Laser mặt đất | 95 x2, nhịp 45, tầm 7,5 | 74 x2, nhịp 60, tầm 7 (tinh nhuệ 90 x2, nhịp 56, tầm 7,5) | pháo 130 x2, nhịp 80, tầm 8 | 60 x2, nhịp 35, tầm 9 |
| Phòng không | tên lửa 45 x3, nhịp 55, tầm 9,5 | 28 x3, nhịp 70, tầm 8 | tên lửa 75 x2 | không |

- Laser của gói mạnh gấp 1,7 lần bản này: một xe thắng ba, bốn xe tăng thường. Sát thương mỗi giây trên mỗi đồng giờ ngang Abrams.
- Laser đỏ như mọi laser của America (tranh và gói để xanh, dễ lẫn với Cryo của Pacific và prism của châu Âu).
- Tên lửa chỉ để tự vệ trước máy bay; Linebacker vẫn mạnh hơn hẳn và bắn xa hơn.
- Miễn nhiễm điều khiển tâm trí và phóng xạ, tự hồi máu.
- Thử trong game thật (Wine): một Aegis thắng 2 Rhino sau 29 giây, thua 3 Rhino (hạ được một) và thua một Apocalypse; 5 Conscript hết 34 giây không mất xe; tên lửa bắn Kirov; laser đỏ, xác xe và cameo hiện đúng.
- AI: đội "America Aegis Column" (1 Aegis, 3 Bulldog, 1 Linebacker).

## PeaceTrooper (ID `USPTRO`)
Bộ binh Tier 3 đầu tiên: giáp nặng, shotgun chống bộ binh. Cần Allied Barracks, Allied Battle Lab và Orbital Uplink.

| | Gói gốc (Tier 2) | Đang dùng (Tier 3) |
|---|---|---|
| Giá | 400 | 600 |
| Máu | 190 | 240 (giáp `plate`) |
| Sát thương / Elite | 90 / 110 | 100 / 125 |
| Tầm / Elite | 3,75 / 4 | 4,5 / 5 |
| Trong Bradley | súng máy G.I. | súng của SEAL (`IFVMode=4`) |

- Đạn ghém lan 0,65 ô. Mạnh với bộ binh (110 / 100 / 85%), yếu với xe (25 / 20 / 15%) và công trình (25 / 20 / 15%). Đạn lạc vẫn trúng quân mình.
- Hình: mũ hạ từ trắng xuống xám sáng; giáp chia mảng rõ (yếm ngực hai mảnh, bụng khớp tối, tấm lưng có vạch màu phe, tấm che hông, bọc gối, ống chân); thêm kiểu chết bị nổ hất văng; xác tan dần. Dáng đứng, đi, bắn giữ như gốc, súng hạ thấp 0,7 đơn vị.
- Giáp trắng đã hạ xuống xám sáng cho đỡ chói so với lính gốc; dáng giữ nguyên.
- Mã dựng: `node tools/peacetrooper/build.js assets/usa_t3`.
- Chưa thử trong game.

## Thunderbird (ID `USTHBD`)
Oanh tạc cơ cánh bay, chỉ chuyên phá công trình. Dáng theo B-2 thật; tên lấy từ chim sấm trong truyền thuyết của người bản địa Bắc Mỹ, đặt theo lối của Mental Omega (Barracuda, Black Eagle, Stormchild). Model, cameo, tiếng tự làm.

| Mục | Giá trị |
|---|---|
| Mở khóa | Air Force Command + Allied Battle Lab, chỉ America |
| Giá / máu / giáp / tốc độ | 2.000 / 260 / light / 12 (F-22: 1.400 / 170 / light / 14) |
| Một lượt bay | 5 bom x 170, tinh nhuệ 6 bom, tốn 1 đạn; nạp lại lâu hơn F-22 khoảng 1,7 lần |
| Công trình gỗ / thép / bê tông | 100 / 110 / 45% |
| Bộ binh / xe nhẹ / xe vừa và nặng | 30 / 25 / 20% |
| Tàng hình | Không hiện trên radar địch (`RadarInvisible`); vẫn nhìn thấy và bắn được |

Số máy bay cần cho một lượt, khi mọi bom đều trúng: nhà máy điện, Battle Lab, Barracks, Tesla Coil 1; War Factory, lò quặng, Iron Curtain, Chronosphere 2; Construction Yard, Nuclear Silo, Weather Controller 3.

- So với Barracuda của MO: cùng điều kiện, cùng giá. MO bắn tên lửa; Thunderbird thả bom rơi tự do như Stratofortress và Lionheart, phải bay qua đầu mục tiêu nên dễ ăn đạn phòng không hơn.
- **Vết bom:** bom giữ đà bay của máy bay. Độ cao 1500, trọng lực 6: rơi khoảng 22 khung hình, trôi khoảng 2,7 ô. `Range=4` đặt để giữa vết bom rơi đúng giữa mục tiêu. Nếu trong game bom rơi trước mục tiêu thì giảm `Range`, rơi quá thì tăng, mỗi lần 0.5. `tests/test_thunderbird.py` tính lại điều này.
- Lên cấp không có `FASTER`, vì bay nhanh hơn thì vết bom lệch.
- Phải có tên trong `PadAircraft`, nếu không máy bay không đậu sân.
- Sải cánh 105 đơn vị (F-22 dài 70). Đậu đủ 4 chiếc trên một sân vẫn vừa.
- Dựng lại: `python3 tools/make_thunderbird.py <normals.json> assets/usa_t3`; cameo `make_cameos.py ... - thunderbird`; tiếng `USBombDrop`.
- Giọng nói mượn của F-22. AI chưa biết sản xuất. Chưa thử trong game.

## Skyhammer (ID `USSKYH`)
Xe công thành phóng drone, dựng theo ý tưởng gói `Athena Drone Cannon V2`. Đổi tên vì Mental Omega đã có Athena Cannon.

| Mục | Giá trị |
|---|---|
| Mở khóa | War Factory + Allied Battle Lab + Orbital Uplink |
| Giá / máu / giáp / tốc độ | 1.600 / 340 / light / 5 |
| Tầm phóng / Elite | 3 đến 13,5 / 14,5 |
| Drone | 1 chiếc, 140 máu, mất thì 400 khung hình sau có chiếc mới |
| Bom / Elite | 220 / 280, lan 1,6 ô; công trình 185 đến 200%, xe 55 đến 65%, bộ binh 25% |

- Khác gói gốc: bỏ tháp xoay (cả thân xe quay như V3) để đổi hình được khi drone rời bệ, thêm `usskyhwo.vxl`; bỏ `Selectable=no` trên drone; đưa `LaserTrailTypes` sang art; dùng bảng màu chung của game thay cho bảng màu riêng.
- Cân bằng: sát thương 260 xuống 220, nạp lại 60 lên 150 khung hình, bỏ EMP.
- **Bản 85, sửa drone đánh nhầm nhà ở xa** (thấy trên bản chạy thật): bỏ `Spawner.LimitRange` vì Phobos xóa mục tiêu của drone khi vượt tầm, drone mất mục tiêu rồi tự tìm nhà khác trong `GuardRange` 30 ô. Drone nay không tự tìm mục tiêu, không đánh trả, `GuardRange` 2, bay thấp 600 (trước là mặc định 1.500), nhanh hơn (18) và ngoặt gọn hơn (7). Bom có dẫn hướng (`ROT` 14) nên rơi đúng công trình được chỉ. Cách bay tham khảo xe phóng drone của Mental Omega, thông số là của mình. Nguyên nhân suy từ mã nguồn, chưa thử lại trong game.
- Xe to hơn 45%, drone to hơn 50% (`tools/fit_units.py`).
- Số lần đánh trúng để phá: Battle Lab, Tesla Coil và nhà máy điện 2; War Factory, Construction Yard 3.
- Cameo đang dùng: `usskyic.pcx`, `usskyel.pcx` (`tools/make_cameos.py`); bản SHP cũ giữ làm dự phòng.
- Mã dựng: `tools/make_skyhammer.py`, cameo `tools/make_skyhammer_cameo.py`, âm thanh `USSkyLaunch`, `USSkyBombAttack`.
- AI chưa biết sản xuất. Chưa thử trong game.

## Linebacker (ID `USLBK`, bản laser `USLBKL`)
Xe phòng không chuyên biệt. Tên lấy từ M6 Linebacker có thật của Mỹ; thân kiểu xe xích bộ binh Mỹ, tháp kiểu Shilka và Tunguska, laser lấy cảm hứng từ Aeroblaze của Mental Omega. Model tự dựng.

| Mục | Giá trị |
|---|---|
| Mở khóa | War Factory + Allied Battle Lab + Orbital Uplink |
| Giá / máu / giáp / tốc độ | 1.200 / 380 / medium / 6 |
| Mục tiêu | Chỉ máy bay và đơn vị bay, tầm 10; không bắn được mặt đất |
| Súng | 4 nòng x 16 (Elite 20), nổ mảnh lan 0,5 ô |
| Laser | 4 tia x 21 (Elite 26), không lan, xuyên giáp tốt hơn |
| Tên lửa | loạt 4 quả x 50 (Elite 62), cả hai bản |

- Cách bắn: súng (hoặc laser) khoảng 85 khung hình, rồi một loạt 4 tên lửa, rồi lặp lại. Dùng `Gattling.Cycle` của Ares.
- Sát thương trung bình tính trên giấy vào máy bay giáp nhẹ: khoảng 63 mỗi 15 khung hình; bản laser khoảng 80. Flak Track là 21, Aegis Cruiser là 100.
- Mỗi nòng và mỗi ống phóng có điểm bắn riêng (`WeaponNFLH.BurstM` của Phobos), in ra từ `tools/make_linebacker.py`.
- Có xác nổ hai kiểu, âm thanh riêng cho súng, tên lửa và laser.
- Chưa thử trong game. AI chưa biết sản xuất.

## Tanya (ID `TANY`, hình `USTANY`, chỉ Mỹ)
Nữ biệt kích mang **Helion Rifle**, súng laser năng lượng lai công nghệ lạ. Hình, tên và âm thanh đều tự làm.

| Mục | Giá trị |
|---|---|
| Phe | Chỉ America (`RequiredHouses=Americans`) |
| Súng | 125 (Elite 170) mỗi 7 khung hình, tầm 8 (bản gốc 125 mỗi 5, tầm 6), trúng ngay |
| Sức với mục tiêu | lính 130 đến 150%, xe nhẹ 45%, xe vừa 36%, xe nặng 24%, công trình 10 đến 15% |
| Công trình, tàu | gài thuốc nổ C4 như bản gốc |
| Tốc độ, tầm nhìn | 7, 9 (cũ 6, 8) |

- Bắn được mọi mục tiêu mặt đất, kể cả xe tăng; không bắn máy bay. Với công trình, thuốc nổ nhanh hơn súng nhiều.
- Tia màu xanh ngọc để phân biệt với laser đỏ của xe Mỹ và tia Prism xanh băng của châu Âu.  Quy tắc chung cho vũ khí tia: `LASER.md`.
- Lên xe: Bradley và IFV có vũ khí thứ 19 (`USHelionCar`, tầm 7,5).
- Hình 395 khung tự vẽ (`tools/make_tanya.py`): đi, bắn, hai kiểu nghỉ (một kiểu quỳ kiểm tra khối C4), bơi, bắn dưới nước, chết trên cạn và dưới nước. Không bò, theo quy ước của mod.
- Máy tính: năm kịch bản có Tanya trong `aimod.ini` chỉ còn dành cho máy chơi Mỹ, để máy phe khác không chờ một đơn vị không xây được.
- Cameo từ tranh của tác giả mod (`tools/cameo_src/tanya.jpg`, `python3 tools/make_infantry_cameo.py assets/usa_t3 tanya`). Kiểm tra: `tests/test_v3_sentry_tanya.py`. Chưa thử trong game.
