# Âm thanh vũ khí

- 135 tiếng, 371 file trong `assets/sound/`, tổng hợp hoàn toàn bằng `tools/make_sounds.py`. Không lấy mẫu từ game gốc hay Mental Omega, nên phát hành được.
- Tiếng súng có 2 đến 4 biến thể, tiếng động cơ 2, game chọn ngẫu nhiên và lệch cao độ nhẹ.
- Bảng `SOUNDS` trong script là nguồn duy nhất: hàm tạo tiếng, tên file, âm lượng, số tiếng cùng lúc. `mod/soundmod.ini` được sinh từ đó, không sửa tay.
- Dựng lại: `python3 tools/make_sounds.py assets/sound`. Chỉ một tiếng: thêm tên ở cuối, ví dụ `USAbramsAttack`.
- Ares đọc `.wav` từ thư mục game hoặc MIX, tên trong `Sounds=` không có đuôi file: https://ares-docs.readthedocs.io/zh-cn/latest/new/misc/looseaudiofiles.html. Định dạng dùng: mono, 22050 Hz, PCM 16-bit.
- INI âm thanh nền không có `[#include]`, nên `pack_mod.py` luôn xuất `soundmd.ini` đã trộn, kể cả bản dev.
- Bradley: tên lửa mặc định tách thành `USHover` (chỉ số y hệt `HoverMissile`) để có tiếng riêng. Vũ khí khi chở lính dùng chung với IFV nên giữ tiếng gốc.
- Chưa nghe thử trong game.

Support power của Orbital Uplink: `USOrbitalScan` (`uoscn1`) và `USTargetMark` (`uomrk1`), gọi bằng `SW.Sound`. Của Chrono Warshop: `EUChronoOverdrive` (`euovd1`) và `EUChronoRewind` (`eurwd1`). Force Shield: `EUShieldUp` (`eushu1`) khi bật, `EUShieldFade` (`eushf1`) khi sắp tắt.

## Giọng đơn vị
Bản 166: kíp xe M1 Abrams, 25 câu tiếng Anh do tác giả mod viết và tạo bằng giọng AI (gói `M1_Abrams_Voice_V3`), không lấy tiếng nào của game khác. Danh sách nằm ở `VOICES` trong `tools/make_sounds.py`.

| Nhóm | Số câu | Khi nào | Abrams của MO |
|---|---|---|---|
| `M1CrewSelect` | 6 | chọn xe | 6 |
| `M1CrewMove` | 6 | di chuyển | 6 |
| `M1CrewCannon` | 5 | lệnh bắn bằng pháo | 5 |
| `M1CrewMG` | 3 | lệnh bắn bằng súng máy đôi (`USM1`) | không có |
| `M1CrewLaser` | 5 | lệnh bắn bằng laser (`USM1L`) | 5 |


Bản 167: Linebacker và Skyhammer, 45 câu (gói `Linebacker_Skyhammer_V1` của tác giả mod, cùng cách làm).

| Xe | Chọn | Đi | Lệnh bắn |
|---|---|---|---|
| Linebacker (`USLBK`, `USLBKL`) | `CrewLBSelect` 6 | `CrewLBMove` 6 | `CrewLBGuns` 5 hoặc `CrewLBLaser` 5; `CrewLBMissile` 3 |
| Skyhammer (`USSKYH`) | `CrewSHSelect` 6 | `CrewSHMove` 6 | `CrewSHLaunch` 8 |

- Linebacker là xe Gattling: ra lệnh lúc dàn súng đang ở lượt pháo hoặc laser thì ra câu pháo hoặc laser, đang ở lượt tên lửa thì ra `CrewLBMissile` (đã thu trong game). Xe Gattling của MO chỉ dùng một nhóm lệnh bắn.
- `VoiceSecondaryWeaponAttack` là khóa của Ares, MO cũng dùng: https://ares-docs.readthedocs.io/en/latest/bugfixes/type1/firingvoicesandveterancy.html
- `Volume=85` như giọng game gốc và MO. Độ to đo được -14,6 dB (Abrams) và -14,1 dB (Linebacker, Skyhammer), MO -14,7 dB. Khoảng lặng trước câu cắt từ khoảng 50 còn khoảng 10 ms bằng `tools/trim_voice.py` (MO 0 đến 40 ms).
- Đã thu tiếng game thật bằng PulseAudio trong máy ảo rồi so với từng file: chọn, đi, bắn pháo, bắn lính bằng súng máy và bằng laser đều ra đúng nhóm.

## So với Mental Omega
Đo 485 vũ khí của MO 3.3.6 (đọc `soundmo.ini` và tiếng thật chỉ để lấy số liệu, không dùng lại mẫu nào). Trung vị:

| | MO | Bản cũ của mình | Bản này |
|---|---|---|---|
| Năng lượng dưới 150 Hz, vũ khí nhẹ (súng máy, rocket, laser) | 47 đến 51% | 0 đến 14% | 21 đến 42% |
| Năng lượng dưới 150 Hz, pháo | 58 đến 62% | 32 đến 54% | 46 đến 58% |
| Thời gian vang tới -20 dB | 0,6 đến 0,9 giây | 0,14 đến 0,5 (pháo lớn 0,85) | 0,2 đến 0,7 (pháo lớn 1,0) |
| Chênh độ to, súng trường và pháo lớn nhất | khoảng 4 dB giữa nhóm nhẹ và nhóm nặng, từng cặp có thể hơn 8 dB | 2 dB | 6 dB |
| Tiếng động cơ | 125 tiếng cho 153 xe | Bulldog, Abrams, Linebacker dùng chung | mỗi xe chính một tiếng |
| Tiếng khi trúng đạn nặng (`DamageSound`) | có, 7 biến thể | không | có, 4 biến thể |

Quy tắc khi làm tiếng mới:
1. **Cú đấm trầm + thân + tiếng vang.** Dùng `weigh(k, x, low, tail, hits)`: `low` là phần trầm cần đạt, `tail` là độ vang, `hits` là lúc từng viên nổ. Loa nhỏ không phát được dải trầm, nên giữ phần trầm thấp hơn MO một chút và để nhiều dải giữa.
2. **Chia bậc âm lượng theo sức mạnh**, không để mọi súng to như nhau: súng cá nhân, rocket, pháo, pháo lớn. Chỉnh bằng `Volume` trong bảng `SOUNDS`.
3. **Lệch cao độ** (`FShift`): pháo ±10, súng liên thanh ±6, laser ±5.
4. **Đặc điểm nhận dạng phải nghe rõ**: tiếng lên đạn của shotgun đến sau khi tiếng nổ đã lắng, không chìm vào trong.
5. **Laser** có luồng nóng trầm đi kèm, không chỉ là một tiếng "chíu" trượt.
6. **Động cơ** phát một lần khi xe chạy: `Control=random predelay`, `Delay=0 400`, `Priority=low`, nhỏ hơn mọi tiếng súng.
7. Vũ khí công thành và pháo lớn nhất đặt `Range=15` để nghe được từ xa hơn.

`tests/test_sounds.py` canh phần trầm và thứ bậc to nhỏ.

## Bản 174: giọng Mỹ và cờ Nga (gói của chủ mod)

16 đơn vị Mỹ có giọng riêng (giọng AI, lời ở `docs/USA_VOICE_LINES.csv`) và tiếng vũ khí mới `VShot*`. `VX*Fx` gắn qua `ActivateSound`; khoá này game chỉ phát khi đơn vị được kích hoạt lại nên hầu hết có thể không nghe thấy. `VShot14` để dành (thêm `Report=VShot14` vào `[Robogun]` nếu muốn, sẽ đổi cả bên Pacific).
Cờ Nga: `assets/factions/russvi.pcx` và `Russiaicon.png`, dựng lại bằng `sh tools/russia_flag.sh` (sau khi vẽ lại theme launcher).

## Bản 175: thêm 76 câu cho lính Mỹ

Ranger và Tank Hunter: 5 chọn, 5 di chuyển, 4 tấn công, 2 bị bắn, 3 chết. Chín đơn vị thường dùng: 4 / 4 / 4. Lời ở `docs/USA_VOICE_LINES_BOSUNG.csv`.
