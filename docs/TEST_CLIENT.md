# Client thử mod

Client nhỏ để chọn cấu hình bên ngoài rồi vào thẳng trận, không qua menu của RA2. Chỉ dùng khi phát triển, không nằm trong bản phát hành.

## Cài
1. Đặt `TestClient.bat` cạnh `gamemd.exe`, các file còn lại trong `client/` vào thư mục `_mod_client`. ZIP dev đã xếp sẵn như vậy.
2. Mở `TestClient.bat`. Lần đầu nó biên dịch `TestClient.cs` bằng bộ biên dịch C# có sẵn trong Windows (.NET Framework 4), nên không cần tải file `.exe` nào.
3. Bấm **Cài Spawner** một lần. Client tải `CnCNet-Spawner.dll` 0.0.0.17 (GPL-3) từ trang phát hành chính thức `CnCNet/yrpp-spawner` và đối chiếu mã SHA-256. Nếu tải lỗi: tự tải bản `CnCNet-Spawner-v0.0.0.17.zip` (không phải bản CnCNetYR hay Hardened), chép DLL cạnh `gamemd.exe`.

**Không dùng Spawner 0.0.0.18 với Syringe 0.7.3**: bấm Esc trong trận là văng. Bản này móc vào `004F11DC`, đúng một lệnh `CALL 00622B50` của hộp thoại Options. Syringe 0.7.3 chép nguyên lệnh sang vùng nhớ khác mà không sửa địa chỉ tương đối, nên game nhảy vào vùng trống (`EIP 06201995` = `060D0026` + `00622B50` - `004F11E1`). Client thấy cặp này thì tự đổi về 0.0.0.17. SyringeEx có sửa địa chỉ nên không cần đổi.

## Ngôn ngữ
Nút **English / Tiếng Việt** ở đầu cửa sổ đổi cả giao diện, giữ nguyên lựa chọn và được nhớ cho lần sau. Trong mã, mỗi câu viết `L.S("tiếng Việt", "English")`; `tests/test_client.py` báo lỗi nếu sót bản tiếng Anh.

## Các nút
| Nút | Việc |
|---|---|
| Vào trận | Đóng trận cũ nếu còn, ghi `spawn.ini` + `spawnmap.ini`, chạy `Syringe.exe "gamemd.exe" -SPAWN -LOG` (thêm `-win` nếu chọn cửa sổ) |
| Đóng game | Tắt `gamemd.exe` |
| Mở menu game | Chạy game theo cách thường, có menu |
| Cập nhật mod | Tải nhánh `main`, chỉ thay file đã đổi (gói gọn thì thay ngay trong `expandmd50.mix`, phải đóng game trước), cất bản cũ vào `_mod_client/backup`. Không đụng `ltnk*` và `ggi.shp`. `soundmd.ini`, `aimd.ini` và `test.ini` được trộn thêm phần của mod, giữ phần còn lại |
| Gói báo lỗi | Gom log, `except.txt`, 4 ảnh chụp mới nhất, `spawn.ini`, phiên bản DLL vào `_mod_client/bao_loi`. Tên tài khoản Windows trong log được thay bằng `USER`; không kèm `.dmp` |

## Màn hình
Trước bản 81, game luôn chạy với `-win` nên chỉ là một cửa sổ đúng bằng độ phân giải trong `RA2MD.INI` (có máy là 800x600), nằm ở góc trên bên trái. Nay mặc định là toàn màn hình; `choi.bat` cũng vậy.

| Lựa chọn | Việc |
|---|---|
| Toàn màn hình | Không dùng `-win`. Bản Steam có sẵn DDrawCompat, tự phóng game vừa màn hình và Alt+Tab được |
| Cửa sổ phủ kín | `-win`, `Video.Windowed=yes`, `NoWindowFrame=yes` (thẻ của CnCNet Spawner), cửa sổ bằng cả màn hình |
| Cửa sổ có viền | `-win`, cửa sổ lớn nhất vừa vùng làm việc |

**Cỡ hình** To / Vừa / Nhỏ chọn độ phân giải cao khoảng 768 / 900 / 1080 cùng tỉ lệ với màn hình: số càng thấp, xe và lính càng to. "Giữ như trong game" không đụng `ScreenWidth`, `ScreenHeight`.

## Ba chế độ
- **Thao trường**: map phẳng tự sinh, đặt sẵn công trình, quân và bia đã chọn. Dùng chủ sở hữu `<Player @ A>` / `<Player @ B>` của Phobos.
- **Skirmish**: map phẳng 110 x 110, hai bên từ MCV.
- **Map có sẵn**: dùng bản sao của file `.map`, `.yrm`, `.mpr`.

"Địch: Đứng yên" ghi `[IQ]` cao hơn mức AI và tắt AI trigger, chỉ trong trận đó. "Xây nhanh" ghi `BuildSpeed=.02`.

## Trong trận
`mod/dev/test.ini` có các nút trên thanh bên: Cheat, US Base (đổi thành EU Base khi chơi Châu Âu), US Army, EU Army, Target Dummies. Chơi nước Soviet thì có thêm Soviet Base và Soviet Army. Bia do nút thả ra thuộc nhà trung lập nên phải giữ Ctrl để bắn.

## Ghi chú
- Chọn phe Châu Âu thì khung Quân mình đổi sang ba mục `EU.*`; lựa chọn của mỗi phe được nhớ riêng. Các nước khác dùng danh sách của Mỹ.
- Danh sách đơn vị: `client/units.ini`. Thêm đơn vị vào đây thì thêm cả vào `test.ini` (`tests/test_client.py` kiểm tra).
- Client đặt `QuickExit=yes` trong `RA2MD.INI` để Alt+F4 thoát ngay; bản gốc cất ở `_mod_client/RA2MD.INI.goc`.
- Đã kiểm bằng Mono trên Linux: giao diện, map (giải nén, chồng lấn), cập nhật, báo lỗi. **Chưa chạy với game thật.**
