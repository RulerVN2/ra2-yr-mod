# Âm thanh vũ khí

- 25 tiếng, 77 file trong `assets/sound/`, tổng hợp hoàn toàn bằng `tools/make_sounds.py`. Không lấy mẫu từ game gốc hay Mental Omega, nên phát hành được.
- Mỗi tiếng có 3 đến 4 biến thể, game chọn ngẫu nhiên và lệch cao độ nhẹ.
- Bảng `SOUNDS` trong script là nguồn duy nhất: hàm tạo tiếng, tên file, âm lượng, số tiếng cùng lúc. `mod/soundmod.ini` được sinh từ đó, không sửa tay.
- Dựng lại: `python3 tools/make_sounds.py assets/sound`. Chỉ một tiếng: thêm tên ở cuối, ví dụ `USAbramsAttack`.
- Ares đọc `.wav` từ thư mục game hoặc MIX, tên trong `Sounds=` không có đuôi file: https://ares-docs.readthedocs.io/zh-cn/latest/new/misc/looseaudiofiles.html. Định dạng dùng: mono, 22050 Hz, PCM 16-bit.
- INI âm thanh nền không có `[#include]`, nên `pack_mod.py` luôn xuất `soundmd.ini` đã trộn, kể cả bản dev.
- Bradley: tên lửa mặc định tách thành `USHover` (chỉ số y hệt `HoverMissile`) để có tiếng riêng. Vũ khí khi chở lính dùng chung với IFV nên giữ tiếng gốc.
- Shotgun (PeaceTrooper) bản 2: bản đầu là tiếng súng nhỏ nhất đội (RMS -11,7 dB, tắt sau 0,08 giây). Bản mới -8,6 dB, dài gấp đôi, thêm thân trầm và tiếng dội; ngang mức pháo Bulldog. Khi làm tiếng mới, giữ RMS 100 ms của súng trong khoảng -8 đến -10 dB.
- Chưa nghe thử trong game.

Support power của Orbital Uplink: `USOrbitalScan` (`uoscn1`) và `USTargetMark` (`uomrk1`), gọi bằng `SW.Sound`.
