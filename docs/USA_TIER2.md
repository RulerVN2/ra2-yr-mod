# America: Tier 2

## Apache (ID `USAPCH`): model V2, cách bay V3
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Air Force Command của America (ID `AMRADR`) |
| Giá / máu / giáp | 1.350 / 310 / light |
| Vũ khí 1 | Súng máy, 4 viên một loạt, chỉ bắn bộ binh |
| Vũ khí 2 | 2 tên lửa từ hai cánh, bắn xe và công trình |
| Phòng không | Không có |

- Nguồn: gói `USA_Apache_V3`. Chỉ hai giá trị khác gói gốc:
  - `Prerequisite=GAWEAP` thành `GAWEAP,AMRADR`.
  - `JumpjetClimb=22` thành `6`, bằng Kirov, để bay lên từ từ.
- War Factory mở mái là cơ chế có sẵn cho xe dùng locomotor jumpjet (Kirov, Nighthawk). Apache dùng cùng locomotor nên không cần sửa công trình.
- Chiếm Air Force Command của phe Đồng Minh khác (ID `GAAIRC`) không mở khóa Apache.
- File: 5 file trong `assets/usa_t2/`. Model 10.479 voxel, cánh quạt quay 12 khung.
- Cần Phobos (`CanTarget`, `SecondaryFireFLH.BurstN`).
- Chưa thử trong game. AI chưa biết sản xuất Apache (`aimd.ini` chưa sửa).

### Thay đổi ở V3 (chỉ rules; model, cameo, tên lửa giống V2)
- Bay theo mẫu Warhawk: `JumpjetSpeed` 30 lên 34, `JumpjetHeight` 500 lên 600, thêm `JumpjetAccel=12`, `JumpjetTurnRate=8`, `PitchSpeed=1.1`; `JumpjetCrash` 40 xuống 30.
- Vừa bay vừa bắn: `OpportunityFire`, `MobileFire`, cả 4 vũ khí có `OmniFire=yes` và `OmniFire.TurnToTarget=no` (Phobos). Đạn súng máy có thể lệch hướng nòng khi bay ngang.
- Vì `JumpjetClimb=6` mà độ cao tăng, thời gian lên hết độ cao dài hơn bản trước. Muốn đúng nguyên bản V3 thì đặt `22`.

### Làm dịu màu (`tools/calm_units.py`)
- Apache: sơn trắng đổi sang xám xanh cùng tông quân Mỹ; nền phù hiệu đại bàng đổi sang màu phe.
- Chỉ đổi màu và hướng sáng, hình khối và điểm bắn giữ nguyên. File trước khi đổi nằm ở commit `561e79f`. Chưa thử trong game.

## F-22 Raptor (ID `USF22`, bản laze `USF22L`)
Máy bay chính của Mỹ, thay Harrier (ID `ORCA`). Các nước Đồng minh khác vẫn dùng Harrier, Hàn Quốc vẫn dùng Black Eagle.

| Mục | F-22 | Harrier |
|---|---|---|
| Giá / máu | 1.400 / 170 | 1.200 / 150 |
| Một lượt bay | 2 tên lửa x 105 | 1 tên lửa x 150 |
| Lên xe hạng nặng | 210 | 150 |
| Lên công trình gỗ / thép / bê tông | 126 / 115 / 94 | 150 / 150 / 112 |
| Elite | 3 tên lửa x 140, tầm 8 | 300, tầm 9 |

- Có Laser Tech Center: máy bay tự đổi sang `USF22L`, thêm 2 phao laze trên vai. Bộ binh thì dùng laze (5 phát mỗi lượt, 45 sát thương, lan 1 ô), xe và công trình vẫn dùng tên lửa. Mỗi lượt tốn 1 đạn.
- Ở bản laze, tên lửa để 0% với bộ binh để game tự chọn laze; vì vậy tên lửa không còn gây sát thương lan cho lính.
- Cần Phobos: `Strafing.*`, `FireFLH.BurstN`, `ConvertN`.
- Model: `python3 tools/make_f22.py <normals.json> assets/usa_t2`. Dài 50 đơn vị, sải khoảng 36, vừa ô đỗ. Giọng nói và tiếng động cơ mượn của Harrier.
- Chưa thử trong game. AI chưa biết sản xuất F-22 (`aimd.ini` chưa sửa).
