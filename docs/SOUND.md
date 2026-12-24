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
