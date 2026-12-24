# Client kiểu Mental Omega (từ ban 83)

Dựng trên **CnCNet client** (GPL-3), cùng loại client mà Mental Omega dùng. Kho mã này chỉ giữ phần của mod: cấu hình, giao diện tự vẽ, bản dịch, tuỳ chọn thử nghiệm (`launcher/`). File chạy và bản đồ lấy từ bộ gốc `Starkku/cncnet-client-mod-base` lúc đóng gói, không đưa lên kho.

## Cài
1. Thư mục game là bản Yuri's Revenge **đã cài mod** (có Ares, Phobos, Syringe).
2. Giải nén gói client vào cạnh `gamemd.exe`, chọn chép đè nếu được hỏi.
3. Mở `YRLauncher.exe`. Cần .NET Framework 4.8 (Windows 10 và 11 bản mới có sẵn).

Bấm **Save** trong Options thì client chép bộ dựng hình đã chọn (mặc định CnC-DDRAW) đè lên `ddraw.dll`. Muốn giữ `ddraw.dll` của Steam thì cất một bản trước. Mục "Default" bị bỏ vì nó **xoá** `ddraw.dll`.

Nếu có `cncnet5.dll` trong thư mục game thì client báo xung đột: file đó và `CnCNet-Spawner.dll` cùng móc một chỗ.

## Có gì
| Phần | Ghi chú |
|---|---|
| Giao diện | Soviet, Allied, Eastern Bastion. Đổi ở Options, Client Theme |
| Ngôn ngữ | English, Tiếng Việt. Tự theo Windows, đổi ở Options |
| Sáu phe + Yuri | United States, European Coalition, Pacific Coalition, Russia, Eastern Bastion, Latin Union |
| Test Range | Mở Test Client cũ: thao trường dựng sẵn, chọn từng đơn vị |
| Update Mod, Bug Report | Gọi Test Client với `update`, `report`. Cập nhật mod cũng cập nhật cả giao diện client |

Phe chỉ **mượn tạm chỗ của một nước trong game**: Americans, Germans, Alliance, Russians, Africans, Confederation. Điều đó không nói gì về các nước thật (xem `docs/FACTIONS.md`).

### Tuỳ chọn thử nghiệm trong sảnh
| Ô | Làm gì | File trộn vào bản đồ |
|---|---|---|
| Test Buttons | Tắt thì mất các nút thả tiền, căn cứ, quân, bia | `NoTestButtons.ini` (trộn khi **tắt**) |
| Idle AI | Máy đứng yên | `IdleAI.ini` |
| Fast Build | Xây gần như tức thì | `FastBuild.ini` |
| Fast Support Powers | Mọi sức mạnh hồi sau nửa phút | `FastPowers.ini` |
| Reveal Map | Mở cả bản đồ | `RevealMap.ini` |

Các tuỳ chọn này áp cho **cả hai bên**. Đừng vào sảnh CnCNet bằng bản thử: người khác không có cùng file, trận sẽ lệch.

## Sửa và đóng gói
- Vẽ lại giao diện: `python3 tools/make_client_theme.py launcher/Resources [Soviet|Allied|EasternBloc]`.
- Thêm sức mạnh hỗ trợ: thêm vào `FastPowers.ini`; thêm nút thử: thêm vào `NoTestButtons.ini`. `tests/test_launcher.py` nhắc nếu quên.
- Đóng gói: `python3 tools/pack_client.py --base <cncnet-client-mod-base> --spawner <thư mục có CnCNet-Spawner.dll> --out <thư mục trống>`.

Font Chakra Petch theo giấy phép OFL (`ChakraPetch.License.txt`).

## Đã thử tới đâu
Client thật (bản OpenGL, .NET 8) đã chạy trên Linux: menu, sảnh, Options, ba giao diện, hai ngôn ngữ, và nút Launch ghi đúng `spawn.ini`, `spawnmap.ini`. **Chưa** thử trên Windows và chưa vào trận thật.
