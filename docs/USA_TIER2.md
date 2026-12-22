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
