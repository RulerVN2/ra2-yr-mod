# Công trình phe Đồng minh

## Air Force Command HQ (hình `GAAFHQ`)
- Thay hình cho cả hai bản: Mỹ (ID `AMRADR`) và các nước Đồng minh khác (ID `GAAIRC`). Chỉ đổi `Image`, nên giá, máu, radar, 4 chỗ đáp và lính dù của Mỹ giữ nguyên.
- Lớp hình: công trình `ggafhq`, sân đỗ `ggafhqbb`, radar quay `ggafhq_a`, đèn `ggafhq_b`, dựng `ggafhqmk`, cameo `afhqicon`.
- So với gói gốc: hết lỗi màu phe loang thành nâu đỏ; sân đỗ bỏ vạch vụn, số ô lớn hơn, một vạch vàng ở giữa; cửa nhà chứa sáng đèn dưới mái che màu phe (tắt khi công trình hư hại). Dáng, kích thước, vị trí đáp và cameo giữ nguyên.
- Hoạt cảnh xây: tháp mọc dần theo độ cao trong giàn giáo, có cần cẩu; lắp ăng-ten và radar sau cùng. Có xe kéo máy bay trước cửa nhà chứa, đèn đỏ chớp ở đầu hai cánh.
- Dựng lại: `node tools/airforce_hq/build.js assets/allied`.
- Chưa thử trong game.
