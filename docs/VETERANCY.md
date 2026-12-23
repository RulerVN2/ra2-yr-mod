# Lên cấp

Đơn vị tự lên cấp khi diệt địch, tối đa hai lần: **cựu binh** rồi **tinh nhuệ**.

## Cách game tính
Game không đếm số mạng mà cộng **giá tiền** của địch bị diệt (đọc từ mã `gamemd.exe` và nguồn Ares):

- Kinh nghiệm cộng thêm = giá địch / (giá đơn vị x `VeteranRatio`). Tổng đủ 1 là cựu binh, đủ 2 là tinh nhuệ.
- Địch là cựu binh tính gấp 2, tinh nhuệ gấp 3. Đồng minh bị bắn nhầm không tính.
- `VeteranRatio=3.0`: diệt lượng địch đáng giá **3 lần** giá mình thì lên cựu binh, **6 lần** thì lên tinh nhuệ.
- Chỉ người bắn phát cuối được tính.

## Thưởng mỗi cấp
| | Cựu binh | Tinh nhuệ |
|---|---|---|
| Độ bền | x1,3 | x1,3 |
| Sát thương | x1,15 | x1,15 |
| Tốc độ chạy | x1,15 | x1,15 |
| Tốc độ bắn | như cũ | x1,25 |
| Khác | | tự hồi máu, vũ khí tinh nhuệ |

Bản gốc: độ bền x1,5, sát thương x1,1, tốc độ bắn x1,67 có ngay ở cựu binh với bộ binh, nên cựu binh đã mạnh x2,75 và tinh nhuệ có đơn vị tới x17.

Quy tắc chống nhân chồng: vũ khí tinh nhuệ mạnh từ 1,6 lần trở lên thì bỏ `ROF`; từ 2,3 lần thì bỏ cả `FIREPOWER`. Máy bay không hưởng tốc độ bắn vì bắn theo số đạn mang theo.

## Trường hợp riêng
- **Skyhammer:** drone ném bom, xe mẹ lên cấp. Drone phải `Trainable=yes` thì Ares mới chuyển kinh nghiệm (`Experience.SpawnOwnerModifier=100%`); drone theo cấp của xe mẹ (`Promote.IncludeSpawns`). Trước đây xe này không bao giờ lên cấp.
- **Aircraft Carrier, Destroyer:** nhận 75% kinh nghiệm từ máy bay của mình.
- **Boris:** nhận 75% kinh nghiệm từ MiG mình gọi.
- **Bradley, IFV, Battle Fortress:** khi xe đã tinh nhuệ, lính trong xe nhận kinh nghiệm thay.
- **Robot Tank của Mỹ:** nay lên cấp được.
- Giảm vũ khí tinh nhuệ quá mạnh: IFV, Bradley, Rocketeer, Aegis Cruiser, Dolphin. War Miner tinh nhuệ được tăng vì bản gốc bắn lính yếu hơn lúc mới ra lò.

## Bảng đơn vị Mỹ
"Sức mạnh" = độ bền x hỏa lực so với lúc mới ra lò. Tính lại bằng `tools/veterancy_table.py` (thêm `--all` để xem mọi phe).

| Đơn vị | Giá | Số Rhino cần diệt: cựu binh / tinh nhuệ | Số Conscript cần diệt: cựu binh / tinh nhuệ | Sức mạnh cựu binh | Sức mạnh tinh nhuệ |
|---|---|---|---|---|---|
| US Ranger (`USRNGR`) | 225 | 1 / 2 | 7 / 14 | x1.49 | x2.34 |
| Tank Hunter (`USTHNT`) | 400 | 2 / 3 | 12 / 24 | x1.49 | x2.33 |
| PeaceTrooper (`USPTRO`) | 600 | 2 / 4 | 18 / 36 | x1.49 | x2.55 |
| US Combat Medic (`USCMED`) | 450 | 2 / 3 | 14 / 27 | x1.49 | x2.70 |
| US Mortarman (`USMTR`) | 500 | 2 / 4 | 15 / 30 | x1.49 | x2.57 |
| Bulldog Battle Tank (`USBDG`) | 750 | 3 / 5 | 23 / 45 | x1.49 | x2.29 |
| Bradley IFV (`USBRD`) | 600 | 2 / 4 | 18 / 36 | x1.30 | x3.12 |
| Apache (`USAPCH`) | 1350 | 5 / 9 | 41 / 81 | x1.49 | x2.27 |
| M1 Abrams (`USM1`) | 1600 | 6 / 11 | 48 / 96 | x1.49 | x2.60 |
| M1 Abrams (Laser) (`USM1L`) | 1600 | 6 / 11 | 48 / 96 | x1.49 | x2.57 |
| Apache (Laser) (`USAPCHL`) | 1350 | 5 / 9 | 41 / 81 | x1.49 | x2.37 |
| Humvee (`USHMV`) | 400 | 2 / 3 | 12 / 24 | x1.49 | x2.87 |
| Robot Tank (`USROBO`) | 600 | 2 / 4 | 18 / 36 | x1.49 | x1.87 |
| Robot Tank (Laser) (`USROBOL`) | 600 | 2 / 4 | 18 / 36 | x1.49 | x1.87 |
| Skyhammer (`USSKYH`) | 1600 | 6 / 11 | 48 / 96 | x1.49 | x2.38 |
| Linebacker (`USLBK`) | 1200 | 4 / 8 | 36 / 72 | x1.49 | x2.32 |
| Linebacker (Laser) (`USLBKL`) | 1200 | 4 / 8 | 36 / 72 | x1.49 | x2.32 |
| F-22 Raptor (`USF22`) | 1400 | 5 / 10 | 42 / 84 | x1.49 | x1.99 |
| F-22 Raptor (Laser) (`USF22L`) | 1400 | 5 / 10 | 42 / 84 | x1.49 | x1.99 |
| Thunderbird (`USTHBD`) | 2000 | 7 / 14 | 60 / 120 | x1.49 | x1.79 |

Chưa thử trong game.
