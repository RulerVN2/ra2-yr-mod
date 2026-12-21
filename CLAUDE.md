# Quy tắc cho AI làm việc trong repo này

- Trả lời bằng tiếng Việt.
- Mod chạy trên Yuri's Revenge 1.001 (bản Steam) với **cả Ares và Phobos**. Được dùng key của cả hai khi thiết kế.
- INI nền đặt trong `base/` (không commit). Phần của mod nằm trong `mod/`, nạp bằng `[#include]` + `+=`.
- Không đưa lên repo công khai: file game gốc, `.mix`, INI của Mental Omega, PB_LAB hay người khác.
- Mỗi lần sửa chạy `python3 tools/ra2lint.py ...` và `python3 -m unittest discover -s tests`. Lỗi mới lặp lại thì thêm luật và test.
- Không chạy được game ở môi trường AI; người dùng thử bằng map test và báo log.
