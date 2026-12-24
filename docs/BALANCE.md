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
