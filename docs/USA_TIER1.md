# Americans (Đồng minh) – Tier 1, bản thử 02

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

Thay 4 lựa chọn cũ của nước **Americans** bằng 4 đơn vị mới. Các nước Đồng minh khác (British, French, Germans, ...) giữ đơn vị cũ.

| Đơn vị mới (ID) | Thay cho | Giá | Máu | Tốc độ | Cần |
|---|---|---|---|---|---|
| US Ranger (`USRNGR`) | G.I. (`E1`) | 140 | 145 | 5 | Barracks (`GAPILE`) |
| Tank Hunter (`USTHNT`) | Guardian GI (`GGI`) | 300 | 165 | 4 | Barracks (`GAPILE`) |
| Bulldog Battle Tank (`USBDG`) | Grizzly (`MTNK`) | 700 | 395 | 7 | War Factory (`GAWEAP`) |
| Bradley IFV (`USBRD`) | IFV (`FV`) | 600 | 200 | 10 | War Factory (`GAWEAP`) |
| Humvee (`USHMV`) | thêm mới | 400 | 260 | 11 | War Factory (`GAWEAP`) |

## Điểm đặc biệt
- **Bulldog**: pháo chính 105 mm (65 sát thương) đánh xe và công trình. Đạn phụ 34 sát thương chỉ đánh bộ binh địch và gây hiệu ứng **choáng** 24 khung (đứng yên, khóa vũ khí; không cộng dồn, có thể làm mới).
- **Bradley**: dùng đúng hệ IFV gốc, xem mục "Bradley theo hệ IFV" ở cuối.
- **Ranger**: M4 tầm 5,5; từ bản 154 hạ súng được (phím D). Dùng làm lính thả dù của Mỹ.
- **Tank Hunter**: rocket 54 sát thương, tầm 7, đánh được cả máy bay; đầu đạn mạnh với xe, yếu với bộ binh.

## Dùng key của Ares và Phobos
Phobos: `AttachEffectTypes`, `DisableWeapons`, `OpenTopped.*`, `CanTarget`, `AirRangeBonus`. Ares: `ForbiddenHouses`, `RequiredHouses`, `ParaDrop.*`. Cần **cả hai DLL** đã nạp qua Syringe.

## Cách nạp
1. Chép 24 file trong `assets/usa_t1/` (SHP, VXL, HVA) cạnh `gamemd.exe` của bản dev.
2. Thêm dưới `[#include]` của `rulesmd.ini`: `+=rulesmod.ini`, và của `artmd.ini`: `+=artmod.ini`. Chép `mod/rulesmod.ini`, `mod/artmod.ini` cạnh chúng.
3. Vào Skirmish, chọn America, mở công nghệ từ cấp 2.

## Lưu ý
- **Chưa chạy trong game.** `ra2lint` báo 0 lỗi trên bộ nền yrstandard-ini; nội dung ghép khớp bản `Game` của gói gốc (chỉ khác ở chỗ danh sách dùng `+=` thay vì đánh số).
- **AI của Mỹ chưa biết 4 đơn vị này** (không sửa `aimd.ini`), nên AI Mỹ có thể không sản xuất lính và xe tương ứng.
- Phải kiểm tra trong trận: Bradley trống và chở 1 lính, thử đưa lính thứ hai vào; phòng không với Tank Hunter; choáng của Bulldog; Elite; menu của nước Đồng minh khác; thả dù Ranger.
- Bản nền có dòng `+=test.ini` bật siêu vũ khí thử `TestDeliverSpecial`; bỏ khi phát hành.

## Cập nhật: bộ binh V3 và Tier 2 – US Mortarman
- Sprite **Ranger** và **Tank Hunter** đã được thay bằng bản **V3** (cùng chỉ số, vũ khí, cameo, kích thước và số khung 304).
- Thêm **US Mortarman** (`USMTR`), Tier 2: giá 500, 135 HP, tốc độ 4, `TechLevel=3`, cần Barracks (`GAPILE`) và Armory (`USARMY`, xem `ALLIED_BUILDINGS.md`). Một người vận hành cối, không cần triển khai.
  - Đạn nổ bay vòng cung: 85 sát thương, tầm 2,5–7,5 ô (Elite 105, tầm 8), bán kính 1,25 ô, chỉ bắn mặt đất, không có súng phụ.
  - Hiệu ứng riêng: `USMPUF` (chớp đầu nòng, 10 khung), `USMBST` (nổ, 18 khung).
- Thêm 5 file SHP: `usmtr`, `umtric`, `umtrel`, `usmpuf`, `usmbst`.
- Cần thử thêm: bắn vào công trình cách 6 ô, cụm bộ binh, xe tăng; địch áp sát dưới 2,5 ô; đồng bộ khói và điểm phóng ở các hướng; tầm trên địa hình cao; Mortarman làm hành khách Bradley (xe có thưởng tầm bắn). AI chưa biết đơn vị này.

## Cập nhật: hình ảnh xe V4 (Bulldog và Bradley)
Thay 8 file `usbdg*`, `usbrd*` (VXL và HVA); không đổi INI, cameo hay đăng ký. Cấu trúc giữ nguyên: thân 2 limb 8 khung HVA, tháp 1 limb 1 khung.

| | V2 (voxel) | V4 (voxel) | Thay đổi chính |
|---|---|---|---|
| Bulldog thân | 3.852 | 3.971 | rộng và cao thêm 1 voxel, 20 màu |
| Bulldog xích | 160 | 312 | xích rộng hơn, nhiều chi tiết hơn |
| Bulldog tháp | 1.555 | 1.055 | gọn hơn (hẹp từ 10,8 xuống 8,9), màu đội 16% còn 12% |
| Bradley thân | 3.289 | 3.437 | thêm chi tiết, 28 màu |
| Bradley tháp | 590 | 601 | gần như giữ nguyên |

Đây là chỉnh nhẹ, chưa phải nâng mức chi tiết lên nhiều (tổng Bulldog ~5,3 nghìn, Bradley ~4 nghìn voxel). Đầu nòng (phía trước tháp) vẫn ở vị trí cũ nên `PrimaryFireFLH` giữ nguyên, nhưng cần xem lại khi bắn ở 8 hướng. Chưa chạy trong game.

## Cập nhật: hình ảnh V5 (lính và cameo)
Thay 13 file SHP trong `assets/usa_t1/`: sprite `usrngr`, `usthnt`, `usmtr` và 10 cameo (`ubdg`, `ubrd`, `umtr`, `urng`, `uthn`, mỗi loại thường `ic` và Elite `el`). INI giữ nguyên; số khung SHP không đổi (304, 304, 464) nên `UST1Seq` và `USMortarSeq` vẫn đúng.

- **Hướng nhìn:** V3 có thứ tự 8 hướng lệch so với lính gốc (nguyên nhân khả dĩ của hiện tượng "moonwalk"). V5 có mẫu nghiêng trái/phải của Ranger khớp lính gốc (khung 2–3 nghiêng trái, 6–7 nghiêng phải). Tank Hunter nhìn bằng mắt thì khớp mẫu, nhưng chưa kiểm chứng trong game.
- **Kích thước:** chiều cao đứng tăng 1–2 pixel (Ranger 27–29, Tank Hunter 28–32, Mortarman 23–27), vẫn thấp hơn Guardian GI gốc (29–32).
- Phương án `Bulldog_Close` (cameo Bulldog nhìn gần) chưa được dùng.
- Cần thử trong game: lính đi và bắn ở cả 8 hướng; biểu tượng trong thanh xây dựng, kể cả khi đơn vị cấp cao.

## Cập nhật: V6 (Ranger đội mũ) và Vehicle V7 (xe lớn hơn)
- **Sprite lính V6** (`usrngr`, `usthnt`, `usmtr`): Ranger có mũ bảo hiểm rằn ri mới. Mẫu nghiêng trái/phải khớp lính gốc; chiều cao đứng Ranger 27–31, Tank Hunter 28–33, Mortarman 23–28 (Guardian GI gốc 29–32). Số khung giữ nguyên.
- **Model xe V7** (`usbdg*`, `usbrd*`, 4 VXL và 1 HVA thay đổi): lớn hơn rõ rệt, nhiều voxel hơn.

| | V4 | V7 |
|---|---|---|
| Bulldog | ~5,3 nghìn voxel | **7.563** (thân 54×37×16, xích 41×33) |
| Bradley | ~4 nghìn voxel | **6.057** (thân 48×33×28) |

- **Điểm bắn (FLH) đã cập nhật** trong `mod/artmod.ini` cho khớp model lớn hơn: Bulldog `231,0,110` cho cả 4 vũ khí; Bradley pháo `83,0,131`, tên lửa phòng không `32,27,164`. Khớp từng giá trị với file `FLH_only.txt` của gói V7.
- Rules không đổi so với bản trước.
- Gói V6 còn kèm `MO_Optional` (model Cryo Tank, Apocalypse cho Mental Omega) và gói V7 có thư mục `MO`: **không dùng** cho mod này và không đưa vào repo.
- Cần thử: xoay tháp, bắn thẳng và chéo ở thường và Elite, cho xe đi qua cầu và đứng sát nhau, kiểm tra cả hai vũ khí của Bradley. Chưa đo FPS; xe nhiều voxel hơn có thể nặng hơn khi đông.

**Kết quả thử trong game:** người dùng xác nhận bộ binh đã hết "moonwalk" với sprite V6.

## Cập nhật: dựng lại sprite bộ binh (V7)
- Ba lính được render lại từ hình khối 3D bằng `tools/make_infantry.py`. Số khung, thứ tự khung và 8 hướng giữ nguyên nên `UST1Seq`, `USMortarSeq` không đổi.
- **Ranger:** đồ rằn ri, mũ coyote gắn kính nhìn đêm và tai nghe, áo giáp ba túi đạn, bộ đàm, đệm gối, bao súng, súng có ống giảm thanh.
- **Tank Hunter:** đồ xám xanh, mũ xám, kính bảo hộ, hai quả đạn dự phòng sau lưng. Ống phóng ngắn khoảng một phần ba và mảnh hơn một nửa; điểm bắn `73,20,110` thành `58,20,110`.
- **Mortarman:** rằn ri sa mạc, mũ tai bèo, tay áo xắn, ba lô lớn; khi đi vác ống cối trên lưng.
- Cameo giữ bộ vẽ tay cũ theo ý người dùng. `tools/make_infantry_cameo.py` render được bộ khác từ model lính, hiện không dùng.
- Chưa thử trong game.

### Làm dịu màu (`tools/calm_units.py`)
- Bulldog, Bradley: bớt lốm đốm, tông xám xanh trầm hơn, bánh và xích tối lại.
- Chỉ đổi màu và hướng sáng, hình khối và điểm bắn giữ nguyên. File trước khi đổi nằm ở commit `561e79f`. Chưa thử trong game.

## Bradley theo hệ IFV
Mọi chỉ số, 17 kiểu vũ khí và cách đổi tháp chép theo `[FV]` của game gốc (`Gunner=yes`, tháp chọn theo `IFVMode` của lính). Thay hoàn toàn pháo 25 mm, tên lửa phòng không riêng và kiểu `OpenTopped` trước đây. Các ghi chú cũ ở trên về hai vũ khí và lính tự bắn không còn áp dụng.

| Tháp | File | Lính |
|---|---|---|
| 0 tên lửa | `usbrdtur` | Xe trống |
| 1 súng | `usbrdtur1` | Ranger, PeaceTrooper, Mortarman, G.I., Conscript, SEAL, Tanya, Sniper, Flak Trooper |
| 2 cần sửa chữa | `usbrdtur2` | Engineer |
| 3 công nghệ cao | `usbrdtur3` | Tesla Trooper, Crazy Ivan, Yuri, Desolator, Chrono Legionnaire, Terrorist, Initiate, Virus |
| 4 bệ tên lửa nặng | `usbrdtur4` | Tank Hunter, Guardian GI |

- Khác IFV gốc: thêm tháp 4 (`TurretCount=5`, `GuardianTurretIndex=4`); IFV gốc dùng tháp 3 cho Guardian GI. Vũ khí vẫn là `CRMissileLauncher`.
- Thân và cả năm tháp dựng bằng `tools/make_bradley.py`; script in ra điểm bắn cho `artmod.ini`.
- Xác xe lúc nổ luôn hiện tháp 0.
- Chưa thử trong game.

## Humvee (ID `USHMV`)
Xe nhẹ Tier 1: nhanh nhất trong các xe Mỹ mới, tầm nhìn 9 ô, dùng trinh sát và diệt bộ binh. Chở 1 lính (bản 97; Humvee của Mental Omega chở 2), lính ngồi trong không bắn ra; xe nổ thì lính thoát được với tỉ lệ 50 / 65 / 80% theo cấp xe, như Mental Omega. Không cán lính. Xe đối xứng bên Châu Âu là Radar Truck, xem `EUROPE.md`.
- Trạm súng .50 điều khiển từ trong xe (không có xạ thủ trên nóc): 26 sát thương, nhịp 20, tầm 5,5; Elite 32, nhịp 16, tầm 6. Đầu đạn `USHMGWH` mạnh với bộ binh và xe nhẹ, còn 20 đến 30% với giáp nặng.
- Đủ bộ: VXL thân và tháp, cameo thường và Elite, tiếng súng `USHumveeAttack`, hai hoạt ảnh nổ `USHMVDIE`, `USHMVDI2`.
- Dựng lại: `python3 tools/make_humvee.py`, cameo bằng `tools/make_cameos.py`.

## Bản sửa theo lần thử trong game (dáng chạy, màu, súng)
- Ba lính Mỹ và PeaceTrooper đổi sang nhịp chạy 6 khung của lính gốc; các Sequence dời số khung theo (`FireUp=56`...). Vì vậy SHP và `artmod.ini` phải cập nhật cùng lúc.
- Bóng vẽ liền thân, màu phe ở vai, tay, gối. Khung cuối trong nửa đầu SHP là dáng nhảy dù không bóng (`Paradrop=`).
- Tank Hunter: ống phóng to hơn 1,35 lần (`GL` trong `tools/make_infantry.py`), FLH mới 76,20,114.

## Đơn vị Mỹ không còn dùng, và bỏ nằm bò
- America không xây được Mirage Tank (`MGTK`), Battle Fortress (`BFRT`), Prism Tank (`SREF`): `ForbiddenHouses=Americans`. Các nước Đồng minh khác giữ nguyên.
- AI: các đội hình dùng ba xe này trong `aimd.ini` là chung cho cả phe, nên AI Mỹ mất thêm lựa chọn cho tới khi có đội hình riêng.
- Mọi bộ binh chiến đấu có `Fearless=yes`: trúng đạn vẫn đứng, không nằm bò. Hệ quả: không còn được giảm sát thương khi nằm (`ProneDamage`). Dân thường giữ như gốc.

## Dựng lại hình Bulldog, Bradley, Humvee
Ba xe cũ bị lốm đốm khi thu về cỡ trong game, lệch hẳn với Linebacker và Skyhammer. Dựng lại từ đầu, giữ dáng, kích thước và chỉ số.
- Mảng giáp phẳng, gân ghép tối, màu phe gom thành vạch lớn: Bulldog ở má tháp, nòng và váy sườn; Bradley ở vạch hông và ống tên lửa; Humvee ở cửa, nắp máy và nắp sau.
- Bỏ sơn ô vuông của Humvee, cửa kính có viền tối. Bánh xe có rãnh và mâm riêng.
- Điểm bắn: Bulldog và Humvee giữ nguyên; Bradley đổi theo tháp mới.
- Dựng lại: `python3 tools/make_bulldog.py`, `tools/make_bradley.py`, `tools/make_humvee.py` với `<normals.json> assets/usa_t1`. Không chạy lại `calm_units.py` cho Bulldog và Bradley.
- Hoạt ảnh nổ của ba xe dựng lại bằng `tools/make_wrecks.py` cho khớp mẫu mới. Cameo dựng bằng `tools/make_cameos.py` (xem `WORKFLOW.md`).
- Ranger: đứng dang chân, súng đưa ra xa người và dài hơn, điểm bắn `96,10,135`.
- Chưa thử trong game.

## Dựng lại ba lính Mỹ theo tranh cameo (bản 103)
Ranger, Tank Hunter, Mortarman dựng bằng `tools/make_us_troops.py`; dáng đứng, nhịp chạy, thứ tự khung, hoạt ảnh chết và tư thế vẫn lấy từ `make_infantry.py` (Combat Medic không đổi).
- **Ranger:** mũ vải rằn gác kính trên trán, lộ mặt; đai đeo và túi đạn, chăn cuộn dưới ba lô; M4 có tay xách, băng đạn, ốp nòng.
- **Tank Hunter:** mũ xám có vạch màu phe dọc giữa, giáp vai màu phe, khăn cổ, ba quả đạn dự phòng. Ống phóng dài hơn (`GL = 1.5`; 23 lên 25 px, ống của Guardian GI trong Mental Omega 27 px), miệng bát giác, vòng vàng, kính ngắm. Điểm bắn `76,20,140` thành `83,20,140`.
- **Mortarman:** mũ sắt M1 thay mũ tai bèo, áo vải xắn tay, hai túi da, cối thép sẫm có vệt sáng và thanh giằng.
- **Cách tô:** mỗi điểm ảnh lấy một vật liệu chính thay vì trộn đều, mảnh bị che có viền tối, vải có nếp. Đo trên bảy hướng đứng so với G.I., Guardian GI, SEAL và Sniper của Mental Omega: màu phe 14 đến 19% (MO 12 đến 21%), sáng trung bình 56 đến 68 (MO 63 đến 83).
- Dựng lại: `python3 tools/make_us_troops.py <palette.json> assets/usa_t1`, thêm `draft` để dựng nhanh vài khung. Kiểm tra: `tests/test_us_troops.py`. Chưa thử trong game.

## Ranger và Tank Hunter hạ súng (bản 154)
Bấm D để hạ súng, bấm D lần nữa hoặc ra lệnh đi thì đứng dậy, như GI và Guardian GI. Khi hạ súng lính đứng yên.

| | Đứng | Hạ súng | Mental Omega đối chiếu |
|---|---|---|---|
| Ranger | 20 mỗi 18 khung hình, tầm 5,5 | 23 mỗi 18, tầm 6 | GI 15 mỗi 20 tầm 5, hạ súng 25 mỗi 20 tầm 5,5 |
| Tank Hunter | 54 mỗi 46, tầm 7 | 54 mỗi 42, tầm 7; xe không cán được | Guardian GI 40 mỗi 50 tầm 5, hạ súng 40 mỗi 35 tầm 6; xe không cán được |

- Mức tăng thấp hơn MO vì hai lính này lúc đứng đã mạnh hơn GI và Guardian GI. Bản thử đầu (25 mỗi 18; 54 mỗi 38 tầm 7,5) cho America thắng 5 trên 6 trận xe và lính, quá mốc MO (3 trên 6) nên đã bớt.
- **Hình:** nối thêm 84 khung sau khung nhảy dù (`Deploy` 12, `Deployed` 8, `DeployedFire` 48, `Undeploy` 16). Ranger quỳ trong ba lớp bao cát, Tank Hunter sau tám tấm chắn thép gập. Vòng che đứng yên, chỉ lính xoay. Bề rộng 24 đến 27 px (GI của MO 25 đến 29). Khung cũ giữ nguyên từng điểm ảnh.
- Số đo trận: `AUTO_TEST.md`. Kiểm tra: `tests/test_ban154.py`.
