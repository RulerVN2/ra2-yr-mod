# Giáp, máu và nhịp giao tranh (từ bản 64)

Lấy cách làm của Mental Omega làm chuẩn: chia lớp giáp cho rõ nghĩa, rồi đặt máu sao cho **thời gian hạ gục** ngang họ. Số máu không chép thẳng, vì sát thương hai bên khác nhau. Khi file khác trong `docs/` ghi số cũ thì lấy bảng ở đây.

## Vì sao đổi
Bản gốc xếp gần như mọi xe bọc thép vào `heavy`, từ Flak Track tới Apocalypse. Giáp vì thế không phân biệt được gì, chỉ còn máu. Mental Omega tách ba bậc và cho pháo tăng yếu dần khi giáp nặng lên.

## Lớp giáp
| Lớp | Dùng cho |
|---|---|
| `none` | dân, kỹ sư, chó, Crazy Ivan, Yuri |
| `flak` | lính thường: GI, Conscript, Guardian GI, Ranger, Flak Trooper, Initiate, Tank Hunter |
| `plate` | lính giáp nặng: Tesla Trooper, Desolator, Brute, PeaceTrooper, Prism Trooper, Volt Trooper, Liquidator, Bombardier |
| `light` | xe nhẹ và hỗ trợ: Flak Track, IFV, Bradley, Humvee, Robot Tank, Prism Tank, Gattling Tank, Halberd, Tengu, Arashi |
| `medium` | xe tăng thường, pháo tự hành, xe đào quặng, Medved, Chrono Tank |
| `heavy` | Apocalypse, Abrams, Aegis AI Tank, Battle Fortress, Mastermind, MCV |

Lớp con (Ares `[ArmorTypes]`) chép số từ lớp gốc, chỉ khác ở đầu đạn có ghi `Versus.<lớp>`:

| Lớp con | Gốc | Khác ở đâu |
|---|---|---|
| `jetpack` | `flak` | Rocketeer: tên lửa Guardian GI trúng 75% thay vì 20% |
| `flame` | `flak` | Flame Trooper, Firebrand: chỉ ăn 5% từ lửa của mod, không chết vì vết cháy của mình |
| `insulated` | `heavy` | Tesla Groza cách điện: vũ khí Tesla chỉ còn 45 đến 55% |
| `bomb` | `light` | Ba xe cảm tử Xô Viết: vụ nổ của nhau chỉ còn 25%, không nổ dây chuyền |
| `defense` | `steel` | công trình phòng thủ: lính chống tăng phá được (65 đến 70%), nhà thường thì không |
| `aircraft`, `airship` | `light`, `medium` | máy bay; Kirov và Prism Gunship: tách khỏi xe để sau này chỉnh riêng |
| `ship`, `frigate`, `boat` | `heavy`, `medium`, `light` | tàu chiến lớn; Aegis, Sea Scorpion, tàu vận tải; cá heo và mực |
| `dock` | `concrete` | xưởng tàu: siêu vũ khí trúng 150% |
| `super` | `concrete` | công trình siêu vũ khí: Lightning Storm chỉ còn 15%, Psychic Dominator 10% |

Pháo tăng lên `light` / `medium` / `heavy`: 100 / 90 / 80%.

## Hệ số sát thương theo vai (từ bản 65)
Công thức của game không đổi và giống Mental Omega: sát thương vũ khí × hệ số đầu đạn lên lớp giáp, giảm dần theo bán kính nổ. Cái cần học là **bảng hệ số**: mỗi đầu đạn một vai, không vũ khí nào giỏi mọi thứ.

| Vai | Lính `none/flak/plate` | Xe `light/medium/heavy` | Nhà `wood/steel/concrete` |
|---|---|---|---|
| Súng trường | 100 / 80 / 60 | 40 / 15 / 12 | 20 / 10 / 10 (cũ 75 / 50 / 25) |
| Đại liên xe, lô cốt | 100 / 80 / 60 | 45 / 22 / 20 (Flak Track, Medved từ bản 100: 40 / 18 / 14) | 20 / 10 / 10 (cũ 75 / 50 / 25) |
| Shotgun PeaceTrooper | 140 / 130 / 120 | 8 / 5 / 5 | 5 / 5 / 5 |
| Pháo tăng | 25 / 25 / 20 | 100 / 90 / 80 | 60 / 35 / 55 |
| Lính chống tăng | 20 / 20 / 20 | 100 / 90 / 80 | 35 / 20 / 18, phòng thủ 70 |
| Flak Trooper bắn đất | 15 / 15 / 10 (cũ 150 / 125 / 100) | 75 / 60 / 50 (cũ 60 / 10 / 10) | 20 / 20 / 10, phòng thủ 40 |
| Tên lửa IFV, Bradley | 50 / 45 / 30 (cũ 100) | 60 / 45 / 30 | 40 / 20 / 10, máy bay 80 |
| Tesla | 115 / 105 / 100 | 85 / 95 / 105: xe càng nặng càng đau | 30 / 30 / 25 (cũ 50) |
| Pháo Abrams | 0 | 75 / 95 / 100 | 85 / 75 / 65 |
| Mirage | 40 / 35 / 30 (cũ 100) | 100 / 100 / 100 | 20 / 15 / 12 |
| Prism Tank | 100 / 95 / 90 | 40 / 30 / 25 (cũ 75 / 50 / 50) | 200 / 200 / 190 |
| Grand Cannon (bản 150) | 35 / 35 / 30 (cũ 40 / 40 / 35) | 110 / 105 / 60 (cũ 75) | 15 / 15 / 15 (cũ 20) |

Khác MO có chủ ý: Robot Tank vẫn chống xe; Mortarman phá nhà và lính; Estoc chỉ săn xe; Krechet bắn được cả xe lẫn nhà.

## Thang sát thương (bản 99, đối chiếu Mental Omega)
Đo cùng một công thức cho cả hai bên: sát thương mỗi giây (dps) khi mọi phát đều trúng. Bảng của mod in ra bằng `tools/damage_ladder.py`.

1. **Xe tăng Tier 1 cùng một bậc.** Bắn giáp vừa: MO 16 đến 22 (riêng Qilin 27), mod 17 đến 20. Khác nhau ở nhịp, máu, giá và khả năng riêng, không ở sát thương.
2. **Bậc cao trả tiền cho tầm, giáp và khả năng, không phải sát thương.** Xe 1500 đến 1600$ của MO chỉ hơn xe tăng thường 1,1 đến 1,5 lần; riêng Apocalypse 2000$ hơn khoảng 2 lần. Tính trên 1000$ (giáp vừa), bậc cao thua Tier 1: MO 15 đến 18 so với 23 đến 31, mod 15 đến 21 so với 22 đến 24.
3. **Chỉ xe chuyên săn xe mới vượt thang** (Mirage 30, Estoc 28), đổi lại bắn lính và nhà rất kém.
4. **Tầm xa thì dps thấp.** Pháo MO tầm 14 đến 15 chỉ 5 đến 14 lên giáp vừa.
5. **Một đơn vị giỏi một việc, khá một việc, còn lại kém.** Trực thăng MO giỏi bắn lính thì bắn xe chỉ 12 đến 17; loại săn xe thì phá nhà yếu.
6. **Lên cấp nhân đều:** cựu binh bền x1,4, tinh nhuệ thêm sát thương x1,4 (`VETERANCY.md`).

| Đã sửa ở bản 99 | Trước | Sau | Vì sao |
|---|---|---|---|
| Apache, tên lửa | 2 x 70; giáp vừa 36, nhà 27, phòng thủ 30 | 2 x 48; 24, 8, 8 | giỏi cả lính, xe lẫn nhà; Wolfhound của MO đắt hơn mà chỉ 28, 14, 6 |
| Mirage Tank | 115 mỗi 70: 25 | 115 mỗi 58: 30 | bằng Mirage của MO, cùng giá 1000 |
| Robot Tank (Laser) | 80: giáp vừa 24 | 72: 22 | xe 600$ vượt quá xa Bulldog 700$ (19); vẫn hơn bản pháo 26% |

### Bộ binh và súng chống lính (bản 100)
Lính rẻ hơn thì đông hơn, nên giá lính, súng máy trên xe và lô cốt được sửa cùng lúc.

| Bộ binh | Giá cũ → mới | Máu cũ → mới | MO |
|---|---|---|---|
| Conscript | 100 → 60 → 80 (bản 153, chủ mod chọn đắt hơn MO) | 125 | 60 |
| GI | 200 → 120 | 125 → 135 | 120 |
| US Ranger | 225 → 140 | 140 → 145 | không có |
| Flak Trooper | 300 → 150 | 125 → 145 | 150 |
| Initiate | 200 → 150 | 125 → 150 | 150 |
| Guardian GI | 400 → 250 | 150 → 170 | 250 |
| Tank Hunter | 400 → 300, bắn chậm hơn 15% | 150 → 165 | Archer 200, yếu và ngắn hơn |
| Combat Medic | 450 → 300 | 130 | 300 |
| Engineer | 500 → 300 | 90 | 300 |
| Chó | 200 → 100 | 100 → 75 | 100 |
| Rocketeer, Tesla Trooper gốc (`SHK`) | 600, 500 → 450 | 135, 270 | 450 |
| Prism Trooper | 600 → 450 | 155 | Siege Cadre 450 |
| Crazy Ivan | 600 → 500 | như cũ | 500 |
| SEAL | 1000 → 600, súng 125 / 10 → 50 / 12 | 170 | 600 |
| Spy, Chrono Legionnaire | 1000, 1500 → 800, 1250 | 140, 210 | 800, 1250 |

| Bắn lính thường, dps | Cũ → mới | MO |
|---|---|---|
| Humvee | 17 → 20 (rẻ hơn MO 100$) | 25 |
| Flak Track / Medved | 16 / 19 → 23 / 26 | 25 / 25 |
| Gattling Tank | 42 → 54 | 58 |
| Pillbox (500 → 400$) | 23 → 32 | 32 |
| Sentry Gun (500 → 400$) | 27 → 40 | 50 |
| GI hạ súng | 20 → 15 | 15 |
| Initiate trong nhà | 54 → 20 | 19 |

Lên xe tăng thì các súng này gần như không đổi. Giữ nguyên giá: Flame Trooper, Firebrand, Volt Trooper, PeaceTrooper, Bombardier, Mortarman, Desolator, Liquidator, Brute, Virus, Yuri, anh hùng. Tốc độ chạy cũng giữ (mod 4, MO 6), vì đổi tốc độ phải chỉnh lại nhịp bước chân.

## Máu và giá
| Đơn vị | Máu cũ → mới | Giá |
|---|---|---|
| Rhino / Bulldog / Grizzly / Lasher | 400 / 350 / 300 / 300 → 460 / 430 / 430 / 400 | như cũ |
| Estoc (thay Arbalest) | 400 → 460 | như cũ |
| Apocalypse | 800 → 1000 | 1750 → 2000 |
| Abrams | 650 → 540 (560 từ bản 152) | như cũ |
| Tesla Groza | 300 → 510 | 1200 → 1500 |
| Mirage Tank | 200 → 420 | như cũ |
| Prism Tank | 150 → 310 | 1200 → 1400 |
| V3 | 150 → 340 | 800 → 1200 |
| Magnetron | 150 → 420 | 1000 → 1300 |
| Flak Track / Medved | 180 / 240 → 310 / 380 | 500 / 600 → 550 / 650 |
| IFV / Bradley / Humvee | 200 / 200 / 170 → 260 / 270 / 230 | như cũ |
| Radar Truck (bản 97) | 240, giáp nhẹ | 600 |
| Robot Tank | 180 → 310 | như cũ |
| Skyhammer / Linebacker | 340 / 380 → 360 / 400 | như cũ |
| Battle Fortress / MCV | 600 / 1000 → 1150 / 2000 | như cũ |
| War Miner / Chrono Miner | 1000 → 1200 / 1100 (bản 79) | như cũ |
| Tesla Trooper / Brute / Desolator | 130 / 200 / 150 → 250 / 290 / 190 | như cũ |
| Pillbox, Sentry Gun | 400 → 550 | như cũ |
| Tesla Coil, Prism Tower | 600 → 900 | như cũ |
| Grand Cannon | 900 → 1700 → 1650 (bản 150) | như cũ |

Abrams giảm máu vì trước đây vừa trâu nhất vừa xa nhất; nay tầm 7,5, mỗi phát vẫn đau nhất bậc.

## Công trình, hải quân, siêu vũ khí (từ bản 66)
MO có hơn 20 lớp giáp nhà, nhưng với vũ khí thường chúng cho kết quả y hệt `wood` / `steel` / `concrete`. Chỉ bom và siêu vũ khí phân biệt, nên mod chỉ cần `dock` và `super`; phần còn lại nằm ở máu.

| Công trình | Máu cũ → mới |
|---|---|
| Construction Yard | 1400 → 2500 |
| Battle Lab | 850 → 1500 |
| AFC HQ, sân bay | 600 → 1300 |
| Airbase (Xô Viết) | 1100, công trình mới |
| War Factory, Radar | 1000 → 1200 |
| Barracks | 500 → 900 |
| Nhà máy lọc quặng | 1000, đổi sang bê tông |
| Xưởng tàu | 1500 → 2000 |
| Công trình siêu vũ khí | 750 đến 1000 → 1150 đến 1350 |
| Lò phản ứng hạt nhân | 1000 → 1400 |

- **Bom hạt nhân** lan tới rìa vẫn còn 20% (cũ 2%), tâm nổ 600 (cũ 1000). **Lightning Storm** lan 2,6 ô, đánh được bê tông 25% (cũ 2%). **Psychic Dominator** lan 9 ô.
- **Iron Curtain** 600 khung hình (cũ 750), hồi 6,5 phút (cũ 5). **Force Shield** 450 (cũ 500), mất điện 450 (cũ 1000), hồi 6 phút.
- **Hải quân:** Destroyer 2 phát 48 mỗi 80 khung hình (bản 132, xem `ALLIED_NAVY.md`), tàu ngầm bắn 2 ngư lôi 55 mỗi 100 khung hình, Aegis 42 (cũ 100). Tàu vận tải 300 → 900 máu.
- **Tên lửa tầm xa:** V3 250 (cũ 200) và 120% lên thép, tên lửa tàu ngầm Boomer 300 (cũ 200), Dreadnought tinh nhuệ 400 (cũ 600).
- **Tự hồi máu** như MO: MCV, Abrams, Battle Fortress, Groza, Krechet, tàu lớn, mọi máy bay.
- **Cán:** PeaceTrooper không bị cán, Desolator bị cán khi chưa triển khai. Apocalypse, Robot Tank, Magnetron, Mastermind và tàu vận tải không bị Battle Fortress cán.
- **Khác:** Crazy Ivan 420 lan 2 ô, Mastermind quá tải nhẹ hơn, sát thương khi rơi nhân 0,1 (cũ 1,0), nhà và xe bốc khói từ 67% máu (cũ 50%), cầu 2500 máu, đĩa bay hút 20 mỗi 25 khung hình.

## Tầm bắn
Xe tăng thường 6 ô, Estoc 6,75, Tesla Groza 6,5 (cũ 4), Abrams và Apocalypse 7,5. GI, Conscript, Tesla Trooper 5 (cũ 4 và 3). Tesla Coil 8, Prism Trooper 9 để vẫn đứng ngoài tầm Tesla Coil.

## Nhịp giao tranh hiện tại
Số giây để vũ khí ở hàng hạ mục tiêu ở cột, một chọi một, trúng hết. Tính trên giấy bằng `tools/ttk_table.py`.

| | Rhino | Abrams | Apocalypse | Flak Track | IFV | Prism Tank | V3 | War Miner | GI | Tesla Trooper | Tesla Coil |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rhino | 25 | 32 | 60 | 15 | 13 | 15 | 18 | 64 | 26 | 65 | 124 |
| Bulldog | 27 | 36 | 67 | 17 | 14 | 17 | 20 | 72 | - | - | 138 |
| Abrams | 16 | 18 | 33 | 14 | 12 | 14 | 12 | 42 | - | - | 40 |
| Apocalypse | 11 | 14 | 26 | 10 | 8 | 10 | 8 | 29 | 7 | 16 | 22 |
| Tesla Groza | 20 | 21 | 40 | 15 | 13 | 15 | 15 | 53 | 5 | 11 | 125 |
| Flak Track | 95 | 143 | 265 | 29 | 24 | 29 | 70 | 247 | 6 | 14 | 222 |
| Tank Hunter | 27 | 36 | 67 | 18 | 15 | 18 | 20 | 72 | 51 | 102 | 79 |
| GI | 273 | 400 | 741 | 69 | 58 | 69 | 201 | 711 | 15 | 40 | 800 |

## Nhịp xây và AI
- Mọi thứ xây nhanh gần gấp đôi: `BuildSpeed` 0,7 → 0,6 và `BuildTime` 1,0 → 0,6. Thu nhập từ quặng không đổi, nên tiền là thứ giới hạn. Thấy nhanh quá thì chỉnh `BuildTime` ở `[Easy]`, `[Normal]`, `[Difficult]`.
- **AI không còn ăn gian máu.** Bản gốc cộng hoặc trừ 20% giáp và tốc độ bắn của AI theo độ khó; người chơi luôn nhận `[Normal]` (đọc từ `gamemd.exe`). Nay cả ba mức bằng nhau, độ khó nằm ở tiền và nhịp tấn công.
- AI lập đội mỗi 200 / 1250 / 2500 khung hình (khó / vừa / dễ), trước là 2000 / 2500 / 3500. AI mức khó có thêm nhiều tiền ảo (`AIVirtualPurifiers` 25, cũ 4).
