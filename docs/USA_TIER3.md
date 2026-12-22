# America: Tier 3

## M1 Abrams V2 (ID `USM1`)
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Allied Battle Lab |
| Giá / máu / giáp / tốc độ | 1.600 / 650 / heavy / 6 |
| Vũ khí 1 | Pháo 120 mm: 120 sát thương, ROF 60, tầm 7, bắn xe và công trình |
| Vũ khí 2 | Hai súng máy trên nóc: 4 viên x 15, tầm 6, chỉ bắn bộ binh |
| Phòng không | Không có |

- Nguồn: gói `USA_M1_Abrams_V2`, giữ nguyên thông số. Không dùng `USA_Full` của gói vì trong đó còn sprite bộ binh cũ.
- Model 16.668 voxel (bản laser 16.888). Điểm bắn trong gói lệch voxel đo được không quá 10 đơn vị (dưới 2 voxel).
- **Bản laser (ID `USM1L`):** thay súng máy bằng hai tia đỏ, 2 x 45 sát thương, tầm 6,5. Không mua được trực tiếp; đang ngủ cho tới khi có trạm nghiên cứu.
- Khi dựng trạm nghiên cứu (ID gợi ý `USLRLAB`): thêm `SuperWeapon=M1LaserUpgrade` vào mục của trạm. Mất trạm thì xe đã nâng cấp vẫn giữ laser, xe mới chỉ có súng máy.
- Cần Ares và Phobos (`CanTarget`, `Convert.From/To` trên superweapon).
- Cân bằng cần để ý: tầm 7 và tốc độ 6 hơn Apocalypse (5,75 và 4), nên Abrams có thể vừa lùi vừa bắn.
- Chưa thử trong game. AI chưa biết sản xuất (`aimd.ini` chưa sửa).
