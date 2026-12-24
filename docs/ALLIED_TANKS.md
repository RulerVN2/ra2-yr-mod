# Mirage Tank và Prism Tank mẫu mới

Hai xe Tier 3 của riêng European Coalition (xem `EUROPE.md`). Model tạc từ đầu, không dùng khối của game gốc. Chỉ số, vũ khí và tiếng giữ nguyên.

| | Mirage Tank (ID `MGTK`) | Prism Tank (ID `SREF`) |
|---|---|---|
| File | `acmir` | `acprs`, tháp `acprstur`, `acprstur1` đến `3` |
| Kích thước (dài thân x rộng, đơn vị game) | 65 x 46, cao 42 (86 tính cả nòng) | 66 x 37, cao 50 khi lưỡi liềm dựng lên |
| Điểm bắn | `281,0,139` (gốc `130,0,80`) | `60,0,208` (gốc `48,0,184`) |
| Điểm nhấn | Bốn cụm xích rời, hai tấm chiếu hình lớn ngả theo mái với ô tổ ong phát sáng, pháo nhiệt cỡ lớn có rãnh nung đỏ và miệng loe hai buồng, ụ súng ba tầng ốp giáp má, mũi húc, hai ống xả đứng | Cấu trúc cổ điển: thân thuyền có hai mạn ôm xích, tháp tròn thấp, vây bán nguyệt mỏng dựng đứng với khe kính ở mặt trước, lưỡi liềm màu phe sau lưng. Nâng cấp: thêm hai vây phụ, thanh lăng kính vát mũi, hai hộp tụ có đèn báo sạc, mũi và đuôi mạn màu phe |

- **Mirage bản 2:** bản đầu vẫn giống xe tăng thường nên tạc lại. Học ở Mental Omega cách tạo dáng (dáng đứt khúc, một bộ phận thật to nói lên chức năng, nòng dài); khối, màu và chi tiết là của mình.
- **Mirage bản 3:** to thêm 7%, nòng dài và dày hơn, ụ súng cao hơn, khung tấm chiếu dày hơn; dáng bốn cụm xích giữ nguyên.
- **Prism bản 4:** ba bản trước (tinh thể trên giá chữ U, quạt kính, đầu tròn mặt kính) đều trông dị vì bỏ mất vây bán nguyệt và lưỡi liềm, hai thứ làm người chơi nhận ra Prism Tank. Bản này giữ cấu trúc cổ điển rồi mới nâng cấp. Khối và màu vẫn tạc từ đầu.
- **Cỡ:** Prism ngang Bulldog và Linebacker; Mirage to và cao hơn, gần bằng Abrams. Ô chiếm chỗ và tốc độ không đổi.
- **Prism hiện mức sạc:** game chọn tháp theo thời gian nạp đạn. Tháp 0 đã sạc (kính trắng, lưỡi liềm dựng lên đỉnh vây), 1 và 2 đang sạc, 3 vừa bắn xong (kính tối, lưỡi liềm hạ xuống sau lưng). Nhìn từ sau vẫn biết nhờ lưỡi liềm.
- **Mirage** bắn nhanh hơn từ bản 99: 115 mỗi 58 khung hình (cũ 70), tinh nhuệ mỗi 72 (cũ 80), bằng nhịp Mirage của MO.
- **Mirage** vẫn không có tháp xoay và vẫn giả cây khi đứng yên.
- Xác xe riêng: `ACMIRDIE`, `ACMIRDI2`, `ACPRSDIE`, `ACPRSDI2`.
- Dựng lại: `python3 tools/make_allied_tanks.py <normals.json> assets/allied <thu_muc_tam>`, rồi `tools/make_wrecks.py <data.json> <thu_muc_tam> assets/die acmir acprs`.
- Chỉ European Coalition xây được. Muốn xem nhanh: nút `EU Army`, hoặc chọn phe Châu Âu trong Test Client.

Chưa thử trong game.
