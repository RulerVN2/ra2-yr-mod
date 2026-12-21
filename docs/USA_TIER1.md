# Americans (Đồng minh) – Tier 1, bản thử 02

Thay 4 lựa chọn cũ của nước **Americans** bằng 4 đơn vị mới. Các nước Đồng minh khác (British, French, Germans, ...) giữ đơn vị cũ.

| Đơn vị mới (ID) | Thay cho | Giá | Máu | Tốc độ | Cần |
|---|---|---|---|---|---|
| US Ranger (`USRNGR`) | G.I. (`E1`) | 225 | 140 | 5 | Barracks (`GAPILE`) |
| Tank Hunter (`USTHNT`) | Guardian GI (`GGI`) | 400 | 150 | 4 | Barracks (`GAPILE`) |
| Bulldog Battle Tank (`USBDG`) | Grizzly (`MTNK`) | 750 | 350 | 7 | War Factory (`GAWEAP`) |
| Bradley IFV (`USBRD`) | IFV (`FV`) | 600 | 210 | 11 | War Factory (`GAWEAP`) |

## Điểm đặc biệt
- **Bulldog**: pháo chính 105 mm (67 sát thương) đánh xe và công trình. Đạn phụ 34 sát thương chỉ đánh bộ binh địch và gây hiệu ứng **choáng** 24 khung (đứng yên, khóa vũ khí; không cộng dồn, có thể làm mới).
- **Bradley**: phòng không mặc định (2 tên lửa mỗi loạt, kể cả khi xe trống), pháo 25 mm bắn loạt 2 viên. Chở 1 lính và lính tự bắn bên cạnh pháo (`OpenTopped`, `Gunner=no`).
- **Ranger**: M4 tầm 4,5, không triển khai. Dùng làm lính thả dù của Mỹ.
- **Tank Hunter**: rocket 54 sát thương, tầm 7, đánh được cả máy bay; đầu đạn mạnh với xe, yếu với bộ binh.

## Dùng key của Ares và Phobos
Phobos: `AttachEffectTypes`, `DisableWeapons`, `OpenTopped.*`, `CanTarget`, `AirRangeBonus`. Ares: `ForbiddenHouses`, `RequiredHouses`, `ParaDrop.*`. Cần **cả hai DLL** đã nạp qua Syringe.

## Cách nạp
1. Chép 19 file trong `assets/usa_t1/` (SHP, VXL, HVA) cạnh `gamemd.exe` của bản dev.
2. Thêm dưới `[#include]` của `rulesmd.ini`: `+=rulesmod.ini`, và của `artmd.ini`: `+=artmod.ini`. Chép `mod/rulesmod.ini`, `mod/artmod.ini` cạnh chúng.
3. Vào Skirmish, chọn America, mở công nghệ từ cấp 2.

## Lưu ý
- **Chưa chạy trong game.** `ra2lint` báo 0 lỗi trên bộ nền yrstandard-ini; nội dung ghép khớp bản `Game` của gói gốc (chỉ khác ở chỗ danh sách dùng `+=` thay vì đánh số).
- **AI của Mỹ chưa biết 4 đơn vị này** (không sửa `aimd.ini`), nên AI Mỹ có thể không sản xuất lính và xe tương ứng.
- Phải kiểm tra trong trận: Bradley trống và chở 1 lính, thử đưa lính thứ hai vào; phòng không với Tank Hunter; choáng của Bulldog; Elite; menu của nước Đồng minh khác; thả dù Ranger.
- Bản nền có dòng `+=test.ini` bật siêu vũ khí thử `TestDeliverSpecial`; bỏ khi phát hành.
