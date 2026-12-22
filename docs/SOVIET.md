# Liên Xô

## Apocalypse Tank (ID `APOC`): model V9
- Chỉ thay hình: `[APOC] Image=SVAPX`. Giá, máu, vũ khí, tốc độ giữ nguyên bản gốc. Mọi phe có Apocalypse đều dùng model này.
- File: 4 file `svapx*` trong `assets/soviet/`. Tổng 24.338 voxel (thân và xích 16.802, tháp 7.536).
- Cameo vẫn là cameo gốc (`MTNKICON`, `MTNKUICO`) vì gói V9 không kèm cameo.
- Điểm bắn đo từ voxel V9 (1 voxel khoảng 6,03 đơn vị FLH):
  - Pháo đôi: `366,66,184`.
  - Tên lửa Mammoth Tusk: `-12,66,267`.
  - Bộ số của V7 (`339,53,135`) không hợp vì nòng V9 cao và xa hơn.
- Chưa thử trong game. Cần xem: bắn 8 hướng cả thường và Elite, tên lửa bắn máy bay, xe đứng sát nhau, đi qua cầu, FPS khi đông.
- Khôi phục xe gốc: xóa `[APOC] Image=SVAPX` trong `mod/rulesmod.ini`.

### Làm dịu màu (`tools/calm_units.py`)
- Apocalypse V9: chỉ dịu đinh tán và chấm sáng, giữ quạt máy, nòng và phù hiệu.
- Chỉ đổi màu và hướng sáng, hình khối và điểm bắn giữ nguyên. File trước khi đổi nằm ở commit `561e79f`. Chưa thử trong game.
