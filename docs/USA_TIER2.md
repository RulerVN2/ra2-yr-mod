# America: Tier 2

## Apache (ID `USAPCH`): model V2, cách bay V3
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Orbital Uplink (ID `USORBT`) |
| Giá / máu / giáp | 1.350 / 310 / light |
| Vũ khí 1 | Súng máy, 4 viên một loạt, chỉ bắn bộ binh |
| Vũ khí 2 | 2 tên lửa từ hai cánh, bắn xe và công trình |
| Phòng không | Không có |

- Nguồn: gói `USA_Apache_V3`. Chỉ hai giá trị khác gói gốc:
  - `Prerequisite=GAWEAP` thành `GAWEAP,USORBT`.
  - `JumpjetClimb=22` thành `6`, bằng Kirov, để bay lên từ từ.
- War Factory mở mái là cơ chế có sẵn cho xe dùng locomotor jumpjet (Kirov, Nighthawk). Apache dùng cùng locomotor nên không cần sửa công trình.
- Chiếm Air Force Command của phe Đồng Minh khác (ID `GAAIRC`) không mở khóa Apache.
- File: 5 file trong `assets/usa_t2/`. Model 10.479 voxel, cánh quạt quay 12 khung.
- Cần Phobos (`CanTarget`, `SecondaryFireFLH.BurstN`).
- Chưa thử trong game. AI chưa biết sản xuất Apache (`aimd.ini` chưa sửa).

### Thay đổi ở V3 (chỉ rules; model, cameo, tên lửa giống V2)
- Bay theo mẫu Warhawk: `JumpjetSpeed` 30 lên 34, `JumpjetHeight` 500 lên 600, thêm `JumpjetAccel=12`, `JumpjetTurnRate=8`, `PitchSpeed=1.1`; `JumpjetCrash` 40 xuống 30.
- Vừa bay vừa bắn: `OpportunityFire`, `MobileFire`, cả 4 vũ khí có `OmniFire=yes` và `OmniFire.TurnToTarget=no` (Phobos). Đạn súng máy có thể lệch hướng nòng khi bay ngang.
- Vì `JumpjetClimb=6` mà độ cao tăng, thời gian lên hết độ cao dài hơn bản trước. Muốn đúng nguyên bản V3 thì đặt `22`.

### Làm dịu màu (`tools/calm_units.py`)
- Apache: sơn trắng đổi sang xám xanh cùng tông quân Mỹ; nền phù hiệu đại bàng đổi sang màu phe.
- Chỉ đổi màu và hướng sáng, hình khối và điểm bắn giữ nguyên. File trước khi đổi nằm ở commit `561e79f`. Chưa thử trong game.

## F-22 Raptor (ID `USF22`, bản laze `USF22L`)
Máy bay chính của Mỹ, thay Harrier (ID `ORCA`). Các nước Đồng minh khác vẫn dùng Harrier, Hàn Quốc vẫn dùng Black Eagle.

| Mục | F-22 | Harrier |
|---|---|---|
| Giá / máu | 1.400 / 170 | 1.200 / 150 |
| Một lượt bay | 2 tên lửa x 105 | 1 tên lửa x 150 |
| Lên xe hạng nặng | 210 | 150 |
| Lên công trình gỗ / thép / bê tông | 126 / 115 / 94 | 150 / 150 / 112 |
| Elite | 3 tên lửa x 140, tầm 8 | 300, tầm 9 |

- Có Laser Tech Center: máy bay tự đổi sang `USF22L`, thêm 2 phao laze trên vai. Bộ binh thì dùng laze (5 phát mỗi lượt, 45 sát thương, lan 1 ô), xe và công trình vẫn dùng tên lửa. Mỗi lượt tốn 1 đạn.
- Ở bản laze, tên lửa để 0% với bộ binh để game tự chọn laze; vì vậy tên lửa không còn gây sát thương lan cho lính.
- Cần Phobos: `Strafing.*`, `FireFLH.BurstN`, `ConvertN`.
- Model: `python3 tools/make_f22.py <normals.json> assets/usa_t2`. Màu thân hạ từ độ sáng 111 xuống 75 (bảng `DARK`) cho ngang các xe khác (50 đến 85). Dài 50 đơn vị, sải khoảng 36, vừa ô đỗ. Giọng nói và tiếng động cơ mượn của Harrier.
- Chưa thử trong game. AI chưa biết sản xuất F-22 (`aimd.ini` chưa sửa).

## Robot Tank của America (ID `USROBO`, laser `USROBOL`)
- Cần War Factory và Air Force Command. Không cần Robot Control Center để mua hay vận hành; America cũng không còn xây trạm đó (ID `GAROBO`). Các nước Đồng Minh khác giữ hệ thống gốc.
- Chỉ số thân xe theo Robot Tank gốc. Hình dựng mới từ đầu bằng `tools/make_robot_tank.py`, giữ ý tưởng của mẫu gốc: ba chân vuốt lơ lửng mũi màu phe, cổ quay, nòng dài, ăng ten. Bản pháo mắt xanh, bản laser mắt đỏ và nòng có vòng từ.
- Cameo `urobic` (`tools/make_robot_cameo.py`), hai hoạt ảnh nổ `USROBDIE`, `USROBDI2`.
- Có Laser Tech Center: pháo chính đổi thành laser, 60 sát thương, nhịp 50, tầm 6 (pháo cũ 65, nhịp 60, tầm 5), trúng tức thì, đánh được xe, lính và công trình.
- AI Mỹ không còn ra Robot Tank vì `aimd.ini` gốc gọi ID cũ.

## Combat Medic (ID `USCMED`)
Quân y đi cùng bộ binh. Ý tưởng, chỉ số và tranh cameo từ gói `USA_Combat_Medic`; hình trong trận dựng lại bằng `tools/make_infantry.py` cho cùng tỉ lệ, bóng và dáng chạy với Ranger.

| Mục | Giá trị |
|---|---|
| Mở khóa | Barracks + Armory (như Mortarman), chỉ nước Mỹ; xây Armory lần đầu được tặng 2 lính |
| Giá / máu / giáp / tốc độ | 450 / 130 / flak / 5 |
| Hồi máu | 12 máu mỗi 30 khung hình cho mọi bộ binh phe mình và đồng minh trong 2,5 ô; không tự hồi cho mình |
| Súng lục | 9 sát thương (Elite 12), tầm 3. Tự bắn bộ binh; xe và công trình chỉ bắn khi được ra lệnh, sát thương 10 đến 30% |
| Trong Bradley | Kiểu sửa chữa (`IFVMode=1`) như Engineer |

- Hồi máu tự động, vừa đi vừa hồi, nhiều Medic thì cộng dồn. Không hồi cho xe và công trình.
- Sửa so với gói gốc: gói gốc dùng `ExpireWeapon` trên hiệu ứng gắn sẵn với `Delays=0`. Theo mã nguồn Phobos 0.4.0.2 (`AttachEffectClass::HasExpired`), hiệu ứng loại này được làm mới chứ không hết hạn, nên không bao giờ hồi máu. Bản này dùng chuỗi: hoạt ảnh lặp `USCMFX` → `USCMTick` lên chính Medic → `USCMPulse` 1 khung hình → `USCMAid`.
- `USCMFX` (`tools/make_medic_fx.py`): hai dấu cộng xanh bay lên cạnh lính. Nó hiện theo nhịp, kể cả khi không có ai bị thương.
- Tư thế: xách túi cứu thương khi đứng và chạy, hai tay cầm súng khi bắn, quỳ mở túi (Idle1), gọi bộ đàm (Idle2), hai kiểu chết.
- Dựng lại: `python3 tools/make_infantry.py <pal.json> <out> usmed`, đổi tên thành `uscmed.shp`.
- Điểm bắn của Ranger và Tank Hunter nâng lên đúng đầu nòng (đo trên sprite).
- Chưa thử trong game. AI chưa biết sản xuất.
