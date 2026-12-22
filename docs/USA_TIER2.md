# America: Tier 2

## Apache (ID `USAPCH`): model V2
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Air Force Command của America (ID `AMRADR`) |
| Giá / máu / giáp | 1.350 / 310 / light |
| Vũ khí 1 | Súng máy, 4 viên một loạt, chỉ bắn bộ binh |
| Vũ khí 2 | 2 tên lửa từ hai cánh, bắn xe và công trình |
| Phòng không | Không có |

- Nguồn: gói `USA_Apache_V2`. Chỉ hai giá trị khác gói gốc:
  - `Prerequisite=GAWEAP` thành `GAWEAP,AMRADR`.
  - `JumpjetClimb=12` thành `6`, bằng Kirov, để bay lên từ từ.
- War Factory mở mái là cơ chế có sẵn cho xe dùng locomotor jumpjet (Kirov, Nighthawk). Apache dùng cùng locomotor nên không cần sửa công trình.
- Chiếm Air Force Command của phe Đồng Minh khác (ID `GAAIRC`) không mở khóa Apache.
- File: 5 file trong `assets/usa_t2/`. Model 10.479 voxel, cánh quạt quay 12 khung.
- Cần Phobos (`CanTarget`, `SecondaryFireFLH.BurstN`).
- Chưa thử trong game. AI chưa biết sản xuất Apache (`aimd.ini` chưa sửa).
