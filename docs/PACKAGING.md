# Đóng gói mod

`tools/pack_mod.py` tạo ba bản từ cùng một nguồn:

```bash
python3 tools/pack_mod.py --base base --out dist --extra <thư mục chứa ltnk* và ggi.shp>
```

| Bản | Nội dung | Dùng khi |
|---|---|---|
| `dist/gon/` | Khoảng 11 mục: `expandmd50.mix` (hình, model, cameo, tiếng), INI để rời, `.bat`, `_mod_client/` | Gửi cho người chơi thử (từ bản 160) |
| `dist/dev/` | File rời, INI nạp bằng `[#include]` | Thử hằng ngày |
| `dist/release/` | `expandmd50.mix` (hình, model, cameo), `expandmd51.mix` (INI đã trộn) | Phát hành |

- INI trong MIX đã trộn sẵn: bộ nền + file mở rộng + `rulesmod.ini` / `artmod.ini` thành một file. Tài liệu Ares không nói rõ include có đọc được trong MIX hay không nên không dựa vào đó. `test.ini` bị bỏ.
- Số 50, 51 tránh `expandmd01.mix` của game và `expandmd02` đến `04.mix` của YRStandard-INI.
- File rời được ưu tiên hơn MIX. `chuyen-sang-mix.bat` cất file rời vào `_file_roi`, `hoan-tac.bat` trả lại.
- Ai từng cài bản file rời phải chạy `don-file-cu.bat` một lần, nếu không file cũ che mất MIX. Nó chỉ dời các tên có trong `_mod_client/file_cu.txt` sang `_file_cu`, không xoá. `choi.bat` và `TestClient.bat` tự gọi nó khi còn `usbdgic.pcx`.
- Nút Cập nhật mod thấy `expandmd50.mix` thì thay file ngay trong MIX. `_mod_client/mix.txt` ghi tên file của repo, nên `ltnk*` và `ggi.shp` được giữ lại.
- Xem bên trong một MIX: `python3 tools/pack_mod.py --list expandmd50.mix`.
- `dist/` và `*.mix` không được đưa lên repo: có INI nền của người khác và model sửa từ game gốc.
- Bản phát hành vẫn cần để cạnh: `expandmd02` đến `04.mix`, `ra2md.csf`, `stringtable*.csf`, `game.fnt` của bộ nền; Ares, Phobos, Syringe. Xin phép hoặc ghi nguồn theo điều kiện của từng bên.
- Đã chạy trong Wine: thanh xây dựng của bản gọn giống hệt bản file rời.
