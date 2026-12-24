# Pháo tăng không ra đạn tròn

Theo cách của Mental Omega: không thấy viên đạn bay, chỉ có chớp lửa ở miệng nòng rồi nổ ở mục tiêu. MO chỉ được dùng để xem cách cài; tên, hình và mã dựng hình là của mình.

## Cách hoạt động
- Đạn `TankShot` vẫn bay thật nhưng hình trong suốt (`tkshell.shp`), tốc độ 80, bám mục tiêu (`ROT=50`). Từ lúc bắn tới lúc trúng chỉ vài khung hình.
- Tường vẫn chặn được đạn. Đạn vẫn bay qua công trình như game gốc.
- **Khác với trước:** đạn cũ bay vòng cung và có thể trượt mục tiêu đang chạy. Đạn mới bám theo nên gần như luôn trúng. Xe nhẹ chạy nhanh (Humvee, IFV) vì thế dễ mất máu hơn.

## Vì sao tốc độ 80 (bản 126)
Bản trước chép `Speed=100, Acceleration=40` của MO. Bắn thử trong game thật ở 180 khoảng cách thì có hai dải hẹp (đạn bay 470 đến 482 và 691 đến 704 lepton) mà viên đạn vọt qua mục tiêu: nó nổ cách tâm hơn bán kính 77 lepton của đầu đạn nên sát thương bằng 0. Hai xe đứng yên đúng khoảng cách đó thì bắn mãi không chết. `Speed=80, Acceleration=80` không còn dải nào, thời gian bay gần như cũ (khoảng một giây ở tầm 6 ô).

## Vũ khí đã đổi
| Cỡ lửa | Xe |
|---|---|
| Nhỏ (`TS`) | Robot Tank, War Miner tinh nhuệ (`SVMinerGunE`) |
| Vừa (`TM`) | Bulldog, Lancer, Mizuchi, Battle Fortress, Lasher, Jaguar; phát hai nòng của Bogatyr |
| Lớn (`TH`) | M1 Abrams, Arbalest, Rhino và Bogatyr (dùng tên `KH`); các xe cỡ vừa khi lên tinh nhuệ |
| Rất lớn (`TX`) | Abrams, Arbalest, Rhino, Bogatyr (`KX`) khi lên tinh nhuệ |
| Riêng (`VF`, `VX`) | Apocalypse thường và tinh nhuệ, to nhất; xem `docs/SOVIET.md` |

- Flak bắn đất (Flak Track, Flak Trooper) cũng ẩn viên đạn tròn; độ tản mát và tốc độ giữ nguyên.
- Còn thấy đạn: Mortarman, tàu khu trục, Grand Cannon và pháo tầm xa khác, vì đạn cầu vồng cần nhìn thấy để né. Tên lửa: xem `docs/MISSILES.md`.
- Sát thương, tầm bắn, tốc độ bắn không đổi.

## Lửa đầu nòng
- 32 hướng x 4 cỡ (thêm 2 cỡ của Apocalypse trong `tools/make_apoc_fx.py`), 13 khung, tạo bằng `python3 tools/make_muzzle.py assets/fx`.
- **Tỷ lệ (bản 61):** đo từ Mental Omega, lửa pháo xe tăng dài 22 đến 24 điểm ảnh tính từ miệng nòng, rộng chừng 11, kể cả xe hạng nặng; cỡ tinh nhuệ khoảng 27. Bản cũ của mod dài 30 đến 72, rộng tới 54, nên lấn cả thân xe.

| Bộ | Dài cũ | Dài mới | So với thân xe |
|---|---|---|---|
| `TS` | 30 (dùng chung `TM`) | 16 | gần 1/2 Robot Tank (xe rất nhỏ) |
| `TM` | 30 | 22 | khoảng 2/5 Bulldog |
| `TH` | 44 | 28 | khoảng 2/5 Rhino, Abrams |
| `TX` | 52 | 32 | tinh nhuệ |
| `VF` | 60 | 30 | gần 1/3 Apocalypse |
| `VX` | 72 | 38 | tinh nhuệ |

- Chớp ở cuộn Tesla của Groza (`SVGZM`) từ 44 còn khoảng 25 điểm ảnh (MO khoảng 16). Chớp tên lửa, cối, Chrono Tank, Prism Tank và súng máy đo ra đã ngang cỡ MO nên giữ nguyên.
- **32 hướng (bản 62):** tháp pháo quay được 32 góc, nếu chỉ có 8 ảnh lửa thì lửa lệch nòng tới 22 độ. Ares chọn ảnh theo góc thật của tháp khi `Anim=` có 8, 16 hoặc 32 tên (hook `TechnoClass_Fire_Facings`); Mental Omega dùng 32 tên cho `AthenaStrike`, còn pháo tăng của họ vẫn 8.
- Trong `Anim=` ghi đủ 32 tên từ `00` tới `31`. `00` là thẳng lên màn hình, mỗi số sau quay 11,25 độ theo chiều kim đồng hồ. Tên giữ 4 ký tự để dòng không quá dài.
- **Mép nòng:** đo 8 góc của MO, khi nòng quay lên hoặc ngang thì lửa bắt đầu đúng mép nòng, quay xuống thì trùm lên miệng nòng 2 đến 3 điểm ảnh. Bản 62 làm theo, trước đó lửa lùi tới gần 5 điểm ảnh.
- Xe tăng mới: ghi `Projectile=TankShot`, `Speed=80` và một trong bốn bộ lửa. `tests/test_tank_shots.py` kiểm tra.
- Đã thử trong game thật từ bản 125.
