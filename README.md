# ra2-yr-mod

Mod cho **Command & Conquer: Red Alert 2 – Yuri's Revenge** (chạy trên Ares + Phobos), làm theo kiểu Mental Omega.

> Repo này **chỉ chứa phần của mod và công cụ**. Dữ liệu game gốc (EA), file `.mix` và nội dung mod của người khác **không** được đưa lên đây.

## Cấu trúc
| Thư mục | Nội dung |
|---|---|
| `mod/` | Phần INI của mod, nạp thêm vào bộ INI nền bằng `[#include]` |
| `assets/` | SHP, VXL, HVA của các đơn vị mod (`assets/usa_t1/`, `assets/allied/`, `assets/pacific/`, `assets/fx/`, `assets/usa_t2/`, `assets/usa_t3/`, `assets/soviet/`, `assets/yuri/`) |
| `launcher/` | Cấu hình và giao diện cho client kiểu Mental Omega, dựng trên CnCNet client (xem `docs/CLIENT.md`) |
| `client/` | Client thử mod: chọn cấu hình rồi vào thẳng trận (xem `docs/TEST_CLIENT.md`) |
| `tools/ra2lint.py` | Script kiểm tra tĩnh INI (không cần chạy game) |
| `tests/` | Test cho script kiểm tra |
| `docs/` | Quy trình làm việc, ghi chú |
| `base/` | **Bạn tự đặt** bộ INI nền ở đây (đã được `.gitignore`, không bị đẩy lên) |

## Bắt đầu
1. Copy cả thư mục game Steam sang chỗ riêng (vd `D:\RA2Dev`). Không sửa thư mục Steam.
2. Cài Ares, Syringe, Phobos; cho game chạy được ở chế độ cửa sổ.
3. Đặt `rulesmd.ini`, `artmd.ini` (và các INI nền khác) vào `base/`.
4. Kiểm tra: `python3 tools/ra2lint.py --rules base/rulesmd.ini --art base/artmd.ini --overlay-rules mod/rulesmod.ini --overlay-art mod/artmod.ini`
5. Nạp mod vào game: thêm hai dòng này dưới `[#include]` trong `rulesmd.ini` / `artmd.ini` của thư mục dev rồi chép file `mod/` vào cạnh nó:
   - rules: `+=rulesmod.ini`
   - art: `+=artmod.ini`
6. Chép mọi file trong các thư mục con của `assets/` cạnh `gamemd.exe`, vào skirmish chọn America và xác nhận 4 đơn vị mới (xem `docs/USA_TIER1.md`).

## Thử nhanh bằng client
Chép `client/TestClient.bat` ra cạnh `gamemd.exe`, các file còn lại của `client/` vào thư mục `_mod_client`, rồi mở `TestClient.bat`. Chi tiết: `docs/TEST_CLIENT.md`.

## Đóng gói phát hành
`python3 tools/pack_mod.py --base base --out dist` tạo bản file rời và bản `.mix`. Chi tiết: `docs/PACKAGING.md`.

## Quy trình
Mỗi lần sửa: chạy `ra2lint` -> thử trong game -> nếu lỗi, dán log + ảnh chụp cho Claude. Chi tiết: `docs/WORKFLOW.md`.
