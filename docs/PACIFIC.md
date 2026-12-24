# Pacific Coalition

Nhật Bản, Hàn Quốc và Đông Nam Á (không gồm Việt Nam, Trung Quốc). Chỗ mượn trong rules: `Alliance`. Bản sắc: công nghệ cao, pháo binh, hải quân, tên lửa.

## Xe riêng (bản 126)
Ý tưởng, tên và tranh từ gói của tác giả mod. Voxel trong gói sai bảng màu và thô nên cả bốn xe được tạc lại theo tranh.

| Tầng | Đơn vị | Thay cho | Giá / máu / giáp / tốc độ | Vũ khí | Mental Omega đối chiếu |
|---|---|---|---|---|---|
| 1 | **Mizuchi** (ID `PAMIZ`), xe tăng lội nước | Grizzly | 900 / 420 / vừa / 8 | 76, nhịp 57, tầm 6 | Kappa Hover Tank 750 / 420 / vừa / 10, pháo 60, nhịp 45, tầm 6 |
| 1 | **Tengu** (ID `PATNG`), người máy đổi vũ khí theo lính | IFV | 750 / 290 / nhẹ / 8 | tên lửa 26 x2, nhịp 36, tầm 6,5; chở lính súng thì dùng súng máy 30, nhịp 15 | Stryker IFV 600 / 275 / nhẹ / 8, 25 x2, nhịp 35, tầm 6 |
| 2 | **Arashi** (ID `PAZEP`), pháo tự hành tầm xa | chưa có | 1300 / 340 / nhẹ / 4 | 135, nhịp 120, tầm 4 đến 13, nổ lan 1,4 ô | Zephyr Artillery 950 / 360 / vừa / 5, 85, nhịp 110, tầm 5 đến 14 |
| 3 | **Battle Fortress** (ID `PABFR`), pháo đài chở 4 lính bắn ra | Battle Fortress gốc | 2100 / 1120 / nặng / 4 | pháo mũi 70, nhịp 60, tầm 6; tên lửa 32 x2, nhịp 48, bắn cả máy bay | Battle Tortoise 1900 / 1250 / nặng / 4, 4 lính, tên lửa 40 x2, nhịp 60 |

- **Mizuchi:** `SpeedType=Amphibious`. Địa hình đất thường (`Clear`) cho loại này chạy 80%, nên trên đất nó như xe tốc độ 6,4 (Grizzly 7); dưới nước đủ 8.
- **Tengu:** bốn kiểu tháp như IFV (tên lửa, súng, sửa chữa, công nghệ). Chân bước bằng hoạt ảnh HVA của thân, xem `WORKFLOW.md`.
- **Arashi:** phải có Air Force Command. Đạn cầu vồng nhìn thấy được, tản tối đa 0,6 ô; yếu khi địch áp sát dưới 4 ô.
- **Battle Fortress:** không có tháp xoay, theo cách của Battle Tortoise. Pháo mũi không gây sát thương cho lính nên xe tự đổi sang tên lửa. Cán được mọi xe thường, tự hồi máu. Chở 4 lính thay vì 5 như bản gốc.
- Grizzly, IFV và Battle Fortress gốc không phe nào xây được nữa; AI chuyển sang quân mới (`tools/make_ai_teams.py`), có thêm đội "Pacific Siege Column" (2 Arashi, 3 Mizuchi, 2 Tengu).

## Đã thử trong game thật (Wine)
- Sát thương từng xe lên xe, lính, lô cốt và Kirov khớp tính toán, cả hai cấp.
- Mizuchi đi được trên địa hình chỉ cho loại `Amphibious` qua (Bulldog bị kẹt). Chưa thử trên ô nước thật của bản đồ.
- Tengu bước đi, đổi tháp khi có lính; 4 lính trong Battle Fortress bắn ra.
