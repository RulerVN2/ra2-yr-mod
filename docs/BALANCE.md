# Cân bằng: súng trường không còn hạ được xe tăng

> Từ bản 100 giá, máu bộ binh và súng trong nhà cũng đổi, xem "Bộ binh và súng chống lính" ở `ARMOR.md`.
> Từ bản 64 máu, giáp và tầm bắn đã đổi, số mới ở `ARMOR.md`. Bảng dưới ghi lại lúc tách đầu đạn súng trường.

Trong game gốc, GI hạ súng (deploy) và lính trong nhà bắn hỏng xe tăng rất nhanh. Mod tách súng của lính sang đầu đạn riêng, giảm sát thương lên xe. Hướng cân bằng tham khảo Mental Omega, con số là của mình.

## Trước và sau
Số giây để **10 lính** (chưa lên cấp trừ khi ghi rõ, bắn liên tục, mọi phát đều trúng) hạ mục tiêu. Tính từ INI, chưa đo trong game. Lính trong nhà tính cả hệ số 1,2 sát thương và 1,2 tốc độ bắn.

| Lính | Rhino (400 máu) trước → sau | War Miner (1000 máu) trước → sau | Humvee (170 máu) trước → sau |
|---|---|---|---|
| GI đứng | 14 → 30 | 36 → 59 | 3,0 → 3,8 |
| GI hạ súng | **4 → 20** | 10 → 40 | 1,1 → 2,7 |
| GI trong nhà | 3,7 → 9 | 9 → 19 | 0,8 → 1,3 |
| Conscript | 18 → 37 | 44 → 74 | 3,8 → 4,7 |
| Conscript trong nhà | 7 → 19 | 19 → 39 | 1,6 → 2,6 |
| Initiate | 6 → 16 | 16 → 33 | 1,4 → 1,7 |
| Initiate trong nhà | 1,8 → 7 | 4,4 → 14 | 0,4 → 0,7 |
| US Ranger | 10 → 20 | 24 → 40 | 2,0 → 2,5 |
| PeaceTrooper | 6 → 16 | 12 → 23 | 1,6 → 1,6 |
| Rocketeer | 8 → 11 | 20 → 27 | 2,3 → 2,7 |
| Rocketeer tinh nhuệ | 3,2 → 4,3 | 8 → 11 | 0,9 → 1,1 |

Để so sánh: 10 Tank Hunter hạ Rhino trong 2 giây, 10 Guardian GI hạ súng trong 2,7 giây (không đổi). Guardian GI đổi vũ khí ở bản 120, xem `EUROPE.md`.

## Không đổi
- Sát thương lên bộ binh, công trình; tầm bắn, tốc độ bắn, giá, máu.
- Lô cốt, Sentry Gun, Gatling, trực thăng: vẫn dùng `SA`/`SSA` gốc.
- Lính chống tăng: Tank Hunter, Guardian GI, Tesla Trooper, Boris, Tanya, SEAL.

## Cách cài
| Đầu đạn | Vũ khí | Giáp nhẹ / vừa / nặng |
|---|---|---|
| `RifleWH` | GI đứng, Conscript, Ranger, IFV và Bradley chở lính súng máy | 40 / 15 / 12% |
| `RifleDepWH` | GI hạ súng | 25 / 10 / 8% |
| `RifleBldWH` | GI, Conscript trong nhà | 30 / 12 / 10% |
| `SAFlame` | Initiate, IFV chở Initiate | 40 / 12 / 10% |
| `SSABFlame` | Initiate trong nhà | 25 / 8 / 6% |
| `RocketeerWH` | Rocketeer (chỉ giảm nhẹ) | 50 / 30 / 30% |
| `PTBuck` | PeaceTrooper | 25 / 10 / 6% |

Lính súng trường mới: dùng `Warhead=RifleWH`, không dùng `SA`. Giữ mọi cột trên 2% để lính vẫn tự bắn trả xe. `tests/test_balance.py` kiểm tra.

# Xe tăng chủ lực hai khối (bản 168)

| | Giá | Máu | Sát thương / nhịp / tầm | Mental Omega |
|---|---|---|---|---|
| Bulldog | 700 | 430 → 395 | 67 → 65 / 48 / 6 | 700, 395, 65 / 45 |
| Lancer | 750 | 450 → 430 | 62 / 55 / 6 | Cavalier 750, 450, 60 / 45 |
| Mizuchi | 750 | 420 | 76 → 78 / 57 / 6 | Kappa 750, 420, 60 / 45 |
| Rhino | 900 → 850 | 460 → 480 | 90 → 95 / 65 / 6 | 850, 480, 95 / 65 |
| Jaguar | 700 | 360 → 380 | 60 → 66 / 48 / 5,75 → 6 | 750, 435, 85 / 65 |
| Bogatyr | 900 → 850 | 440 → 470 | 85 → 88 / 60 / 6 (nòng phụ 64 → 66) | Qilin 900, 510, 2 x 65 / 65 |

Bản tinh nhuệ tăng cùng tỉ lệ. Đo trong game thật (Wine): 5 đến 11 xe mỗi bên, tiền ngang nhau, đất trống, không ai điều khiển, mỗi cặp đánh cả hai chiều. Số là phần quân còn lại của Đồng Minh trừ của Xô Viết, trung bình các trận.

| | Rhino | Jaguar | Bogatyr |
|---|---|---|---|
| Bulldog, bản 167 | +78% | +83% | +83% |
| Bulldog, bản 168 | -4% | +14% | -9% |
| Lancer, bản 167 | +75% | +22% | chưa đo |
| Lancer, bản 168 | -3% | -25% | +25% |
| Mizuchi, bản 167 | chưa đo | chưa đo | 0% |
| Mizuchi, bản 168 | +16% | -10% | +7% |

- Mỗi cặp 2 đến 6 trận; một trận có thể lệch tới 50% về bên đi trước, nên sai khác dưới khoảng 20% coi như ngang.
- 7 Apocalypse và 10 Abrams (14000$): Apocalypse còn 2 và 3 xe.
- Số phát cần để hạ được làm tròn lên, nên 10 máu có thể đổi hẳn kết quả: Bogatyr 460 máu chết sau 8 phát Bulldog, 470 máu là 9 phát.

## Bản 173: lính chống tăng cấp 1 vào nhà

Mental Omega cho Guardian GI, Flak Trooper, Archer, Knightframe vào nhà dân (vũ khí riêng `UC...`, tầm 6). Bên mình Flak Trooper đã vào được, nay thêm:

| Lính | Trong nhà: sát thương / nhịp (tinh nhuệ) | Tầm | Đối chiếu MO |
|---|---|---|---|
| Guardian GI | 40 / 50 (40 / 35) | 6 | Guardian GI 40 / 50, tầm 6 |
| Tank Hunter | 54 / 46 (54 / 40) | 6 (ngoài trời 7) | Guardian GI |
| Crossbowman | 50 / 55 (60 / 50) | 6 | Archer 54 / 65, tầm 6 |

Giống MO, vũ khí trong nhà không bắn được máy bay. Đầu đạn giữ như ngoài trời nên vẫn yếu trước bộ binh.
