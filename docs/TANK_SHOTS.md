# Pháo tăng không ra đạn tròn

Theo cách của Mental Omega: không thấy viên đạn bay, chỉ có chớp lửa ở miệng nòng rồi nổ ở mục tiêu. MO chỉ được dùng để xem cách cài; tên, hình và mã dựng hình là của mình.

## Cách hoạt động
- Đạn `TankShot` vẫn bay thật nhưng hình trong suốt (`tkshell.shp`), tốc độ 100, bám mục tiêu (`ROT=50`). Từ lúc bắn tới lúc trúng chỉ vài khung hình.
- Tường vẫn chặn được đạn. Đạn vẫn bay qua công trình như game gốc.
- **Khác với trước:** đạn cũ bay vòng cung và có thể trượt mục tiêu đang chạy. Đạn mới bám theo nên gần như luôn trúng. Xe nhẹ chạy nhanh (Humvee, IFV) vì thế dễ mất máu hơn.

## Vũ khí đã đổi
| Cỡ lửa | Xe |
|---|---|
| Vừa (`TKFM`) | Bulldog, Grizzly, Lasher, Robot Tank, War Miner tinh nhuệ |
| Lớn (`TKFH`) | M1 Abrams, Arbalest, Rhino (dùng tên `SVKH`); các xe cỡ vừa khi lên tinh nhuệ |
| Rất lớn (`TKFX`) | Abrams, Arbalest, Rhino (`SVKX`) khi lên tinh nhuệ |
| Riêng (`SVAF`, `SVAX`) | Apocalypse thường và tinh nhuệ, to nhất; xem `docs/SOVIET.md` |

- Flak bắn đất (Flak Track, Flak Trooper) cũng ẩn viên đạn tròn; độ tản mát và tốc độ giữ nguyên.
- Còn thấy đạn: Mortarman, tàu khu trục, Grand Cannon và pháo tầm xa khác, vì đạn cầu vồng cần nhìn thấy để né. Tên lửa: xem `docs/MISSILES.md`.
- Sát thương, tầm bắn, tốc độ bắn không đổi.

## Lửa đầu nòng
- 8 hướng x 3 cỡ, 13 khung, tạo bằng `python3 tools/make_muzzle.py assets/fx`.
- Trong `Anim=` phải ghi đủ 8 tên theo thứ tự `N, NE, E, SE, S, SW, W, NW`. `N` là thẳng lên màn hình, rồi theo chiều kim đồng hồ. Phobos dùng cùng thứ tự này (`BulletExt::SimulatedFiringAnim`).
- Xe tăng mới: ghi `Projectile=TankShot`, `Speed=100` và một trong ba bộ lửa. `tests/test_tank_shots.py` kiểm tra.
- Chưa thử trong game.
