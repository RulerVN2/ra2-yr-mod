# Lên cấp

Đơn vị tự lên cấp khi diệt địch, tối đa hai lần: **cựu binh** rồi **tinh nhuệ**.

## Cách game tính
Game không đếm số mạng mà cộng **giá tiền** của địch bị diệt (đọc từ mã `gamemd.exe` và nguồn Ares):

- Kinh nghiệm cộng thêm = giá địch / (giá đơn vị x `VeteranRatio`). Tổng đủ 1 là cựu binh, đủ 2 là tinh nhuệ.
- Địch là cựu binh tính gấp 2, tinh nhuệ gấp 3. Đồng minh bị bắn nhầm không tính.
- `VeteranRatio=4.5`: diệt lượng địch đáng giá **4,5 lần** giá mình thì lên cựu binh, **9 lần** thì lên tinh nhuệ.
- Chỉ người bắn phát cuối được tính.

## Thưởng mỗi cấp (từ bản 64, theo Mental Omega)
| | Cựu binh | Tinh nhuệ |
|---|---|---|
| Độ bền | x1,4 | giữ x1,4 |
| Sát thương | như cũ | x1,4, hoặc vũ khí tinh nhuệ mạnh khoảng x1,5 |
| Tốc độ chạy | như cũ | x1,25 |
| Khác | nhìn xa hơn | tự hồi máu |

Cựu binh **trâu hơn**, tinh nhuệ mới **mạnh hơn**. Vũ khí tinh nhuệ từ x1,3 trở lên thì không nhân thêm `FIREPOWER`. Vũ khí tinh nhuệ quá x1,6 đã hạ về x1,5 (Rhino, Grizzly, Lasher, Arbalest, Apocalypse, IFV, Bradley, Guardian GI, máy bay...). Không còn dùng thưởng tốc độ bắn. Tinh nhuệ giờ mạnh khoảng x2 lúc mới ra lò.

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
| US Ranger (`USRNGR`) | 140 | 1 / 2 | 11 / 21 | x1.40 | x2.45 |
| Tank Hunter (`USTHNT`) | 300 | 2 / 3 | 23 / 45 | x1.40 | x2.43 |
| PeaceTrooper (`USPTRO`) | 600 | 3 / 6 | 45 / 90 | x1.40 | x2.11 |
| US Combat Medic (`USCMED`) | 300 | 2 / 3 | 23 / 45 | x1.40 | x2.02 |
| US Mortarman (`USMTR`) | 500 | 3 / 5 | 38 / 75 | x1.40 | x1.93 |
| Bulldog Battle Tank (`USBDG`) | 750 | 4 / 8 | 57 / 113 | x1.40 | x2.40 |
| Bradley IFV (`USBRD`) | 600 | 3 / 6 | 45 / 90 | x1.40 | x2.06 |
| Apache (`USAPCH`) | 1350 | 7 / 14 | 102 / 203 | x1.40 | x2.42 |
| M1 Abrams (`USM1`) | 1600 | 8 / 16 | 120 / 240 | x1.40 | x1.94 |
| M1 Abrams (Laser) (`USM1L`) | 1600 | 8 / 16 | 120 / 240 | x1.40 | x1.89 |
| Apache (Laser) (`USAPCHL`) | 1350 | 7 / 14 | 102 / 203 | x1.40 | x2.37 |
| Humvee (`USHMV`) | 400 | 2 / 4 | 30 / 60 | x1.40 | x2.13 |
| Robot Tank (`USROBO`) | 600 | 3 / 6 | 45 / 90 | x1.40 | x1.96 |
| Robot Tank (Laser) (`USROBOL`) | 600 | 3 / 6 | 45 / 90 | x1.40 | x1.96 |
| Skyhammer (`USSKYH`) | 1600 | 8 / 16 | 120 / 240 | x1.40 | x2.49 |
| Linebacker (`USLBK`) | 1200 | 6 / 12 | 90 / 180 | x1.40 | x2.43 |
| Linebacker (Laser) (`USLBKL`) | 1200 | 6 / 12 | 90 / 180 | x1.40 | x2.43 |
| F-22 Raptor (`USF22`) | 1400 | 7 / 14 | 105 / 210 | x1.40 | x1.87 |
| F-22 Raptor (Laser) (`USF22L`) | 1400 | 7 / 14 | 105 / 210 | x1.40 | x1.87 |
| Thunderbird (`USTHBD`) | 2000 | 10 / 20 | 150 / 300 | x1.40 | x2.35 |

Chưa thử trong game.
