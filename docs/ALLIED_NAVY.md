# Hải quân Đồng Minh (bản 132, sàn bay vẽ lại ở bản 133 và 134)

Cả ba phe Đồng Minh dùng chung. Ý tưởng và ba bức tranh là của tác giả mod (gói chỉ có INI và cameo tạm, không có model); model dựng lại theo tranh bằng `tools/make_allied_navy.py`, cameo cắt từ tranh (`tools/cameo_src/khutruc.jpg`, `sanbay.jpg`, `dobo.jpg`).

| | Gói gốc | Bản trong mod | Mốc Mental Omega |
|---|---|---|---|
| **Heavy Destroyer** (`DEST`) | 70 x2 / 55 | 1150$, 680 máu, pháo 48 x2 / 80, tầm 8 | Horizon: 1200$, 600 máu, 90 / 75, tầm 8 |
| **Aircraft Carrier** (`CARRIER`) | 4 Hornet, CIWS | 2200$, 1150 máu, 4 Hornet, CIWS 38 x2 / 50, tầm 6 | Enterprise: 2500$, 1000 máu, 4 Hornet |
| **Amphibious Transport** (`LCRF`) | tên lửa mạnh | 950$, 900 máu, 14 chỗ, súng 15 x2 / 36, tên lửa phòng không 24 x2 / 60 | Voyager: 1000$, 1000 máu, 12 chỗ, 30 x2 / 80 |

## Vì sao khác gói gốc
- Gói ghi locomotor `{4A582746...}` cho tàu: đó là kiểu bay của máy bay. Đã giữ cách chạy của tàu.
- Mỗi đơn vị chỉ có hai ô vũ khí. Khu trục cần ô thứ hai để thả Osprey, nên súng CIWS trên khu trục chỉ là hình; tàu sân bay mới có CIWS bắn thật.
- Pháo khu trục hạ về sức bắn cỡ MO (1,2 sát thương mỗi khung hình).

## Kỹ thuật
- **Tháp pháo và sàn trống cùng lúc:** chú thích gốc của Westwood nói không dùng chung `Turret=yes` với `NoSpawnAlt=yes`. Có Ares thì được, vì Ares giữ model `...WO` riêng. Đã thử trong game.
- **Tàu sân bay tự vệ:** `GuardRange=6`. CIWS tự bắn máy bay vào gần, Hornet không tự bay đi đánh mục tiêu xa. MO tắt hẳn việc tự bắn vì tàu của họ không có súng.
- CIWS chặn tên lửa đạn đạo thường (Apache, F-22, Aegis AI Tank...) khi không bận bắn máy bay. Tên lửa V3 và Dreadnought bị game coi là máy bay, chuyện đó là của Aegis Cruiser.
- **Bố trí sàn bay (bản 134):** đường băng chéo đi từ đuôi tới mép trái, mép sàn cắt vuông góc với đường băng và phía trước để trống, máy bay hạ hụt bay thẳng ra biển được (`test_navy.py` canh việc này). Ba dây cáp hãm ở đuôi, hai đường phóng ở mũi có tấm chắn lửa, ba thang nâng nằm sát mép sàn. Hornet cất cánh từ đường phóng (`PrimaryFireFLH`).
- **Vạch trên sàn tàu sân bay** dày ít nhất 1,6 đơn vị (một điểm ảnh trong game) và không vẽ lưới hay vạch đôi: nét mảnh hơn bị vỡ thành răng cưa. Sàn sáng hơn đường băng như tàu của MO.
- Osprey (`ALASW`) và Hornet (`ALHRN`) bay ra cùng kiểu với chiếc đậu trên sàn.

## Aegis Cruiser và Osprey (bản 137)
| | Bản này (dài x rộng x cao) | Mental Omega | Trước đó |
|---|---|---|---|
| **Aegis Cruiser** (`ALAGS`) | 117 x 38 x 51 | 117 x 32 x 48 | hình gốc của game, 95 x 40 x 37 |
| **Osprey** lúc bay (`ALASW`) | 47 x 58 x 17 | 45 x 58 x 14 | 28 x 47 x 12 |

- Aegis dựng mới bằng `aegis()` trong `tools/make_allied_navy.py`: thân dài mũi cong, vòm ra-đa ở mũi, bốn hộp tên lửa giữa tàu, tháp chóp tám cạnh mang tấm ra-đa phẳng lệch về đuôi, chảo ra-đa phía sau.
- Tên lửa bắn luân phiên từ cả bốn hộp (`Burst=4`, `Burst.Delays=15`, mỗi hộp một điểm phóng). Vẫn 15 khung một quả, 42 sát thương nên hỏa lực như cũ; cấp tinh nhuệ hai bên cùng bắn. Giá, máu giữ nguyên.
- Chiếc Osprey đậu trên sàn khu trục giữ cỡ nhỏ cho vừa bãi đáp.

## Laser Cruiser (ID `USLCR`, bản 138, riêng của America)
Ý tưởng, tranh và gói mẫu là của tác giả mod. Model dựng lại theo tranh bằng `laser_cruiser()` và `thap_laser()` trong `tools/make_allied_navy.py`; cameo cắt từ tranh (`tools/cameo_src/lasercruiser.jpg`).

| | Gói gốc | Bản trong mod | Mốc Mental Omega (Siren Frigate) |
|---|---|---|---|
| Giá, máu, tốc độ | 1000$, 420, 8 | 1000$, 420, 8 | 1500$, 360, 8 |
| Giáp | light | frigate | s_siren |
| Vũ khí | laser 24 / 14, tầm 7 | giữ nguyên, sát thương vào giáp nặng 70% | tia làm chậm, tầm 9 |
| Kích thước | 98 x 21 x 38 | 100 x 27 x 47 | 96 x 28 x 28 |
| Cần có | Orbital Uplink | Orbital Uplink | Tech Center phe |

- Vai trò: tàu nhanh, bắn liên tục vào tàu nhẹ, xe và lính gần bờ. Không chạm được tàu ngầm và máy bay, vỏ mỏng hơn khu trục.
- Vòng làm mát màu xanh ngọc như trong tranh; thấu kính ở miệng nòng màu đỏ cho khớp màu tia.

## Đo trong game thật (Wine, bản đồ nước)
| Tình huống | Kết quả |
|---|---|
| Khu trục và tàu ngầm, 1 đấu 1, cách 4 ô | tàu ngầm thắng sau 44 giây (dùng số gốc 600 máu: 37 giây) |
| Osprey diệt tàu ngầm không bắn trả | 66 đến 71 giây |
| Khu trục và 2 Rhino trên bờ, cách 4 ô | thua sau 16 giây |
| Tàu sân bay bị 2 lính bay đánh | hạ cả hai sau 7 và 14 giây (không có `GuardRange`: không hạ được ai) |
| Tàu sân bay (chủ động đánh) và Dreadnought | Dreadnought chìm sau 58 giây |
| Tàu sân bay bị 2 Apache đánh | chìm sau 33 giây; cần Aegis Cruiser đi kèm |
| 2 Laser Cruiser (2000$) và Sea Scorpion, Piranha, khu trục (2350$) | hạ Piranha sau 13 giây, Sea Scorpion sau 26 giây; mất hai tàu ở giây 21 và 43 |
| 2 Laser Cruiser sát bờ và 2 Rhino, 3 Conscript | hạ lính sau 8 đến 11 giây, hai Rhino sau 33 giây, cả hai tàu còn sống nhưng cháy khói |
| Tàu đổ bộ bị 2 lính bay đánh | hạ cả hai sau 14 và 27 giây |

Khu trục nên săn tàu ngầm từ xa: Osprey không giới hạn tầm, ngư lôi chỉ tới 7,5 ô. Mental Omega cũng để tàu ngầm nhỉnh hơn khi áp sát.
