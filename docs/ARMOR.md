# Giáp, máu và nhịp giao tranh (từ bản 64)

Lấy cách làm của Mental Omega làm chuẩn: chia lớp giáp cho rõ nghĩa, rồi đặt máu sao cho **thời gian hạ gục** ngang họ. Số máu không chép thẳng, vì sát thương hai bên khác nhau. Khi file khác trong `docs/` ghi số cũ thì lấy bảng ở đây.

## Vì sao đổi
Bản gốc xếp gần như mọi xe bọc thép vào `heavy`, từ Flak Track tới Apocalypse. Giáp vì thế không phân biệt được gì, chỉ còn máu. Mental Omega tách ba bậc và cho pháo tăng yếu dần khi giáp nặng lên.

## Lớp giáp
| Lớp | Dùng cho |
|---|---|
| `none` | dân, kỹ sư, chó, Crazy Ivan, Yuri |
| `flak` | lính thường: GI, Conscript, Guardian GI, Ranger, Flak Trooper, Initiate, Tank Hunter |
| `plate` | lính giáp nặng: Tesla Trooper, Desolator, Brute, PeaceTrooper, Prism Trooper |
| `light` | xe nhẹ và hỗ trợ: Flak Track, IFV, Bradley, Humvee, Robot Tank, Prism Tank, Gattling Tank |
| `medium` | xe tăng thường, pháo tự hành, xe đào quặng, Medved, Chrono Tank |
| `heavy` | Apocalypse, Abrams, Battle Fortress, Mastermind, MCV |

Lớp con (Ares `[ArmorTypes]`) chép số từ lớp gốc, chỉ khác ở đầu đạn có ghi `Versus.<lớp>`:

| Lớp con | Gốc | Khác ở đâu |
|---|---|---|
| `jetpack` | `flak` | Rocketeer: tên lửa Guardian GI trúng 75% thay vì 20% |
| `insulated` | `heavy` | Tesla Groza cách điện: vũ khí Tesla chỉ còn 45 đến 55% |
| `defense` | `steel` | công trình phòng thủ: lính chống tăng phá được (50%), nhà thường thì không |
| `aircraft`, `airship` | `light`, `medium` | máy bay, Kirov: tách khỏi xe để sau này chỉnh riêng |
| `ship`, `boat` | `heavy`, `light` | tàu: giữ như bản gốc dù pháo tăng đã đổi |

Pháo tăng lên `light` / `medium` / `heavy`: 100 / 90 / 80%.

## Máu và giá
| Đơn vị | Máu cũ → mới | Giá |
|---|---|---|
| Rhino / Bulldog / Grizzly / Lasher | 400 / 350 / 300 / 300 → 460 / 430 / 430 / 400 | như cũ |
| Arbalest | 400 → 480 | như cũ |
| Apocalypse | 800 → 1000 | 1750 → 2000 |
| Abrams | 650 → 540 | như cũ |
| Tesla Groza | 300 → 510 | 1200 → 1500 |
| Mirage Tank | 200 → 420 | như cũ |
| Prism Tank | 150 → 310 | 1200 → 1400 |
| V3 | 150 → 340 | 800 → 1200 |
| Magnetron | 150 → 420 | 1000 → 1300 |
| Flak Track / Medved | 180 / 240 → 310 / 380 | 500 / 600 → 550 / 650 |
| IFV / Bradley / Humvee | 200 / 200 / 170 → 260 / 270 / 230 | như cũ |
| Robot Tank | 180 → 310 | như cũ |
| Skyhammer / Linebacker | 340 / 380 → 360 / 400 | như cũ |
| Battle Fortress / MCV | 600 / 1000 → 1150 / 2000 | như cũ |
| War Miner / Chrono Miner | 1000 → 1150 / 1050 | như cũ |
| Tesla Trooper / Brute / Desolator | 130 / 200 / 150 → 190 / 260 / 190 | như cũ |
| Pillbox, Sentry Gun | 400 → 550 | như cũ |
| Tesla Coil, Prism Tower | 600 → 900 | như cũ |
| Grand Cannon | 900 → 1700 | như cũ |

Abrams giảm máu vì trước đây vừa trâu nhất vừa xa nhất; nay tầm 7,5, mỗi phát vẫn đau nhất bậc.

## Tầm bắn
Xe tăng thường 6 ô, Arbalest 6,5, Tesla Groza 6,5 (cũ 4), Abrams và Apocalypse 7,5. GI, Conscript, Tesla Trooper 5 (cũ 4 và 3). Tesla Coil 8, Prism Trooper 9 để vẫn đứng ngoài tầm Tesla Coil.

## Nhịp giao tranh hiện tại
Số giây để vũ khí ở hàng hạ mục tiêu ở cột, một chọi một, trúng hết. Tính trên giấy bằng `tools/ttk_table.py`.

| | Rhino | Abrams | Apocalypse | Flak Track | IFV | Prism Tank | V3 | War Miner | GI | Tesla Trooper | Tesla Coil |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rhino | 25 | 32 | 60 | 15 | 13 | 15 | 18 | 62 | 24 | 46 | 124 |
| Bulldog | 27 | 36 | 67 | 17 | 14 | 17 | 20 | 69 | - | - | 138 |
| Abrams | 15 | 19 | 35 | 11 | 10 | 11 | 11 | 38 | - | - | 40 |
| Apocalypse | 11 | 14 | 26 | 10 | 8 | 10 | 8 | 28 | 12 | 18 | 22 |
| Tesla Groza | 19 | 22 | 42 | 15 | 13 | 15 | 14 | 48 | 5 | 8 | 75 |
| Flak Track | 82 | 144 | 267 | 28 | 23 | 28 | 60 | 204 | 7 | 13 | 240 |
| Tank Hunter | 24 | 31 | 58 | 15 | 13 | 15 | 18 | 60 | 51 | 78 | 89 |
| GI | 273 | 400 | 741 | 69 | 58 | 69 | 201 | 681 | 14 | 21 | 160 |

## Nhịp xây và AI
- Mọi thứ xây nhanh gần gấp đôi: `BuildSpeed` 0,7 → 0,6 và `BuildTime` 1,0 → 0,6. Thu nhập từ quặng không đổi, nên tiền là thứ giới hạn. Thấy nhanh quá thì chỉnh `BuildTime` ở `[Easy]`, `[Normal]`, `[Difficult]`.
- **AI không còn ăn gian máu.** Bản gốc cộng hoặc trừ 20% giáp và tốc độ bắn của AI theo độ khó; người chơi luôn nhận `[Normal]` (đọc từ `gamemd.exe`). Nay cả ba mức bằng nhau, độ khó nằm ở tiền và nhịp tấn công.
- AI lập đội mỗi 200 / 1250 / 2500 khung hình (khó / vừa / dễ), trước là 2000 / 2500 / 3500. AI mức khó có thêm nhiều tiền ảo (`AIVirtualPurifiers` 25, cũ 4).
