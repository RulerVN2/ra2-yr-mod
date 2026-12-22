# Mirage Tank và Prism Tank mẫu mới

Hai xe Tier 3 của các nước Đồng minh ngoài America. Model tạc từ đầu, không dùng khối của game gốc. Chỉ số, vũ khí, tiếng và cameo giữ nguyên.

| | Mirage Tank (ID `MGTK`) | Prism Tank (ID `SREF`) |
|---|---|---|
| File | `acmir` | `acprs`, tháp `acprstur`, `acprstur1` đến `3` |
| Kích thước (dài thân x rộng, đơn vị game) | 60 x 43, cao 36 (68 tính cả nòng) | 62 x 37, cao 41 |
| Điểm bắn | `226,0,123` (gốc `130,0,80`) | `57,0,197` (gốc `48,0,184`) |
| Điểm nhấn | Bốn cụm xích rời, hai tấm chiếu hình lớn ngả theo mái với ô tổ ong phát sáng, phao nhiệt nòng dài lộ lõi cam | Dáng cổ điển: thân xích dài, tháp thấp, đầu phát là một khối giáp đặc trên cổ ngắn. Chất riêng: mặt kính lớn vát tám cạnh, dải sáng vòng quanh đầu, sống lưng màu phe |

- **Mirage bản 2:** bản đầu vẫn giống xe tăng thường nên tạc lại. Học ở Mental Omega cách tạo dáng (dáng đứt khúc, một bộ phận thật to nói lên chức năng, nòng dài); khối, màu và chi tiết là của mình.
- **Prism bản 3:** hai bản trước (tinh thể nhọn trên giá chữ U, quạt kính xếp cánh) trông dị vì đầu phát mảnh và nhiều chi tiết nhô ra. Bản này gom về một khối, bỏ quạt, mũi nhọn và hai trống máy phát.
- **Cỡ:** Prism ngang Bulldog và Linebacker; Mirage to và cao hơn, gần bằng Abrams. Ô chiếm chỗ và tốc độ không đổi.
- **Prism hiện mức sạc:** game chọn tháp theo thời gian nạp đạn. Tháp 0 đã sạc (kính và dải sáng trắng), 1 và 2 sáng dần, 3 vừa bắn xong (tối). Dải sáng vòng đầu để nhìn từ phía sau vẫn biết.
- **Mirage** vẫn không có tháp xoay và vẫn giả cây khi đứng yên.
- Xác xe riêng: `ACMIRDIE`, `ACMIRDI2`, `ACPRSDIE`, `ACPRSDI2`.
- Dựng lại: `python3 tools/make_allied_tanks.py <normals.json> assets/allied <thu_muc_tam>`, rồi `tools/make_wrecks.py <data.json> <thu_muc_tam> assets/die acmir acprs`.
- America vẫn không xây được hai xe này. Muốn xem nhanh: nút `US Army` hoặc danh sách xe trong Test Client.

Chưa thử trong game.
