# Ý tưởng các phe

Ý tưởng do chủ mod đặt ra. Mỗi phe có vài đơn vị và một chiêu riêng trên nền chung của khối.

## Đồng Minh
- **America**: nhanh, chính xác, không quân, laser.
- **European Coalition**: phòng thủ, công nghệ chrono, hỗ trợ.
- **Pacific Coalition** (Nhật Bản, Hàn Quốc và Đông Nam Á; không gồm Việt Nam, Trung Quốc): công nghệ cao, pháo binh, hải quân, tên lửa, vũ khí Cryo (đóng băng, làm chậm).
- Tàu riêng (bản 138): America có Laser Cruiser (`ALLIED_NAVY.md`); Latin Union có Piranha thay Typhoon (`SOVIET_NAVY.md`).
- Tàu riêng (bản 139): Russia có Molniya và Akula, European Coalition có Prism Vessel, Pacific Coalition có Cryo Shark (`FACTION_NAVY.md`).
- Tàu riêng (bản 140): Eastern Bastion có Voevoda; mọi phe Liên Xô có Tuman phóng khói, thả thuỷ lôi, chở lính (`FACTION_NAVY.md`).
- Hải quân dùng chung: Heavy Destroyer, Aircraft Carrier, Amphibious Transport dựng lại ở bản 132 (`ALLIED_NAVY.md`).
- Quân riêng: America có Bulldog, Bradley và Aegis AI Tank (cấp 4); European Coalition có Lancer và Halberd (`EUROPE.md`); Pacific Coalition có Hayate Scout (xe trinh sát cấp 1, bản 170), Mizuchi, Tengu, Fubuki, Arashi, Battle Fortress, Hwarang Grenadier và Tachira Fortress (cấp 4, `PACIFIC.md`); Robot Control Center và Robot Tank gốc chỉ của Pacific từ bản 143.
- Quân mới (bản 144): European Coalition có SAS và Bulwark (cấp 4, `EUROPE.md`), Pacific Coalition có Samurai (`PACIFIC.md`). Từ bản 145 Pacific có thêm Frost Ashigaru (bộ binh cấp 3 bắn tia băng). Từ bản 146 mỗi phe có một hero: Commander Valen (European Coalition, `EUROPE.md`) và Yukino (Pacific Coalition, `PACIFIC.md`).

## Xô Viết
- **Russia**: vũ khí Tesla, triển khai nhanh, thiết giáp đa dạng.
- **Eastern Bastion**: hạt nhân, máy bay không người lái, bộ binh chất lượng.
- **Latin Union** (Mỹ Latinh): phục kích, tốc độ, khói và napalm, rẻ.
- Nhà nghiên cứu (bản 113): Russia có Red Star Citadel rồi Ural Secret Center; Latin Union có Latin War Lab rồi Napalm Storage; Eastern Bastion có Nuclear Heart rồi Nuclear Converter. Chi tiết ở `SOVIET.md`.
- Xe tăng chủ lực (bản 122): Russia có Rhino, Latin Union có Jaguar, Eastern Bastion có Bogatyr.
- Quân mới (bản 144): Russia có Spetsnaz; Eastern Bastion có Rad Breacher và Atomgrad (cấp 4); Latin Union có Caldera (cấp 4). Xem `SOVIET.md`, bản 161 thêm hero Commissar Orlov cho Eastern Bastion. Từ bản 163 Boris là hero riêng của Russia (nửa người nửa máy, đại bác Tesla); từ bản 164 Latin Union có Comandante Reyes (súng phóng napalm).
- Dùng chung cả ba phe: Airbase (sân bay) và máy bay cường kích Sapsan, xem `SOVIET.md`.
- Hải quân Liên Xô dùng chung: Typhoon Attack Sub, Sea Scorpion, Dreadnought, Armored Transport dựng lại ở bản 135 (`SOVIET_NAVY.md`).

## Công trình chung đã đổi (bản 147)
- **Bỏ Spy Satellite** ở mọi phe. Muốn nhìn xa: Orbital Scan (America), Radar Truck (European Coalition), Recon Drone (Pacific Coalition).
- **Bỏ Service Depot** của Đồng Minh và Xô Viết. Mental Omega cũng bỏ (`NADPT`, "Old Service Depot", `TechLevel=-1`).
- **MCV** trước cần Service Depot, giờ cần xưởng xe + radar như Mental Omega.
- **Grand Cannon** cho cả ba phe Đồng Minh, cần Battle Lab, không giới hạn số khẩu. Bản 150 hạ theo Mental Omega: 1800$ (cũ 2000), 1650 máu (1700), điện -150 (-100), 145 sát thương mỗi 140 khung (150 / 120), tầm 4 đến 14 (3 đến 15), với công trình 15% (20), xe hạng nặng 60% (75), lính 35, 35, 30% (40, 40, 35). MO còn văng thêm một mảnh đạn 70 sát thương; mod không có.
- Sửa xe khi không còn Service Depot: Đồng Minh cho Engineer vào IFV (Bradley, Halberd, Tengu); European Coalition thêm Bulwark, Overdrive. Xô Viết không có cách sửa xe riêng, trừ xe tinh nhuệ tự hồi máu và nhà Machine Shop.
- Nhà có sẵn trên bản đồ vẫn chạy bình thường.
- **Tesla Cannon** (bản 148): pháo phòng thủ cấp 3 của cả ba phe Xô Viết, đối trọng Grand Cannon, không giới hạn số khẩu từ bản 151 (`SOVIET.md`).

## Khối xã hội chủ nghĩa Châu Á (dự kiến)
- **Trung Quốc**: đông, xe chậm nhưng rất trâu, EMP. **EMP chỉ dành cho Trung Quốc**, không phe nào khác được dùng làm bản sắc.
- **Việt Nam**: phòng thủ răn đe, bất đối xứng, khắc chế đối phương, quân đoàn cân bằng.
- **Triều Tiên**: pháo binh, tên lửa tầm rất xa, xe rẻ.

## Phe trong game (bản 84)
Mỗi khối là **một dòng** trong danh sách chọn phe, có tên, cờ và màn hình nạp riêng.

| Phe | Chỗ mượn trong rules | Ẩn đi | Cờ, màn hình nạp |
|---|---|---|---|
| America | Americans | | gốc |
| European Coalition | Germans | French, British | `eucoal` |
| Pacific Coalition | Alliance | | `pacif` |
| Russia | Russians | | gốc |
| Eastern Bastion | Africans | Arabs | `ebloc` |
| Latin Union | Confederation | | `latin` |
| Yuri | YuriCountry | | gốc |

- Yuri có đơn vị riêng từ bản 171 (`YURI.md`).

- Game chỉ có sẵn mười nước nên phe mới phải mượn chỗ. Đây là cách đặt kỹ thuật, **không** có ý gắn các nước thật đó với khối nào.
- Nước ẩn đi (`ListIndex=-1`, `RandomSelectionWeight=0`) vẫn giữ y hệt nước đại diện, vì AI gốc và bản đồ cũ còn gọi tới. Khoá đơn vị phải ghi đủ: `Germans,French,British` và `Africans,Arabs`.
- Chưa tạo nước mới hẳn (`[Countries] 14=...`): client và bản đồ gọi nước theo số thứ tự, thêm vào giữa là lệch.
- Cờ Mỹ (`ameri.pcx`) vẽ bằng code đúng quy cách 13 sọc, 50 sao; bản nhỏ rút còn 7 sọc để không nhòe thành màu hồng. Mỹ vẫn dùng màn hình nạp của game.
- Eastern Bastion trước bản 113 tên là Eastern Bloc; mã nội bộ (`ebloc`, `EasternBloc`) giữ nguyên.
- Cờ do chủ mod vẽ, bản gốc ở `tools/flags_src`. Vẽ lại mọi cỡ: `python3 tools/make_factions.py assets/factions --geo <world-atlas/countries-50m.json> --client launcher/Resources`.
- Bản đồ trên màn hình nạp chỉ là chấm đất liền (Natural Earth, miền công cộng), không vẽ đường biên. Danh sách vùng sáng nằm trong bảng `F` của công cụ đó.
