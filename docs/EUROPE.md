# European Coalition

Germany, France và Great Britain gộp thành một phe chơi được. Đức (ID `Germans`) là nước đại diện trong danh sách chọn; Pháp và Anh bị ẩn nhưng vẫn còn, cùng tên và cùng quân, để map cũ không hỏng.

## Bản sắc
| | America | European Coalition |
|---|---|---|
| Lối đánh | cơ động, không quân, thả lính | tầm xa, ngụy trang, phòng thủ |
| Điểm yếu | xe mỏng hơn | không quân kém, vào trận chậm |

## Quân riêng
| Tầng | Đơn vị | Điều kiện |
|---|---|---|
| 1 | GI, Guardian GI, Grizzly Tank, IFV (dùng chung với Hàn Quốc) | như game gốc |
| 2 | Sniper (ID `SNIPE`), Tank Destroyer (ID `TNKD`) | Air Force Command |
| 2 | Grand Cannon (ID `GTGCAN`), tối đa 3 khẩu | Air Force Command |
| 3 | Mirage Tank (ID `MGTK`), Prism Tank (ID `SREF`) | Battle Lab |

- Máy bay vẫn là Harrier. Battle Fortress và Black Eagle tạm để cho Hàn Quốc; Hàn Quốc không còn Mirage và Prism.
- Chỉ số chưa đổi, trừ giới hạn số Grand Cannon.

## Cách làm
- `ListIndex` của Ares: nhỏ đứng trước, mặc định 100, âm là ẩn. `RandomSelectionWeight=0` để lượt ngẫu nhiên trong menu không ra hai nước ẩn.
- Mọi luật khóa phe phải ghi đủ `Germans,French,British` (`tests/test_europe.py` kiểm tra).
- Câu dài không dùng `NOSTR:` được vì game cắt nhãn ở 31 ký tự. Chúng nằm trong `assets/allied/stringtable50.csf`, tạo bằng `tools/make_strings.py`; Ares tự nạp.

## Chưa làm
- Cờ, màn hình tải và cameo riêng: đang dùng của Đức.
- Model riêng cho Tier 1 và Tier 2.
- AI: các đội "Nation British" trong `aimd.ini` không còn chạy vì Anh bị ẩn; AI Hàn Quốc vẫn có đội gọi Mirage và Prism mà nó không xây được.
- Chưa thử trong game.
