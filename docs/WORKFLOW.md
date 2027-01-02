# Quy trình làm việc

1. **Sửa nhỏ**: mỗi lần chỉ thêm 1–2 thứ để biết cái nào gây lỗi.
2. **Kiểm tra tĩnh**: `python3 tools/ra2lint.py ...` (xem README). Script bắt: section thiếu hoặc trùng, ID trùng, `Primary`/`Weapon` trỏ vào vũ khí không có, `Warhead`/`Projectile` thiếu, `Prerequisite` sai, `Owner` sai, giá trị số không hợp lệ, `include` hỏng.
3. **Thử trong game** (cửa sổ, map test). INI thường được đọc lại mỗi ván; `.mix` và DLL cần khởi động lại game.
4. **Báo lỗi**: dán nội dung log (`debug.txt`/log của Ares), ảnh chụp, và mô tả "mong đợi gì, thấy gì".
5. Mỗi lỗi lặp lại được thì thêm một luật vào `ra2lint` + một test.

## Lưu ý bản quyền
- Không commit file game gốc, `.mix`, model/âm thanh của người khác.
- Dùng Mental Omega và các mod khác để học, không sao chép nguyên nội dung khi chưa được phép.

## Ghi chú về ra2lint
- Vũ khí/đạn/đầu đạn chỉ cần có section, không bắt buộc nằm trong danh sách tương ứng (game chấp nhận).
- Bản YR gốc có vài mục "ma" (vd `CATIME`, `CALA02`); script sẽ báo, đó là đặc điểm của bản gốc, không phải lỗi của bạn.

## Tiêu chuẩn chung: bám theo Mental Omega
Áp dụng cho mọi thứ làm mới hoặc nâng cấp: công trình, đơn vị, cameo, hiệu ứng, cân bằng.

1. **Bắt buộc, trước khi sửa bất cứ thứ gì:** mở món tương đương của Mental Omega, đo, rồi ghi bảng "MO / hiện tại / sẽ làm". Không có món tương đương thì nói rõ và chọn món gần nhất.
   - *Hình:* cỡ thật (voxel hoặc điểm ảnh, dài x rộng x cao), độ sáng trung bình và vùng sáng nhất, tỉ lệ màu phe, tỉ lệ nòng.
   - *Cách hiển thị:* ánh sáng cộng thêm, bảng màu, cách gắn hoạt cảnh, sàn và thứ tự che của nhà.
   - *Logic:* tầm, tốc độ, cách bay và ngắm, cách mở khóa, giá, máu, giáp, các khóa Ares và Phobos đi kèm.
   - *Hiệu ứng và âm thanh:* cỡ, thời lượng, độ to.
2. Làm xong: đặt cạnh món đó ở cùng tỉ lệ để so, còn thua thì sửa tiếp rồi mới giao. Khi giao, nói ngắn gọn đã so với món nào và khác ở đâu.
3. Chỉ học cách làm. Hình, tên, chữ, âm thanh đều tự làm; không đưa file của Mental Omega vào repo.

Mốc cho công trình, đo trên `GADEPO` (Arsenal Depot), `GAPOWR`, `NAPRIS`, `YAVULT`:

| Tiêu chí | Mental Omega | Của mình |
|---|---|---|
| Dáng | Một khối chính, nhìn xa là nhận ra | Như vậy, không xếp nhiều món rời |
| Cỡ công trình hỗ trợ | 2x2 đến 2x3 ô | 2x2 đến 3x2 ô |
| Màu phe | 5–12% diện tích | 3–10%, chỉ ở điểm nhấn |
| Độ sáng trung bình / độ lệch | 77–96 / 50–62 | 75–100 / khoảng 50 |
| Tông nền phe Mỹ | Xám trung tính | Xám trung tính, không ngả tím |
| Chi tiết | Tường vát, đinh tán, dốc cửa, góc khuất tối | Như vậy, thêm một chi tiết chuyển động |

Hiệu ứng: xem mục "Hiệu ứng support power phải nhẹ". Cân bằng: so giá, điều kiện và cách mở khóa với món tương đương, rồi chỉnh theo bản sắc của mod.

## Chuẩn chất lượng hình: 9/10 trở lên
Áp dụng ngay từ lần giao đầu cho mọi đơn vị và công trình mới, không đợi nhắc.

1. Dáng nhận ra được ở cỡ thật trong game; đặt cạnh đơn vị cùng phe để so.
2. Mặt phẳng sạch, không vạch vụn hay chấm lạc màu; màu phe nằm ở chỗ dễ thấy.
3. Có một điểm nhấn nói lên chức năng (ví dụ cửa nhà chứa sáng đèn).
4. Đủ mọi trạng thái. Công trình: xây, hoạt động, hư hại. Xe: xác xe. Lính: di chuyển, bắn, chết.
5. Chi tiết nào làm rối thì bỏ, dù đã làm xong.
6. Giữ dáng, chỉ số và cameo gốc; muốn đổi thì hỏi trước.
7. Tự chấm điểm và nói rõ điểm yếu còn lại. Chỉ chấm 10/10 sau khi đã xem trong game.

## Hợp với hình gốc của game
Đo trên sprite gốc (GGI, Robot Control Center) sau khi thử trong game thấy đồ tự dựng bị lạc quẻ.

| | Lính | Công trình |
|---|---|---|
| Màu phe | 15–30% diện tích: vai, tay, gối | 5–8%, từng mảng nhỏ |
| Độ sáng trung bình (0–255) | 30–65 | 70–105 |
| Bóng | đen đặc (màu 12), ngắn, vẽ liền trong khung thân | khung bóng riêng |
| Nền | | bê tông ô-liu khoảng (112,110,82), viền lởm chởm, có vết nứt; không viền sáng, không viền màu phe |
| Bề mặt | mảng tối rõ | vệt bẩn, mép tối, ít trắng ánh tím |

- **Dáng chạy của lính** (đo từ GGI, Boris, Virus): `Walk=8,6,6`, tức 6 khung mỗi hướng. Khung 0 và 3 chân sải rộng nhất (15–19 px), người cao nhất; khung 1 và 4 chân sau hất gót lên; khung 2 và 5 hai chân chụm, người thấp nhất. Người chúi về trước, đầu thấp hơn lúc đứng 2–4 px. Chân trụ lùi đều 4,5 px mỗi khung. Dùng 8 khung hoặc sải ngắn thì chân bị trượt trên đất ("moonwalk").
- Chân đế không được thấp hơn góc dưới của nền móng, nếu không game cắt mất. Tính từ tâm ảnh: 2x2 là +60 px, 3x2 là +75 px, 3x3 là +90 px, 4x4 là +120 px.
- Công trình dựng xong phải qua `tools/vanilla_grade.py` (chỉ chạy một lần trên bản chưa lọc). Thêm `--pad` cho hình có sẵn nền vuông sạch.
- Trước khi giao: ghép sprite vào ảnh chụp trong game, đặt cạnh nhà và lính gốc.

## Cameo
Cả bộ (xe, máy bay, công trình, bộ binh, support power) do một script dựng, chung khung, chung kiểu chữ. PCX 256 màu, 60x48.

    python3 tools/make_cameos.py <data.json có nn và pal> - [tên,tên,...] [thư_mục_ảnh_lớn]

- Dấu `-` là ghi thẳng vào `assets`; thay bằng một thư mục để xem thử. Bỏ trống tên là làm cả bộ (khoảng một phút).
- **Xe:** nặn lại từ chính script của xe ở độ nét gấp ba, nên sửa model xong chỉ cần chạy lại là cameo khớp. Abrams, Apache, F-22, Stingray lấy từ VXL và bo tròn bớt voxel.
- **Cameo xe không quay cùng một hướng** (người dùng dặn, bản 98): khoảng nửa quay trái, nửa quay phải, xen kẽ theo từng phe như Mental Omega. Danh sách quay trái là `TRAI` trong `tools/restamp_cameos.py` (lật ảnh trước khi in chữ, vạch tinh nhuệ vẫn ở góc trái). Đơn vị mới: chọn hướng ngược với xe đứng cạnh nó trên thanh bên.
- **BỘ CAMEO CHUẨN TỪ BẢN 89 là ảnh của tác giả mod** (62 đơn vị, 101 file), chữ và dải tên là của mod. `make_cameos.py` không ghi đè vào `assets/` nữa, trừ đơn vị mới ghi tên trong `MOI`. Nhận bộ ảnh mới có chữ in sẵn thì chạy `python3 tools/restamp_cameos.py <thư mục PCX> -`: công cụ gỡ dải tên cũ và in lại đúng font 5 điểm ảnh, dải xám. Người dùng chọn font cũ; ở font của bộ gốc chữ N trông như M.
- **Nền theo phe** cho cameo mới: `nen('america_desert' | 'europe_alpine' | 'soviet_tundra' | 'yuri_volcanic')`, ảnh trong `tools/cameo_bg/`. Nhà và xe dùng chung của Đồng Minh lấy nền Châu Âu hoặc sa mạc đều được. Đầu xe hướng ra trước, sang phải.
- **KHÔNG vẽ hiệu ứng bắn trong cameo** (người dùng dặn, bản 88): không lửa đầu nòng, tia, đạn, tên lửa bay, vệt khói. Chỉ có đơn vị trên nền.
- (Bản 88, nay chỉ dùng khi dựng thử) **Đồng Minh chung một nền ban ngày** (đối chiếu 47 cameo Đồng Minh và 69 cameo nhà của MO): `allied(seed, chân trời, 'dong'|'co'|'cat'|'duong'|None)`, trời nhạt nhiều mây, đất trầm; `None` là chỉ có trời, cho máy bay. Không tím, cam hoàng hôn hay xanh đêm. Thân xe thép sẫm (`tram`), vùng tối không đen đặc (`nang`), xe nằm giữa khung và rộng 50 đến 58 trên 60 điểm ảnh, dải tên xám trong. Đích đo: sáng trung bình khoảng 130, độ rực khoảng 25 đến 32.
- Máy yếu bộ nhớ thì đặt `CAM_POOL=1` (Prism Gunship tốn nhất).
- **Bộ binh:** giữ tranh của người chơi trong `tools/cameo_src`, chỉ chỉnh sáng và lên khung chung.
- **Cameo bản 149** (28 tệp, 19 ô, tranh của tác giả mod). Mốc đo trên 550 cameo của Mental Omega: độ sáng trung vị 120, điểm cháy trắng (kênh cao nhất từ 250) trung vị 2,1%, 90% số cameo dưới 7,1%.
  - Chín ô có tranh lớn (Thunderbird, F-22 Raptor, Laser Tech, Drop Control, Stingray, Carrier, Destroyer, Ore Purifier, Camaleon) thu lại từ `tools/cameo_src` bằng `make_infantry_cameo.py`: bảng `KHUNG` cắt khung, `vai()` nén chỗ quá sáng. Bản 60x48 kèm gói cháy tới 32%.
  - Ambush, Resistance: chỉnh trong bảng `TRANH` của `make_power_cameos.py`. Warshop, Apache, Robot Tank: trộn 45% ô cũ với 55% ô của gói.
  - Flak Cannon, Citadel, Converter, Apocalypse, Bombardier: dùng nguyên tệp của gói. ĐỪNG chạy lại `make_infantry_cameo.py apoc bombardier` vào `assets/`, sẽ mất bản đã chỉnh.
- **Cameo bản 155** (24 tệp, 14 ô, tranh của tác giả mod, nền cảnh thật riêng từng xe):
  - Chín xe (Apache, Bulldog, Bradley, Linebacker, Skyhammer, Rhino, Flak Track, V3, Medved) thu lại từ `tools/cameo_src/xe` bằng `make_vehicle_cameos.py`: quay trái theo `TRAI`, nén chỗ cháy trắng. Đừng chạy `make_cameos.py` cho các xe này. Bản 156 thêm M1 Abrams, bản 158 thêm Chrono Miner, bản 159 thêm Mirage, Prism, Chrono Tank (tranh 5:4, lấy cả khung).
  - Humvee, Robot Tank, Warshop, Ambush, Resistance dùng tệp của gói (Resistance, Humvee dịu bớt màu gắt). ĐỪNG chạy lại `make_power_cameos.py` cho Ambush, Resistance, Warshop vào `assets/`.
- **Cameo chiêu hỗ trợ vẽ theo Mental Omega** (người dùng dặn, bản 117; đã xem đủ 94 cameo chiêu của MO):
  - Mỗi chiêu là một cảnh riêng kín khung, KHÔNG dùng nền chung của phe như cameo xe và nhà.
  - Một tông màu chủ đạo cho cả ảnh, mỗi chiêu một tông, liếc qua là phân biệt được.
  - Một vật thể to, nhìn gần, được phép bị khung cắt bớt; có chất liệu thật (thép xước, vải dù, vải nhung), nền mờ.
  - KHÔNG viền đen, KHÔNG biểu tượng phẳng, mũi tên, đồng xu, tấm khiên vẽ kiểu icon.
  - Số đo trung bình của MO: sáng 125, tương phản 54, độ gắt giữa hai điểm ảnh cạnh nhau 19. Kiểu dán icon cũ (bản 115, 116) là 72 và 36.
  - Dựng cảnh: `tools/blender/cameo_chieu.py` (Blender Cycles), rồi `tools/make_power_cameos.py` thêm nét cọ, ép tông, in chữ. Từ bản 119 hầu hết cảnh nằm ở `tools/blender/cameo_chieu2.py`.
  - Bản 118 đo lại 94 cameo của MO: độ gắt trung bình 18,5, cao nhất 36. Cảnh nhiều chi tiết mảnh (súng nằm ngang, xoáy nhiều vạch) đẹp ở cỡ lớn nhưng vỡ ở 60x48: luôn thu nhỏ rồi mới duyệt.
  - Tên dài tách hai dòng bằng dấu `|` trong bảng `CANH`.
  - **Vẽ thẳng việc chiêu làm, không vẽ ẩn dụ** (người dùng dặn, bản 119: "hãy làm gần giống MO, nhiều cameo lệch nhịp và bị hiểu sai mục đích"). Chiêu gọi quân thì vẽ đúng quân đó (dù, xe, lính); tăng sức cho xe thì vẽ xe trong quầng sáng; huấn luyện thì vẽ hàng lính; đánh dấu thì vẽ tâm ngắm; quét thì vẽ vòng quét. Đã bỏ: tắc kè hoa, bánh răng, mũ sắt, tấm thép, huân chương, vệ tinh, khoang máy bay.
  - Trước khi vẽ: tìm chiêu cùng việc trong 94 cameo của MO, ghi tên vào cột cuối bảng `CANH`, vẽ cùng loại cảnh bằng mẫu của mình, rồi đặt cạnh nhau ở cỡ 60x48 để duyệt. Không chép hình của MO.
  - Từ bản 121, 11 chiêu dùng tranh của tác giả mod (`tools/cameo_src/chieu/`): Elite, Efficient, Resistance Training, Airborne, Ambush, Flame Turret, Minibots, Smoke Bombs, Wall Destroyer, Overdrive, Force Shield. Bản 131 thêm bốn chiêu Pacific: Cryo Strike, Cryo Storm, Recon Drone, Rocket Rain. Bảng `TRANH` trong `make_power_cameos.py` ghi khung cắt, độ nâng tối, độ bão hòa; cắt sao cho chủ thể nằm trên dải tên. Đổi tranh: thay file cùng tên rồi chạy `python3 tools/make_power_cameos.py - - - <tên>`.
  - Khung chung (`finish(..., mo=True)`): dải tên mép cắt gọn từ hàng 41, chữ hàng 42 đến 46, không viền đen dày; độ sáng và tương phản tự cân về gần 125 và 54.
- **Phe Xô Viết có nền riêng:** đồng tuyết công nghiệp do tác giả mod vẽ (`tools/cameo_bg/soviet_tundra.png`), dải tên xám. Bộ cameo trong `assets/soviet` do tác giả mod làm lại là bản chuẩn: `make_cameos.py` từ chối vẽ đè (danh sách `BY_HAND`). Cameo mới của phe dùng `tundra()` thay cho `scene(...)`, `key=KEY`; dải tên xám tự áp dụng khi file nằm trong `assets/soviet`. Lửa trên nền sáng thì giảm quầng (`glow=.35`).
- Tranh bộ binh Xô Viết có nền tối thì tách người bằng mặt nạ `tools/cameo_src/<tên>_mask.png` rồi đặt lên nền chung (bảng `SNOW` trong `make_infantry_cameo.py`). Tranh mới nên vẽ sẵn trên nền tuyết hoặc trời xám như Liquidator.
- Thêm đơn vị: một hàm dựng cảnh và một dòng trong bảng `UNITS`.
- Trong art: `CameoPCX=`, `AltCameoPCX=` (Elite, ba vạch vàng). Cameo SHP cũ vẫn giữ làm dự phòng; muốn quay lại thì xóa hai dòng này.
- Các nút thử mod (`mod/dev`): `tools/make_client_art.py`, `tools/make_cheat_cameo.py`, cùng khung qua `power()`.
- Bản bộ binh tự dựng bằng khối 3D (dự trữ, chưa dùng): `tools/make_sculpt_cameo.py`, kết quả ở `mod/reserve/cameo_tu_dung`.

## Hiệu ứng support power phải nhẹ
Học cách làm của Mental Omega (chỉ học cách dựng, hình tự vẽ):

| Loại chiêu | Khuôn | Của mình |
|---|---|---|
| Quét, hé bản đồ | Một radar nhỏ giữa vùng, không gắn gì lên mục tiêu | `USSCAN` |
| Đánh dấu | Vòng ngắm xoay chụm lại rồi tắt; mỗi mục tiêu một biểu tượng tĩnh | `USMRKI`, `USMARK` |
| Tăng sức | Mỗi đơn vị một mũi tên tĩnh, công trình bị loại bằng `Verses` 0% | `EUCOVI` |
| Thả quân | Pháo khói màu ở điểm thả | `USFLAR` |

- Hoạt ảnh chính: dưới 3.500 điểm ảnh mỗi khung, tổng dưới 60.000, `Layer=ground`; hình phẳng thêm `Flat=yes` để nhà che lên trên.
- Ngoại lệ: hai chiêu cấp cao của Chrono Warshop được dày hơn, dưới 16.000 điểm ảnh mỗi khung và 170.000 tổng (Mental Omega tới khoảng 20.000 và 197.000), tắt trong 20 đến 24 khung, trong suốt 25%.
- Ngoại lệ: vòm Force Shield (`EUSHDM`) phủ 4 ô nên dưới 27.000 điểm ảnh mỗi khung, nhưng chỉ vẽ viền tổ ong mảnh, rỗng giữa (vòm của Mental Omega tô kín khoảng 47.000).
- Biểu tượng trên mục tiêu: đúng 1 khung, dưới 160 điểm ảnh. Không dùng `Tint`.
- `tests/test_armory.py` canh các giới hạn này.

## Vũ khí đánh được gì
Đếm trong rules của Mental Omega: 151 trên 205 đơn vị có vũ khí đánh được cả bộ binh, xe và công trình. Quy tắc rút ra:

- **Mặc định mọi đơn vị đánh được mọi mục tiêu mặt đất.** Sai mục tiêu thì yếu, không phải không bắn được: khoảng 10 đến 30% trong `Verses`. Từ 2% trở xuống máy không tự bắn, 0% là cấm.
- Xe có hai súng được chia việc: pháo 0% với bộ binh để máy tự đổi sang súng máy. Cả hai cùng khác 0% thì súng phụ không bao giờ bắn.
- Không dùng `CanTargetHouses=enemies` và `AffectsAllies=no` cho súng: nhà dân và phe trung lập tính là đồng minh, nên bắn vào không được hoặc không mất máu.
- Súng bắn mặt đất cần `empty` trong `CanTarget` để giữ Ctrl bắn được xuống đất và vào tường.
- **Ngoại lệ:** phòng không (Linebacker), hồi máu và sửa chữa, đánh dấu mục tiêu, bắn tỉa và điều khiển trí não. Súng mặt đất không bắn máy bay trừ khi đạn có `AA=yes`.
- Lính hỗ trợ (Combat Medic) thêm `Versus.<giáp>.PassiveAcquire=no` để không tự lao vào bắn xe.

`tests/test_targets.py` canh các quy tắc này.

Lính súng trường yếu với xe tăng: xem `docs/BALANCE.md`.

## Vòng thử nhanh
Mở `TestClient.bat`, chọn cấu hình, bấm Vào trận. Có lỗi thì ghi mô tả, bấm Gói báo lỗi rồi gửi ZIP. Có bản mới thì bấm Cập nhật mod. Chi tiết: `docs/TEST_CLIENT.md`.

## Tỷ lệ nòng pháo
- Người chơi góp ý nòng của nhiều xe hơi to. Đo lại thì các xe tạc mới (Rhino, Apocalypse, Chrono Tank, Arbalest, Mirage) dày gấp hai đến bốn lần xe cùng loại của Mental Omega, còn M1 Abrams và Bulldog thì ổn.
- Bản 60 thu mặt cắt nòng còn khoảng 66 đến 75%, gốc nòng còn khoảng 80 đến 88%. Chiều dài và điểm bắn không đổi.
- Khi tạc xe mới: loa nòng không quá 15% bề ngang thân xe, thân nòng không quá 10%. `tests/test_barrels.py` kiểm tra; thêm xe mới vào bảng `TANKS`.
- Hai cuộn Tesla của Groza cũng thu còn 74%, giữ nguyên chiều dài và điểm phóng điện. Cuộn không quá 23% bề ngang thân xe.
- Không áp dụng cho đầu lăng kính của Prism Tank và súng phòng không nhiều nòng.

## Bảng màu đơn vị: không dùng bảng của MO
MO thay `unittem.pal` bằng bảng riêng, có dải xanh ở ô 204–239. Trong bảng gốc của game, các ô đó là hồng cánh sen. Bản 85 đến 87 từng chọn màu theo bảng MO nên hoạt cảnh của Chrono Warshop và Shield Command dính ô hồng. `fix_building_anims.py` và `fit_units.py` giờ dừng lại nếu nhận nhầm bảng; `tests/test_in_game_looks.py` kiểm tra lại. Khi đo hình của MO thì dùng bảng MO, khi tô hình của mod thì dùng bảng gốc.

## Đợt soi toàn bộ với Mental Omega (bản 87)

Đo 30 xe, máy bay, 12 công trình, 12 lính cạnh món cùng vai trò của MO, cùng bảng màu, cùng góc nhìn.

| | Mod bản 86 | MO | Mod bản 87 |
|---|---|---|---|
| Xe: sáng trung bình (đa số) | 69–96, drone 127 | 78–114 | 78–101 |
| Xe: độ chi tiết (chênh sáng giữa hai điểm cạnh nhau) | 13–27 | 14–29 | 15–28 |
| Nhà: màu phe trên bề mặt | 3–8,5% | 5–15%, vài món 30% | 5–8,5% |
| Nhà: độ chi tiết | 21–27 | 24–32 | 25–30 |

- **Xe:** `fit_units.py` thêm bước khối: gờ giáp bắt sáng, khe và hốc tối đi, tính theo phần đặc quanh từng voxel. Bảng `DIM` hạ riêng món nào sáng hơn MO (drone Skyhammer, Chrono Miner).
- **Nhà:** diềm mái là màu phe, viền sáng ở trên (`hull` trong `mat.js`); `vanilla_grade.py` tăng tương phản cục bộ (`net`).
- **Bộ binh giữ nguyên:** cao 28 điểm ảnh, bằng lính gốc của game (28); độ sáng nằm giữa lính gốc và MO. Khi đo phải bỏ màu 12 (bóng đen liền thân), nếu không số đo sẽ tối và to giả.
- Không đuổi theo MO ở chỗ nào làm hình chói hơn: người dùng đã chê bản 84 quá sáng.

## Cỡ và độ sáng của xe (bản 85)
- Ảnh chụp trong game cho thấy xe Mỹ nhỏ và nhạt hơn hẳn nền cát. Mốc cỡ (đơn vị voxel, dài x rộng): xe nhẹ 50 x 30, xe tăng chính 61 x 40, tăng nặng 80 x 43, xe phóng drone 84 x 45, máy bay 79 trở lên.
- `tools/fit_units.py` làm một lượt: phóng khung `.vxl` và `.hva`, nhân tọa độ nòng trong `mod/artmod.ini`, hạ xám sáng và màu phe nhạt. Dấu vân tay ở `tools/fit_units.json` nên chạy lại không bị nhân chồng. **Chạy nó sau mỗi lần dựng lại xe bằng `make_*.py`,** rồi dựng lại xác xe bằng `tools/make_wrecks.py`.
- Máy bay (bản 86, dài x rộng): Prism Gunship 115 x 101 (Thor Gunship của MO 115 x 76, trước là 94 x 83); Thunderbird sải cánh 132 (máy bay ném bom của MO 119 đến 150, trước là 106). Krechet lúc đáp 102 x 51, MO 108 x 56 nên giữ nguyên. Đổi cỡ thì sửa bảng `CO` rồi chạy lại công cụ, nó chỉ nhân phần chênh.
- **Độ chói theo hướng quay** (bản 90): đèn của game chiếu từ phía trái-dưới màn hình (góc 240 độ, chúi 20 độ), mặt nào quay trúng đèn thì xám vừa cũng thành gần trắng. Phải đo cả 8 hướng, lấy hướng chói nhất, không chỉ lấy trung bình. Mốc: trực thăng MO 101 đến 118, dưới 18% điểm gần trắng; Apache từng là 130 và 22%, nay 97 và 4%. Hạ riêng một xe bằng bảng `DIM`, dựng lại từ model gốc. Xám xanh 88–95 bị chiếu mạnh thì ngả tím: tên trong `XAM` được đổi mặt hông sang xám trung tính.
- Người dùng thấy đơn vị bé (bản 89): đo trên màn hình thì xe của mod bằng hoặc to hơn MO. Màn 1920x1080 làm mọi thứ nhỏ đi, kể cả hình gốc; chỉnh ở **Cỡ hình** của Test Client trước khi phóng model.
- `ExtraUnitLight`, `ExtraInfantryLight`, `ExtraAircraftLight` trong `[AudioVisual]` là 0,08 thay cho 0,2.

## Hoạt cảnh gắn trên nhà (bản 85)
- Game vẽ `ActiveAnim`, `SpecialAnim` của nhà bằng **bảng màu của nhà** và bỏ qua `CustomPalette`: dùng bảng riêng thì ra nhiễu màu (Ore Purifier). Chỉ dùng màu trong bảng đơn vị.
- Thân nhà che mất hoạt cảnh nằm trước nó. `tools/fix_building_anims.py` khoét thân nhà đúng vùng đó và đưa phần nền vào khung hoạt cảnh. Chạy sau mỗi lần dựng lại nhà.
- `BibShape` phải trỏ tên có chữ `GG`, có khối riêng trong art (`Layer=ground`, `NewTheater=no`) và có tên trong `[Animations]`.
- **Bóng của thân không được phủ lên sân** (bản 90): game vẽ bóng trước, sân vẽ sau và bị loại ở mọi điểm đã có bóng. Ore Purifier từng mất cả sân vì khung bóng có hình cái sân. `fix_building_anims.py` khoét bóng khỏi vùng sân.
- `tests/test_in_game_looks.py` canh các quy tắc này.

## Dựng hình bằng Blender (bản 92 trở đi)

Cần `pip install bpy==5.3.1` trong môi trường ảo riêng (khoảng 1,1 GB); không cần mở giao diện Blender.

**Công trình**: các cảnh trong `tools/orbital_uplink/` vẫn là bản vẽ gốc, Blender chỉ lo ánh sáng, vật liệu và bóng.

1. `node tools/orbital_uplink/dump.js <thư mục> <cảnh>`: xuất lưới từng khung.
2. `python tools/blender/nha.py <thư mục> <ảnh> 3 20 <khung ...>`: kết xuất. Biến `LUONG` là số luồng, `VUNG=x0,y0,x1,y1` chỉ kết xuất phần động nên nhanh hơn nhiều.
3. `python3 tools/blender/ghep.py <unit.pal> <thư mục> <ảnh> <assets/.../tên> <ra>`: ghép thành thân, hoạt cảnh, cảnh xây. Tự chọn độ phơi sáng để giữ nguyên độ sáng của hình đang dùng (đã đo với MO), tự đục thân dưới phần động, tự xử lý sân (`bb`) và tháp xoay 32 hướng.

AFC HQ có bộ dựng riêng: `node tools/airforce_hq/dump.js <thư mục>`, rồi `nha.py`, rồi `tools/blender/ghep_hq.py` (lấy mặt nạ từng lớp từ SHP đang dùng, nên đổi dáng thì chạy `build.js` trước).

Các bẫy đã gặp: khung cảnh xây dùng ít mẫu hơn (`nha.py` tự giảm) vì chỉ hiện một giây; vàng để kim loại cao sẽ thành nâu ở cỡ nhỏ; đỏ hắt lên thép phải quy về dải đỏ, không thì ra cam nâu; thiếu danh sách `burn` thì cảnh hư hại không có vết cháy.

Sửa cảnh JS thì phải chạy lại cả ba bước; chạy thẳng `build.js` sẽ ra lại hình kiểu cũ.

**Xe**: có hai cách, chọn theo ảnh ở **đúng cỡ trong game**, không theo ảnh phóng to.

- `tools/blender/to_khoi.py`: giữ nguyên dáng voxel, chỉ tô lại. Mặc định cho cả dàn xe, kể cả Rhino. Chuẩn từ bản 95, đo trên 30 xe của MO:
  - **Hông sáng gấp đôi mặt trên**: mặt trên khoảng 66, hông 134 (Đồng Minh) hoặc 124 (Xô Viết), đo bằng độ sáng nhìn thấy, trung bình 8 hướng quay. Bản 93 làm hai mặt gần bằng nhau (80 và 90) nên xe bị chìm. Công cụ tự đo và tự chỉnh từng xe.
  - **Ba dải màu sạch**: thép 80–95, rêu 64–79, xám 48–63. Để máy chọn tự do cả bảng màu thì ra bẩn, hồng, vàng lẫn. Hông không dùng ô sáng hơn 88 (thép), 72 (rêu): đèn chiếu vào là trắng bệch.
  - Lọc hạt trên mảng giáp; xích, lốp, khe tối hẳn; kính xanh tối thành đen; cánh quạt tối đều.
  - Mặt vát nhiều bậc voxel (má tháp, mũi xe) thì ra sọc: tên trong `MIN` được lấy pháp tuyến trên vùng rộng hơn và hạ trần sáng của hông.
  - Vỏ một lớp bị thủng ở bậc chéo, nhìn xuyên vào ruột thành chấm đen: dùng hàm `vo` của `make_abrams.py` cho xe tạc mới có mặt vát.
  - Ô màu 32–40 là trắng, không phải đỏ. Đèn đỏ dùng 200.
  - Tham số độ sáng: .95 cho cả dàn, .90 Abrams (hình bản 96), .88 F-22, .82 Apache, .78 Thunderbird.
- `tools/blender/luoi_xe.py` + một tệp cho mỗi xe (`rhino.py`): dựng lưới thật từ đầu. Đáng làm khi dáng cũ yếu. Đã thử với Bulldog: chi tiết nhỏ hơn một điểm ảnh biến thành hạt nhiễu, thua bản tô lại, nên không dùng.

Các tệp `make_<xe>.py` vẫn dựng dáng; chạy xong phải qua `to_khoi.py` rồi mới chép vào `assets/`. Không chạy `to_khoi.py` chồng lên tệp đã tô. Tháp phụ (`usbrdtur1..4`, `acprstur1..3`) tô chung một lệnh với thân xe (`<thân> <tháp phụ>`), rồi chỉ lấy tệp tháp. Dáng Rhino dựng bằng `tools/blender/rhino.py`, `make_rhino.py` là bản cũ.

Đổi voxel xong: làm lại xác xe bằng `make_wrecks.py` và cập nhật dấu trong `tools/fit_units.json`. Bảng VPL lấy từ tệp của game nên không đưa vào repo.

## Xe có chân, đèn sáng và xác xe (bản 126)
- **Chân bước:** thân là voxel nhiều mảnh, HVA nhiều khung; game chọn khung theo quãng đường đã đi, tối đa 32 khung. Bàn chân phải chạm đất ở mọi khung. `make_tengu.py` là mẫu.
- **Đèn lơ (cyan):** ô màu 2 của bảng voxel. Tránh 204 đến 254.
- **Mặt sau xe:** nhìn từ sau lên thì mặt đứng ăn đèn mạnh nhất, tô thép thường là trắng bệch. Dùng 54 đến 58.
- **Xác xe:** `make_wreck_parts.py` tách thân và tháp cho `make_wrecks.py`.

## Ảnh cây công nghệ

`python3 tools/make_tech_tree.py <INI nền> <thư mục game> <thư mục ảnh>` (cần `pillow`, `numpy`, `ra2mix`) vẽ mỗi phe một ảnh, đọc thẳng từ rules nên luôn khớp bản mod hiện tại. Trình bày theo trang Tech Tree của mentalomega.com. Ảnh có cameo gốc của game: không đưa lên repo.

## Độ sáng của nhà (bản 177)
- Đo khung đầu, bỏ bóng và màu phe: trung bình nhà mod ngang Mental Omega (95 so với 99) nhưng 10% điểm sáng nhất gắt hơn (186 so với 171), thấy rõ ở mái trắng và bồn trắng.
- `python3 tools/tone_buildings.py <unittem.pal>` nén vùng sáng hơn 125 và làm ấm nhẹ. **Chạy nó sau mỗi lần dựng lại nhà bằng `make_*.py`;** `tests/test_tone_buildings.py` báo nếu quên.
