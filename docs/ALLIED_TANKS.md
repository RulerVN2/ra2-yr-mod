# Mirage Tank và Prism Tank mẫu mới

Hai xe Tier 3 của các nước Đồng minh ngoài America. Model tạc từ đầu, không dùng khối của game gốc. Chỉ số, vũ khí, tiếng và cameo giữ nguyên.

| | Mirage Tank (ID `MGTK`) | Prism Tank (ID `SREF`) |
|---|---|---|
| File | `acmir` | `acprs`, tháp `acprstur`, `acprstur1` đến `3` |
| Kích thước (dài thân x rộng, đơn vị game) | 55 x 36 | 57 x 35 |
| Điểm bắn | `202,0,104` (gốc `130,0,80`) | `117,0,203` (gốc `48,0,184`) |
| Điểm nhấn | Thân vát kiểu tàng hình, phao nhiệt hai ray lộ lõi cam, bốn đế chiếu hình ngụy trang màu xanh lá | Tinh thể lục giác nhọn trên giá chữ U, ba cánh gương sau, hai máy phát ở đuôi |

- **Cỡ:** ngang Bulldog và Linebacker, nhỏ hơn Abrams. Ô chiếm chỗ và tốc độ không đổi.
- **Prism hiện mức sạc:** game chọn tháp theo thời gian nạp đạn. Tháp 0 đã sạc (tinh thể trắng, đèn xanh ngọc), 1 và 2 đang sạc, 3 vừa bắn xong (tinh thể tối).
- **Mirage** vẫn không có tháp xoay và vẫn giả cây khi đứng yên.
- Xác xe riêng: `ACMIRDIE`, `ACMIRDI2`, `ACPRSDIE`, `ACPRSDI2`.
- Dựng lại: `python3 tools/make_allied_tanks.py <normals.json> assets/allied <thu_muc_tam>`, rồi `tools/make_wrecks.py <data.json> <thu_muc_tam> assets/die acmir acprs`.
- America vẫn không xây được hai xe này. Muốn xem nhanh: nút `US Army` hoặc danh sách xe trong Test Client.

Chưa thử trong game.
