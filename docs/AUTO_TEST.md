# Chạy game thật trong máy ảo Linux

Đã thử ngày 24/12/2026 trên Ubuntu 24.04: `gamemd.exe` 1.001 + Syringe 0.7.2.0 + CnCNet Spawner vào được trận skirmish và chạy đủ 45 giây.
Cùng ngày, bản 124: **chạy được cả mod với Ares 3.0p1 + Phobos 0.4.0.2**, bấm được thanh bên và support power bằng `xdotool`.

## Cài
```bash
dpkg --add-architecture i386 && apt-get update
```
```bash
apt-get install -y --no-install-recommends wine wine32:i386 xvfb openbox x11-utils imagemagick xdotool
```

## Thư mục game cần có
- Từ bản game của người dùng: `gamemd.exe`, `ra2.mix`, `ra2md.mix`, `language.mix`, `langmd.mix`, `multi.mix`, `multimd.mix`, `binkw32.dll`, `blowfish.dll`, `Syringe.exe`, `Ares.dll`, `Phobos.dll`, `CnCNet-Spawner.dll`.
- `ddraw.dll` là cnc-ddraw (có trong CnCNet client mod base), `ddraw.ini` đặt `renderer=gdi`, `windowed=true`, `fullscreen=false`.
- `RA2MD.INI` **không** có `Video.Windowed=yes`: game đòi mặt vẽ 16-bit và sẽ báo `TXT_INVALIDMODE`.
- `spawn.ini`, `spawnmap.ini` và nội dung bản dev của mod.

Không đưa file nào ở trên vào repo.

INI nền (`rulesmd.ini`, `artmd.ini`) phải có `+=rulesmod.ini` / `+=artmod.ini` trong `[#include]`. Thiếu thì game vẫn chạy nhưng **không có** đơn vị nào của mod, chỉ thấy cảnh báo `Failed to parse` hàng loạt.

Thiếu `ra2.mix` vẫn thử được phần lớn: đặt MIX rỗng 10 byte và bảng màu thay thế cho file nào `debug.log` hoặc Wine báo thiếu. Màu mặt đất, khung thanh bên và hình gốc của RA2 khi đó sai hoặc mất; xe, lính, nhà, hiệu ứng và cameo của mod vẫn đúng.

## Chạy
`bash tools/run_in_wine.sh <thư mục game> <thư mục ảnh> [số giây] [cách mấy giây]`. Văng thì in địa chỉ và trả mã 1, trận kết thúc sớm trả mã 2. Cuối cùng in mọi dòng `Failed to parse` trong `debug.log`: **đây là chỗ bắt lỗi chính tả INI mà lint không thấy**.

`python3 tools/wine_battle.py` dựng trận thử: chọn xe, lính, nhà, mỗi đơn vị có bia đứng trước mặt; `--powers` cho mọi support power sẵn sàng ngay.

## Bấm chuột
- Bấm vào đơn vị rồi bấm vào mục tiêu là ra lệnh được như người chơi.
- Cửa sổ game ở (112, 84) trên màn hình ảo 1024x768. Cameo: cột x = 796 và 860, hàng đầu y = 336, mỗi hàng cách 50.
- Giữ chuột 0,15 giây (`mousedown`, chờ, `mouseup`); bấm thử hai lần xuống bản đồ trước vì cú đầu chỉ lấy focus.
- Có sân bay thì thanh bên mở tab máy bay. Phím `w` chuyển sang tab phòng thủ, nơi để support power.
- Chạy ba trận cùng lúc trên 4 nhân thì mất khoảng 38 giây mới vào trận; một trận thì khoảng 15 giây.

## Bản 124 đã thử
| Nội dung | Kết quả |
|---|---|
| 25 xe, 12 lính, 15 công trình của mod trong trận | hiện hình, bắn được, không văng |
| Xác xe, cháy, phóng xạ, đóng băng của Chrono Tank, laser Abrams | đúng |
| Bogatyr | phát thứ 4 bắn đôi, đo trên phim: khung 40, 100, 159 |
| Support power của Mỹ, Châu Âu, Nga, Latin, Đông Âu | mọi nút bấm đều kích hoạt |
| Colibri trước và sau khi sửa | trước: nằm im dưới đất khi gặp xe; sau: cất cánh xả súng. Napalm vào nhà đúng ở cả hai |
| AI: ba trận 4 bên | chạy tới lúc người chơi đứng yên bị diệt (khoảng 120 đến 330 giây máy thật), không văng; AI Nga, Latin, Đông Âu có dùng quân mới |
| Lỗi tìm ra | `CanTarget=building` (Colibri), `ROWreckFlash` chưa đăng ký |

## Bẫy đã gặp
- Địch không còn quân thì trận kết thúc ngay, màn hình đen: không phải văng.
- AI không có Construction Yard thì bán hết nhà; đừng dùng xe MCV của AI làm bia vì nó sẽ đem đi dựng.
- Thiếu `/run/user/0`: Wine văng ngay (`free(): invalid pointer`).
- Không có trình quản lý cửa sổ: phím không vào game.
- File rời cạnh `gamemd.exe` được đọc trước file cùng tên trong MIX, nên một MIX rỗng sẽ che mất MIX thật.
