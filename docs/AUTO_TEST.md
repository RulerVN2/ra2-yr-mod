# Chạy game thật trong máy ảo Linux

Đã thử ngày 24/12/2026 trên Ubuntu 24.04: `gamemd.exe` 1.001 + Syringe 0.7.2.0 + CnCNet Spawner vào được trận skirmish và chạy đủ 45 giây.
**Chưa thử** với Ares và Phobos, và chưa xác nhận ra lệnh cho đơn vị bằng chuột.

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

## Chạy
`bash tools/run_in_wine.sh <thư mục game> <thư mục ảnh> [số giây] [cách mấy giây]`. Có `except.txt` thì in địa chỉ văng và trả mã 1.

## Bẫy đã gặp
- Thiếu `/run/user/0`: Wine văng ngay (`free(): invalid pointer`).
- Không có trình quản lý cửa sổ: phím không vào game.
- File rời cạnh `gamemd.exe` được đọc trước file cùng tên trong MIX, nên một MIX rỗng sẽ che mất MIX thật.
