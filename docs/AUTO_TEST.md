# Chạy game thật trong máy ảo Linux

Đã thử ngày 24/12/2026 trên Ubuntu 24.04: `gamemd.exe` 1.001 + Syringe 0.7.2.0 + CnCNet Spawner vào được trận skirmish và chạy đủ 45 giây.
Cùng ngày, bản 124: **chạy được cả mod với Ares 3.0p1 + Phobos 0.4.0.2**, bấm được thanh bên và support power bằng `xdotool`.

## Cài
```bash
dpkg --add-architecture i386 && apt-get update
```
```bash
apt-get install -y --no-install-recommends wine wine32:i386 xvfb openbox x11-utils imagemagick xdotool
```

## Thư mục game cần có
- Từ bản game của người dùng: `gamemd.exe`, `ra2.mix`, `ra2md.mix`, `language.mix`, `langmd.mix`, `multi.mix`, `multimd.mix`, `binkw32.dll`, `blowfish.dll`, `Syringe.exe`, `Ares.dll`, `Phobos.dll`, `CnCNet-Spawner.dll`.
- `ddraw.dll` là cnc-ddraw (có trong CnCNet client mod base), `ddraw.ini` đặt `renderer=gdi`, `windowed=true`, `fullscreen=false`.
- `RA2MD.INI` **không** có `Video.Windowed=yes`: game đòi mặt vẽ 16-bit và sẽ báo `TXT_INVALIDMODE`.
- `spawn.ini`, `spawnmap.ini` và nội dung bản dev của mod.

Không đưa file nào ở trên vào repo.

INI nền (`rulesmd.ini`, `artmd.ini`) phải có `+=rulesmod.ini` / `+=artmod.ini` trong `[#include]`. Thiếu thì game vẫn chạy nhưng **không có** đơn vị nào của mod, chỉ thấy cảnh báo `Failed to parse` hàng loạt.

Thiếu `ra2.mix` vẫn thử được phần lớn: đặt MIX rỗng 10 byte và bảng màu thay thế cho file nào `debug.log` hoặc Wine báo thiếu. Màu mặt đất, khung thanh bên và hình gốc của RA2 khi đó sai hoặc mất; xe, lính, nhà, hiệu ứng và cameo của mod vẫn đúng.

## Chạy
`bash tools/run_in_wine.sh <thư mục game> <thư mục ảnh> [số giây] [cách mấy giây]`. Văng thì in địa chỉ và trả mã 1, trận kết thúc sớm trả mã 2. Cuối cùng in mọi dòng `Failed to parse` trong `debug.log`: **đây là chỗ bắt lỗi chính tả INI mà lint không thấy**.

`python3 tools/wine_battle.py` dựng trận thử: chọn xe, lính, nhà, mỗi đơn vị có bia đứng trước mặt; `--powers` cho mọi support power sẵn sàng ngay.

## Bấm chuột
- Bấm vào đơn vị rồi bấm vào mục tiêu là ra lệnh được như người chơi.
- Cửa sổ game ở (112, 84) trên màn hình ảo 1024x768. Cameo: cột x = 796 và 860, hàng đầu y = 336, mỗi hàng cách 50.
- Giữ chuột 0,15 giây (`mousedown`, chờ, `mouseup`); bấm thử hai lần xuống bản đồ trước vì cú đầu chỉ lấy focus.
- Có sân bay thì thanh bên mở tab máy bay. Phím `w` chuyển sang tab phòng thủ, nơi để support power.
- Chạy ba trận cùng lúc trên 4 nhân thì mất khoảng 38 giây mới vào trận; một trận thì khoảng 15 giây.

## Bản 124 đã thử
| Nội dung | Kết quả |
|---|---|
| 25 xe, 12 lính, 15 công trình của mod trong trận | hiện hình, bắn được, không văng |
| Xác xe, cháy, phóng xạ, đóng băng của Chrono Tank, laser Abrams | đúng |
| Bogatyr | phát thứ 4 bắn đôi, đo trên phim: khung 40, 100, 159 |
| Support power của Mỹ, Châu Âu, Nga, Latin, Đông Âu | mọi nút bấm đều kích hoạt |
| Colibri trước và sau khi sửa | trước: nằm im dưới đất khi gặp xe; sau: cất cánh xả súng. Napalm vào nhà đúng ở cả hai |
| AI: ba trận 4 bên | chạy tới lúc người chơi đứng yên bị diệt (khoảng 120 đến 330 giây máy thật), không văng; AI Nga, Latin, Đông Âu có dùng quân mới |
| Lỗi tìm ra | `CanTarget=building` (Colibri), `ROWreckFlash` chưa đăng ký |

## Bẫy đã gặp
- Thử support power phải bắn cả mục tiêu xa, sát mép map: Wall Destroyer và Nuclear Drones chỉ trượt ở đó.
- `Trajectory=Bombard` của Phobos 0.4.0.2 làm tròn tốc độ leo về số nguyên mỗi khung hình; đừng dùng cho đường bay dài.
- Kiểu `EMPulse`: bắn hai phát cách nhau vài giây thì phát sau đè phát trước.
- Mở trận mới ngay khi trận cũ trên cùng prefix vừa tắt thì game đứng ở màn hình đen lúc nạp (Wine chưa tắt hẳn): chờ khoảng 10 giây.
- Địch không còn quân thì trận kết thúc ngay, màn hình đen: không phải văng.
- AI không có Construction Yard thì bán hết nhà; đừng dùng xe MCV của AI làm bia vì nó sẽ đem đi dựng.
- Thiếu `/run/user/0`: Wine văng ngay (`free(): invalid pointer`).
- Không có trình quản lý cửa sổ: phím không vào game.
- File rời cạnh `gamemd.exe` được đọc trước file cùng tên trong MIX, nên một MIX rỗng sẽ che mất MIX thật.

## Bãi bắn tự chấm điểm (bản 125)
`tools/wine_range.py` dựng trận mà **game tự ghi kết quả**: mỗi bia có một trigger, bia chết thì ghi số giây của trận vào biến Phobos.

- `python3 tools/wine_range.py map <thư mục game> <rulesmd.ini gốc> <lô 0-6>` rồi chạy bằng `run_in_wine.sh`. Lô 0 đến 5 là 65 đơn vị và công trình thủ x 4 loại bia x 2 cấp; lô 6 là phòng không bắn Kirov đang bay.
- Cần `DebugKeysEnabled=true` trong `[GlobalControls]` của `extenginerules.ini` và phím `Save Variables to File` trong `KEYBOARDMD.INI`; bấm phím đó thì game ghi `locals.ini`.
- `python3 tools/wine_range.py cham <rulesmd.ini gốc> locals.ini` so số đo với phép tính tay.
- V3 và Skyhammer không tự bắn khi đứng gác (`CanPassiveAquire=no`, như bản gốc): hai xe này đo bằng cách bấm lệnh.

## Kịch bản tấn công của máy (bản 125)
Game không bỏ qua đội có quân bị khóa: đội đó vẫn được lập, đứng chờ mãi và chiếm chỗ. Trước bản 125 máy Mỹ có 46 trong 63 kịch bản như vậy (gọi GI, Grizzly, IFV, Harrier), máy Nga 15 trong 51, Châu Âu 6 và Pacific 25 trong 59; đo trong trận thì máy Mỹ 794 giây không ra xe tăng nào.

- `python3 tools/make_ai_teams.py <aimd.ini gốc> <rulesmd.ini gốc>` sinh lại phần cuối `mod/aimod.ini`: giữ chiến thuật, trọng số, sĩ số gốc, chỉ thay quân theo bảng `THAY`.
- Đổi quân của phe nào (khóa, mở, đổi `RequiredHouses`) thì chạy lại lệnh này. `pack_mod.py` từ chối đóng gói nếu còn kịch bản hỏng, hoặc có đơn vị chiến đấu nào chưa đội nào của phe đó gọi tới (bản 143).

### Dạy máy dùng hết quân mới (bản 143)
Rà lại thì mỗi phe còn 3 đến 6 đơn vị máy không bao giờ mua: Carrier, Aegis Cruiser, SEAL, Dolphin (mọi phe Đồng Minh), Humvee, PeaceTrooper, Sniper, Medic, Radar Truck, Chrono Tank, Boris, Flame Trooper của Russia, Morzh, Blast Runner, Demolition Truck. Đã thêm 20 đội vào bảng `THEM`, đội hình và mức ưu tiên theo đội tương đương của Mental Omega.

- **Đội tàu lấy xưởng đóng tàu làm điều kiện.** Trước đây đội Molniya và Akula chỉ hỏi Battle Lab hay Citadel, nên trên bản đồ không có biển vẫn được lập rồi đứng chờ mãi.
- **Bật cả mức Dễ.** Các đội riêng của mod trước chỉ bật cho Vừa và Khó; Mental Omega cho mức Dễ dùng một phần ba số đội.
- Không dạy: quân ăn cắp công nghệ (Yuri Clone, Psi-Corp Trooper, Chrono Ivan, Chrono Commando) và ba loại vận tải, vì máy không đổ bộ.

Thử trong game (Wine): dựng sẵn căn cứ đủ nhà cho máy mức Khó, tăng tốc sản xuất, ghi giây đầu tiên thấy từng loại quân. Mọi đơn vị chiến đấu của mod đều đã được máy mua ít nhất một lần, ở America, European, Pacific, Russia, Latin Union và Eastern Bastion.

- Đội của máy có điều kiện về phía địch: Krechet chỉ được gọi khi địch có trên 2 nhà điện, chó chỉ khi địch có Spy (theo bản gốc). Trận thử thiếu mấy thứ đó thì không thấy, không phải lỗi.
- Mỗi lần mở lô mới phải đợi lô cũ đóng hẳn (`wineserver` biến mất) thêm khoảng 14 giây, không thì game treo lúc nạp.
- Bản đồ thử không có quặng thì đặt `HarvestersPerRefinery=0,0,0`, không thì máy đào đậu chết ở cửa xưởng và chặn quân ra.

### Nâng cấp đổi loại xe làm kẹt xưởng của máy (sửa ở bản 143)
Laser Tech Center, Chrono Warshop, Napalm Storage, Nuclear Converter và Cryo Nexus Spire đổi xe sang loại khác (Abrams thành Abrams laser). Trước bản 143 xe đổi ngay khi vừa ra xưởng, nên đội đang gom quân của máy không nhận ra nó, đặt mua lại mãi, và xưởng xe chỉ lo cho đội đó tới khi đội bị giải tán (5000 khung, khoảng 338 giây). Có Laser Tech Center máy Mỹ chỉ ra được Abrams; bỏ nhà đó đi thì ra gần đủ mọi xe.

- Người chơi: như cũ, có nhà là đổi ngay (`SW.AllowAI=no`).
- Máy: nhà phát dấu chờ cho xe mỗi 6 giây; xe vào tầm bắn mục tiêu thì dấu mất và xe mới đổi. Lúc đó đội đã đủ quân và đã lên đường.
- Thêm nâng cấp kiểu này thì phải làm đủ hai nửa; `tests/test_ai_upgrades.py` kiểm tra.


## Đạn vọt qua mục tiêu (bản 126)
Đạn bám (`ROT` lớn) đi mỗi khung một bước dài; bước dài hơn bán kính nổ thì ở vài khoảng cách hẹp nó nổ lệch và gây 0 sát thương. Bắn một khoảng cách không đủ để thấy: phải quét nhiều khoảng cách lẻ. `TankShot` đã quét 180 khoảng cách, xem `TANK_SHOTS.md`.

## Thử toàn diện bản 146 (25/12/2026)
60 trận tự chạy trong máy ảo, không trận nào văng hay treo, nhật ký không có dòng đọc INI hỏng. Không phải sửa gì trong mod.

| Phần | Cách thử | Kết quả |
|---|---|---|
| Vũ khí | Mọi đơn vị và tháp phòng thủ, thường và tinh nhuệ, bắn Grizzly, GI, Pillbox, Destroyer, Kirov, Rocketeer; so giây hạ với giây tính từ INI | Khớp. Chỗ lệch đều có lý do: hết đạn phải nạp (Colibri), nghỉ giữa hai quả lựu đạn (Spetsnaz), súng quay nhanh dần, pháo cối tản đạn, Vulcan bắn tản |
| Support power | 6 phe, từng chiêu vào một cụm bia; B-52 và Wall Destroyer có bài riêng | Đều ra chiêu đúng chỗ |
| Máy mua quân | 9 trận có sẵn căn cứ đủ công trình | Mọi quân mới của 6 phe đều được mua, kể cả Valen và Yukino. Krechet chỉ thấy ở trận máy đánh máy |
| Máy đánh máy | 6 trận ba phe, có cả Yuri | 5 trận chạy hết giờ, 1 trận có phe thắng |
| Lưu và nạp | Nạp file lưu tự động của 3 trận trên rồi chơi tiếp | Cả 3 nạp được |
| Thanh xây dựng | 7 phe, đủ công trình | Đủ nút, đúng tên, đúng cameo |
| Máy bay | Bấm chuột ra lệnh cho F-22, Thunderbird, Black Eagle, Sapsan; trực thăng tự đánh | Đều trúng |

Chưa thử: chơi mạng, mất điện, chiếm công trình, lính vào nhà dân, nghe âm thanh, máy có dùng chiêu của hai tướng không.

## Đấu quân bằng tiền (bản 152)
Một bản đồ 15 ô đất tách nhau, mỗi ô hai phe đấu tự động với cùng số tiền, nên một lần chạy đủ 15 cặp của sáu phe. Sáu bản đồ là 90 trận: đầu trận 6000$ (hai lượt, đổi bên), chỉ xe 6000$, giữa và cuối trận 12000$ (ba lượt).

| Đồng Minh gặp Xô Viết | Trước (bản 151) | Bản 152, lần 1 | Bản 152, lần 2 |
|---|---|---|---|
| Chỉ xe tăng hàng đầu (9 trận) | thắng 4, thua 5 | thắng 8, thua 1 | thắng 8, thua 1 |
| Đầu trận, có lính (18 trận) | thua 18 | thua 18 | thua 18 |
| Giữa và cuối trận (27 trận) | thắng 3, thua 17 | thắng 3, thua 18 | thắng 3, thua 19 |

Phần còn lại là trận chưa phân thắng bại khi hết giờ. Khi giá giảm thì phe đó được thêm xe cho đủ tiền.

Trận chỉ có lính, 1500$ mỗi bên, hai lượt: 25 Conscript của Russia thắng cả 10 trận. Conscript 60$ / 125 máu và GI 120$ / 135 máu đều đúng số của Mental Omega; trong bài đo này GI không hạ súng.

### Đo lại với GI và Guardian GI hạ súng
Kết quả Đồng Minh gặp Xô Viết, ghi thắng - thua, mỗi ô 6 trận. "Số của MO" là cùng bản đồ thử nhưng đè giá trị máu, tốc độ, sát thương và bảng giáp tương ứng của Mental Omega lên quân của mod.

| Đội hình | America | European Coalition | Pacific Coalition |
|---|---|---|---|
| Chỉ lính, GI lao lên | 3 - 3 | 2 - 4 | 0 - 6 |
| Chỉ lính, GI hạ súng | 3 - 3 (Ranger không hạ súng được) | 4 - 2 | 0 - 6 (chỉ có Guardian GI) |
| Xe kèm GI hạ súng | 0 - 6 | 0 - 6 | 0 - 6 |
| Xe, GI và Guardian GI hạ súng | 0 - 6 (Ranger, Tank Hunter) | 0 - 6 | 0 - 6 |
| Như trên, America mượn GI và Guardian GI | 0 - 6 | đội hình khác | đội hình khác |
| Như trên, số của MO | 3 - 3 | 0 - 6 | 0 - 6 |

Hạ súng giúp GI khi lính đấu lính nhưng không đổi kết quả trận có xe. Số của MO cũng thua ở kiểu đo lao thẳng này, nên **không dùng riêng bài đo này để tăng sức cho European và Pacific**; chỉ America kém hơn mốc MO.

### Bản 153: Conscript 80$, Bulldog 700$ (nhịp 48), Humvee 260 máu
Conscript 80$ là lựa chọn của chủ mod, đắt hơn Mental Omega (60$). Bulldog của MO 700$, nhịp 45; Humvee của MO 500$, 260 máu. Đội Xô Viết vẫn cùng số tiền nên bớt khoảng một phần tư Conscript. Thắng - thua - chưa xong, kèm chênh lệch trung bình.

| Đồng Minh gặp Xô Viết | America trước → sau | European trước → sau | Pacific trước → sau |
|---|---|---|---|
| Chỉ lính, GI hạ súng (6 trận) | 3-3 → 4-2 | 4-2 → 6-0 | 0-6 → 0-6 |
| Xe và lính chống tăng (6 trận) | 0-6 (-63%) → 1-5 (-30%) | 0-6 → 0-6 | 0-6 → 0-6 |
| Như trên, America mượn GI và Guardian GI | 0-6 (-38%) → 6-0 (+37%) | 0-6 → 0-6 | 0-6 → 0-6 |
| Chỉ xe (3 trận) | 3-0 (+34%) → 3-0 (+63%) | 3-0 → 3-0 | 2-1 → 2-1 |
| Giữa và cuối trận (9 trận) | 3-6 → 3-6 | 0-4-5 → 0-1-8 | 0-9 → 0-9 |

### Bản 154: Ranger và Tank Hunter hạ súng
America gặp Xô Viết, lính hạ súng từ đầu trận và giữ chỗ, xe vẫn lao lên. Số trong ngoặc là chênh lệch trung bình.

| Loại trận | Bản 153 | Bản 154 |
|---|---|---|
| Chỉ Ranger (6 trận) | 4-2 (+36%) | 6-0 (+80%) |
| Xe, Ranger, Tank Hunter (6 trận) | 1-5 (-30%) | 6-0 (+48%) |
| Cuối trận (3 trận) | 0-3 (-68%) | 0-3 (-59%) |

- Lợi thế đến từ chỗ lính giữ vị trí và bắn trước, không phải từ sát thương: bản thử mạnh hơn (Ranger 25, Tank Hunter nhịp 38 và tầm 7,5) cũng chỉ 5-1.
- America đang hơn mốc Mental Omega (3-3) ở kiểu trận phòng thủ này. Trả nhịp bắn Bulldog về 54 chỉ giảm từ +48% xuống +39%. Mốc MO đo với Conscript 60$, mod đang 80$.

Giới hạn: đội hình tự chọn, quân lao thẳng vào nhau, không điều khiển tay; chưa tính máy bay, hải quân, tướng, chiêu và phòng thủ. Tăng máu hoặc giảm giá thêm cho Fubuki, Battle Fortress, Tachira, Arashi, Mirage, SREF, Aegis AI, và bỏ nổ lan của Flak Trooper, đã thử nhưng không đổi kết quả nên không giữ.

Bẫy của bài thử:
- **Mức khó của máy làm lệch kết quả.** `[HouseHandicaps] Multi2=2` cho đối thủ dùng mục `[Difficult]` của rules: giáp x 0,8 và nhịp bắn chậm 20%. Mọi phép đo đấu tay đôi trước bản 168 dùng mức này, nên bên mình (hero, tăng tinh nhuệ...) trông mạnh hơn thật. Từ bản 168 đặt `Multi2=1`, và luôn đánh cả hai chiều vì bên của người chơi vẫn nhỉnh hơn do đi trước.
- Chia bản đồ thành đảo bằng ô nước (tile 322) thì một ván chạy được bốn trận riêng.
- Máy bay cần sân đặt sẵn trên bản đồ không tự cất cánh dù ghi `Hunt`; phải chọn và bấm chuột vào mục tiêu.
- Bắn bản thường của chiêu khi đã có nhà nâng cấp thì chiêu nổ ở ô 0,0 và nhật ký báo `failed to detonate`. Trong game nút đó đã được thay bằng bản mạnh hơn.
- Đợi file `xong` của lần chạy cũ thì đọc nhầm kết quả cũ: xem giờ của file.
- Nạp trận: thêm `LoadSaveGame=yes` và `SaveGameName=AUTOSAVE1.SAV` vào `[Settings]` của `spawn.ini`.
