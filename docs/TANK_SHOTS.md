# Pháo tăng không ra đạn tròn

Theo cách của Mental Omega: không thấy viên đạn bay, chỉ có chớp lửa ở miệng nòng rồi nổ ở mục tiêu. MO chỉ được dùng để xem cách cài; tên, hình và mã dựng hình là của mình.

## Cách hoạt động
- Đạn `TankShot` vẫn bay thật nhưng hình trong suốt (`tkshell.shp`), tốc độ 100, bám mục tiêu (`ROT=50`). Từ lúc bắn tới lúc trúng chỉ vài khung hình.
- Tường vẫn chặn được đạn. Đạn vẫn bay qua công trình như game gốc.
- **Khác với trước:** đạn cũ bay vòng cung và có thể trượt mục tiêu đang chạy. Đạn mới bám theo nên gần như luôn trúng. Xe nhẹ chạy nhanh (Humvee, IFV) vì thế dễ mất máu hơn.

## Vũ khí đã đổi
| Cỡ lửa | Xe |
|---|---|
| Nhỏ (`TKFS`) | Robot Tank, War Miner tinh nhuệ |
| Vừa (`TKFM`) | Bulldog, Grizzly, Lasher |
| Lớn (`TKFH`) | M1 Abrams, Arbalest, Rhino (dùng tên `SVKH`); các xe cỡ vừa khi lên tinh nhuệ |
| Rất lớn (`TKFX`) | Abrams, Arbalest, Rhino (`SVKX`) khi lên tinh nhuệ |
| Riêng (`SVAF`, `SVAX`) | Apocalypse thường và tinh nhuệ, to nhất; xem `docs/SOVIET.md` |

- Flak bắn đất (Flak Track, Flak Trooper) cũng ẩn viên đạn tròn; độ tản mát và tốc độ giữ nguyên.
- Còn thấy đạn: Mortarman, tàu khu trục, Grand Cannon và pháo tầm xa khác, vì đạn cầu vồng cần nhìn thấy để né. Tên lửa: xem `docs/MISSILES.md`.
- Sát thương, tầm bắn, tốc độ bắn không đổi.

## Lửa đầu nòng
- 8 hướng x 4 cỡ, 13 khung, tạo bằng `python3 tools/make_muzzle.py assets/fx`.
- **Tỷ lệ (bản 61):** đo từ Mental Omega, lửa pháo xe tăng dài 22 đến 24 điểm ảnh tính từ miệng nòng, rộng chừng 11, kể cả xe hạng nặng; cỡ tinh nhuệ khoảng 27. Bản cũ của mod dài 30 đến 72, rộng tới 54, nên lấn cả thân xe.

| Bộ | Dài cũ | Dài mới | So với thân xe |
|---|---|---|---|
| `TKFS` | 30 (dùng chung `TKFM`) | 16 | gần 1/2 Robot Tank (xe rất nhỏ) |
| `TKFM` | 30 | 22 | khoảng 2/5 Bulldog |
| `TKFH` | 44 | 28 | khoảng 2/5 Rhino, Abrams |
| `TKFX` | 52 | 32 | tinh nhuệ |
| `SVAF` | 60 | 30 | gần 1/3 Apocalypse |
| `SVAX` | 72 | 38 | tinh nhuệ |

- Chớp ở cuộn Tesla của Groza (`SVGZM`) từ 44 còn khoảng 25 điểm ảnh (MO khoảng 16). Chớp tên lửa, cối, Chrono Tank, Prism Tank và súng máy đo ra đã ngang cỡ MO nên giữ nguyên.
- Trong `Anim=` phải ghi đủ 8 tên theo thứ tự `N, NE, E, SE, S, SW, W, NW`. `N` là thẳng lên màn hình, rồi theo chiều kim đồng hồ. Phobos dùng cùng thứ tự này (`BulletExt::SimulatedFiringAnim`).
- Xe tăng mới: ghi `Projectile=TankShot`, `Speed=100` và một trong bốn bộ lửa. `tests/test_tank_shots.py` kiểm tra.
- Chưa thử trong game.
