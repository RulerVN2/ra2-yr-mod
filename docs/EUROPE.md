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
| 2 | Sniper (ID `SNIPE`), Arbalest (tên cũ Tank Destroyer, ID `TNKD`) | Air Force Command |
| 2 | Grand Cannon (ID `GTGCAN`), tối đa 3 khẩu | Air Force Command |
| 3 | Mirage Tank (ID `MGTK`), Prism Tank (ID `SREF`) | Battle Lab |

- Máy bay vẫn là Harrier. Battle Fortress và Black Eagle tạm để cho Hàn Quốc; Hàn Quốc không còn Mirage và Prism.
- Chỉ số chưa đổi, trừ giới hạn số Grand Cannon.

## Arbalest
Pháo chống tăng cố định, không tháp. Tên lấy từ nỏ thép châu Âu thời trung cổ: nạp chậm, một phát rất mạnh.

- Model tạc từ đầu (`tools/make_arbalest.py`), không dùng khối của game gốc. Giữ cấu trúc cổ điển: gốc nòng và đầu nòng màu phe, kính ngắm lệch một bên. Nét riêng: khiên giáp uốn hình cánh nỏ, hai thanh giằng chạy về khóa nòng như dây nỏ.
- Học Mental Omega (Paladin Tank Hunter): tên gợi thời hiệp sĩ, nòng rất dài. Đầu nòng cách tâm xe 334 (xe gốc 210); hình, tên và tiếng tự làm.
- Tiếng súng riêng `EUArbalestAttack`, lửa đầu nòng cỡ lớn (`TKFH`, xem `TANK_SHOTS.md`), xác xe `ACARBDIE`, `ACARBDI2`, cameo riêng. Vũ khí `SABOT`, `SABOTE` chỉ xe này dùng.
- Chỉ số giữ nguyên: máu 400, sát thương 150, tầm 5, giá 900.
- Dựng lại: `python3 tools/make_arbalest.py <normals.json> assets/allied <thu_muc_tam>`, `tools/make_wrecks.py <data.json> <thu_muc_tam> assets/die acarb`, `tools/make_cameos.py <pal.json> - arbalest`.

## Cách làm
- `ListIndex` của Ares: nhỏ đứng trước, mặc định 100, âm là ẩn. `RandomSelectionWeight=0` để lượt ngẫu nhiên trong menu không ra hai nước ẩn.
- Mọi luật khóa phe phải ghi đủ `Germans,French,British` (`tests/test_europe.py` kiểm tra).
- Câu dài không dùng `NOSTR:` được vì game cắt nhãn ở 31 ký tự. Chúng nằm trong `assets/allied/stringtable50.csf`, tạo bằng `tools/make_strings.py`; Ares tự nạp.

## Chưa làm
- Cờ, màn hình tải và cameo riêng: đang dùng của Đức.
- Model riêng cho Tier 1, Sniper và Grand Cannon.
- AI: các đội "Nation British" trong `aimd.ini` không còn chạy vì Anh bị ẩn; AI Hàn Quốc vẫn có đội gọi Mirage và Prism mà nó không xây được.
- Chưa thử trong game.
