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

## Battle Lab (ID `NATECH`, hình `NASLAB`)
- Chỉ thay hình và cameo; giá, máu, điện, điều kiện xây giữ nguyên. Mọi nước Soviet dùng chung.
- Dáng: cung điện khoa học tường gạch, cổng chính ở góc trước nhìn thẳng ra màn hình, thân chia ba tầng. Đỉnh là vòm củ hành bằng nan vàng để hở, bên trong có lõi plasma; tia điện nhảy luân phiên sang hai cuộn dây ở hai góc (`ngslab_a`, 16 khung). Khi hư hại: vòm gãy hai nan, mất ngọn sao, đèn tắt, lõi chỉ còn chớp.
- Học từ Mental Omega: tông gạch nâu hồng, nhiều tầng cửa sổ, đai màu phe, đồng vàng. Hình và bố cục tự dựng, không lấy sprite của Mental Omega hay game gốc.

## Flak Cannon (ID `NAFLAK`, hình `NASFLK`, tháp `NASFLT`)
- Bệ gạch thép bốn chân hình chữ thập trong 1 ô, tháp pháo hai khẩu nòng kép và kính ngắm tròn.
- Tháp pháo là ảnh vẽ sẵn 32 hướng (`TurretAnimIsVoxel=no`), không còn là voxel, nên nét và sáng đồng bộ với bệ. Khung 0 nòng chỉ lên trên màn hình, quay ngược chiều kim; bệ và tháp vẽ chung khung nên `TurretAnimX/Y=0`.
- Vũ khí `SVFlakTwin`: bắn lần lượt hai nòng, `Burst=2`, mỗi viên 20 sát thương. Tổng 40 mỗi loạt, bằng bản gốc; tầm và nhịp bắn giữ nguyên. Tách khỏi `FlakWeapon` vì Sea Scorpion vẫn dùng vũ khí đó.
- `PrimaryFireFLH=140,55,220`: 140 và 55 đo từ hình, 220 giữ theo bản gốc. Cần xem trong game chớp lửa có đúng đầu nòng không.

### Dựng lại hai công trình
Dựng bằng `node tools/orbital_uplink/build.js <thư mục tạm> sovlab` (hoặc `flak`), rồi lọc từng file trừ `ngslab_a` bằng `python3 tools/vanilla_grade.py <palette.json> <vào.shp> <ra.shp> --warm`. `soviet.js` là bộ vật liệu chung cho nhà Soviet; `--warm` giữ tông gạch và đồng, nhà Đồng Minh không dùng. Chưa thử trong game.
