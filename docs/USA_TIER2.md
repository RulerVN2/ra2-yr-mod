# America: Tier 2

> Máu, giáp, giá và tầm bắn từ bản 64: xem `ARMOR.md`.

## Apache (ID `USAPCH`): model V2, cách bay V3
| Mục | Giá trị |
|---|---|
| Nơi sản xuất | Allied War Factory |
| Mở khóa | War Factory + Orbital Uplink (ID `USORBT`) |
| Giá / máu / giáp | 1.350 / 310 / light |
| Vũ khí 1 | Súng máy, 4 viên một loạt, chỉ bắn bộ binh |
| Vũ khí 2 | 2 tên lửa x 48 (bản 99, cũ 70) từ hai cánh, chuyên bắn xe; bắn công trình yếu |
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

- Có Laser Tech Center: máy bay tự đổi sang `USF22L`, thêm 2 phao laze trên vai. Bộ binh thì dùng laze (5 phát mỗi lượt, 45 sát thương, lan 1 ô), xe và công trình dùng tên lửa, mỗi quả kèm một tia laser (`LASER.md`). Mỗi lượt tốn 1 đạn.
- Ở bản laze, tên lửa để 0% với bộ binh để game tự chọn laze; vì vậy tên lửa không còn gây sát thương lan cho lính.
- Cần Phobos: `Strafing.*`, `FireFLH.BurstN`, `ConvertN`.
- Model: `python3 tools/make_f22.py <normals.json> assets/usa_t2`. Màu thân hạ từ độ sáng 111 xuống 75 (bảng `DARK`) cho ngang các xe khác (50 đến 85). Dài 50 đơn vị, sải khoảng 36, vừa ô đỗ. Giọng nói và tiếng động cơ mượn của Harrier.
- Chưa thử trong game. AI chưa biết sản xuất F-22 (`aimd.ini` chưa sửa).

## Robot Tank của America (ID `USROBO`, laser `USROBOL`)
- Cần War Factory và Air Force Command. Không cần Robot Control Center để mua hay vận hành; America cũng không còn xây trạm đó (ID `GAROBO`). Các nước Đồng Minh khác giữ hệ thống gốc.
- Chỉ số thân xe theo Robot Tank gốc. Hình dựng mới từ đầu bằng `tools/make_robot_tank.py`, giữ ý tưởng của mẫu gốc: ba chân vuốt lơ lửng mũi màu phe, cổ quay, nòng dài, ăng ten. Bản pháo mắt xanh, bản laser mắt đỏ và nòng có vòng từ.
- Cameo `urobic` (PCX `usrobic`, `tools/make_cameos.py`), hai hoạt ảnh nổ `USROBDIE`, `USROBDI2`.
- Có Laser Tech Center: pháo chính đổi thành laser, 80 sát thương, nhịp 50, tầm 6 (pháo cũ 65, nhịp 60, tầm 5), tức mỗi giây gây hơn khoảng 40% lên xe hạng nặng, trúng tức thì, đánh được xe, lính và công trình.
- AI Mỹ không còn ra Robot Tank vì `aimd.ini` gốc gọi ID cũ.

## Combat Medic (ID `USCMED`)
Quân y đi cùng bộ binh, hồi máu bằng tia đỏ theo cách của Mental Omega, vẫn có súng lục tự vệ. Ý tưởng và tranh cameo từ gói `USA_Combat_Medic`; hình trong trận dựng bằng `tools/make_infantry.py`.

| Mục | Giá trị |
|---|---|
| Mở khóa | Barracks + Armory (như Mortarman), America và European Coalition; xây Armory lần đầu được tặng 2 lính |
| Giá / máu / giáp / tốc độ | 450 / 130 / flak / 5, tự hồi máu |
| Hồi máu | 20 máu mỗi 30 khung hình cho bộ binh phe mình và đồng minh bị thương trong 3 ô; vừa đi vừa hồi, nhiều Medic thì cộng dồn |
| Hình và tiếng | Mỗi người bị thương có một tia đỏ nối với Medic, kèm tiếng `USMedicHeal`. Không ai bị thương thì không có gì |
| Súng lục | 9 sát thương (Elite 12), tầm 3. Tự bắn và bắn trả bộ binh; xe và công trình chỉ bắn khi được ra lệnh |
| Trong Bradley và IFV | Xe tự hồi máu bộ binh: 50 máu mỗi 25 khung hình, từng người một, tầm 5 (ô vũ khí 13, `IFVMode=12`) |

- Khác MO ở một điểm: Medic của MO không có súng và hồi máu bằng chính vũ khí của mình. Vũ khí hồi máu có sát thương âm, và game coi đơn vị có sát thương trung bình âm là lính chữa, chỉ tìm đồng đội chứ không tự bắn địch. Vì vậy súng lục là vũ khí chính, còn hồi máu chạy bằng chuỗi hiệu ứng riêng.
- Chuỗi hiệu ứng (đối chiếu mã nguồn Phobos 0.4.0.2): `USCMFX` trong suốt đếm nhịp → `USCMTick` → `USCMPulse` → `USCMAid` hồi máu quanh Medic. Ai chưa đầy máu thì nhận `USCMCare` → `USCMLink` → `USCMBeam` (tia nối về Medic).
- Đừng xóa `uscmfx.shp` hay dòng `Animation=USCMFX`: hình trong suốt nhưng nó giữ nhịp hồi máu.
- `ImmuneToCrit=yes` để Medic không tự chiếu tia vào mình. Medic đứng cạnh nhau vẫn hồi máu cho nhau, chỉ là không hiện tia.
- Tư thế: xách túi cứu thương khi đứng và chạy, hai tay cầm súng khi bắn, quỳ mở túi (Idle1), gọi bộ đàm (Idle2), hai kiểu chết.
- Dựng lại: `python3 tools/make_infantry.py <pal.json> <out> usmed`, đổi tên thành `uscmed.shp`.
- Điểm bắn của Ranger và Tank Hunter nâng lên đúng đầu nòng (đo trên sprite).
- Chưa thử trong game. AI chưa biết sản xuất.
