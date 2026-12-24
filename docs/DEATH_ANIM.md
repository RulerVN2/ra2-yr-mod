# Hoạt ảnh chết và phá hủy

## Xe (`tools/make_wrecks.py`)
| Đơn vị | Hoạt ảnh |
|---|---|
| Bulldog (ID `USBDG`) | Tháp pháo bật tung, xoay trên không rồi rơi cạnh xác |
| Bradley (ID `USBRD`) | Tháp văng, tên lửa còn lại bay tung tóe |
| Mirage Tank (ID `MGTK`) | Hầm súng bật khỏi thân, rơi cạnh xác |
| Fubuki (ID `PAFBK`) | Hai bình Cryo nổ, súng nóc bật ra, bánh văng |
| Estoc (ID `TNKD`) | Khóa nòng cùng nòng dài bật khỏi thân |
| Prism Tank (ID `SREF`) | Tháp tinh thể văng ra, xoay trên không |
| M1 Abrams (ID `USM1`, `USM1L`) | Khoang đạn sau tháp phụt cột lửa lên trời, tháp xô lệch |
| Aegis AI Tank (ID `USAIT`) | Thân robot hai tay pháo bật khỏi bệ xích, hòm tên lửa nổ theo |
| Apocalypse (ID `APOC`) | Tháp đổ xuống, nổ lần hai ở khoang máy |
| Lasher (ID `LTNK`) | Nổ và cháy màu tím |

- Dùng `DestroyAnim` của Phobos. Mỗi xe có hai hướng, chọn ngẫu nhiên. 72 khung + 72 khung bóng, `Rate=300`, bảng màu đơn vị.
- Xác không phải đơn vị: không chặn đường, không bị nhắm bắn, tự chìm và tan.
- Giới hạn: hướng của xác không theo đúng hướng xe lúc chết; quả cầu lửa che lúc đổi hình.
- `ltnkdie.shp`, `ltnkdi2.shp` dựng từ model gốc của game nên không có trong repo.
- Apache (ID `USAPCH`) giữ cách chết có sẵn của game: mất lái, rơi và nổ (`Crashable=yes`).

## Bộ binh (`tools/make_infantry.py`)
- Ranger, Tank Hunter, Mortarman: `Die1` trúng đạn, `Die2` bị nổ hất văng, mỗi kiểu 20 khung, nối sau các khung cũ.
- Game chọn theo `InfDeath` của đầu đạn: 1 là `Die1`, 2 là `Die2`. Các giá trị khác (nổ lớn, điện, lửa, phóng xạ...) dùng hoạt ảnh chung của game.

## Nạn nhân của Virus (`tools/make_virus_death.py`)
- `[General] InfantryVirus=USVIRDIE`: trúng đạn, vết xanh lan ra, co giật, phồng lên, nổ thành khí độc, mũ rơi lại.
- 44 khung + 44 khung bóng. Dùng cho mọi bộ binh chết vì Virus hoặc khí độc của nó, nên hình là lính trung tính, không màu phe.
- Khí độc lan ra (`VirusCloud1`) giữ như game gốc. Sát thương của Virus không đổi.

Chưa thử trong game.
