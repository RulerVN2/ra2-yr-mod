# Hiệu ứng tên lửa

Theo cách Mental Omega làm: mỗi phe một họ tên lửa thống nhất, vệt lửa mảnh, cụm khói nhỏ tan nhanh, cấp tinh nhuệ đổi vệt sang đỏ, vụ nổ gọn một kiểu. MO chỉ được dùng để xem cách cài; hình, tên và mã dựng hình là của mình.

## Bộ hiệu ứng
| Phần | Đồng Minh | Soviet |
|---|---|---|
| Thân | `ALMSL` trắng mũi đỏ; `ALPTRM` lớn hơn cho Patriot và Aegis; `UAPMSL` (có từ trước) cho Apache và F-22 | `SVMSL` xám tối, thêm cánh giữa |
| Vệt lửa | vàng nhạt `214,196,140` | cam `255,158,58` |
| Khói đuôi | `MSLSMA` xám sáng | `MSLSMS` xám tối, dày hơn |
| Chớp phóng | `MSLFRA` | `MSLFRS` |

- Cấp tinh nhuệ: tên hình thêm đuôi `E`, vệt đỏ `255,72,32`. Game lấy mục art theo tên file nên phải có file riêng.
- Khói nhả mỗi 2 khung hình; `ALPTRM` mỗi khung vì bay nhanh hơn hai lần.
- Chớp phóng chỉ cho xe, tàu, công trình và Apache. Bộ binh và máy bay phản lực không có, giống MO.
- Vụ nổ: `EXPLOSML` cho Guardian GI, Tank Hunter và tên lửa phòng không, thay cho danh sách nổ chọn theo sát thương. IFV, Bradley và Apocalypse giữ đầu đạn `HE` của game vì lựu đạn cũng dùng chung.

## Đơn vị
- **Đồng Minh:** Guardian GI, IFV, Bradley, Tank Hunter, Linebacker, Apache, F-22, Harrier, Aegis Cruiser, Patriot Missile, Prism Gunship.
- **Soviet:** Apocalypse (tên lửa phòng không), MiG, Krechet khi bay.
- **Black Eagle** (từ bản 137): tên lửa Cryo riêng `PACRM`, vệt băng xanh, xem `PACIFIC.md`.
- **V3** (từ bản 67): khói phóng, vệt khói và vụ nổ riêng, xem `SOVIET.md`.
- **Không đổi:** Dreadnought (tên lửa là một đơn vị bay, khói `V3TRAIL` do game gắn sẵn), ngư lôi, bom của Hornet và Osprey, bom Thunderbird, Skyhammer.

## Chỉ số
Sát thương, tầm, nhịp bắn, tốc độ bay, cách bám mục tiêu đều giữ nguyên. Các đạn mới (`ALSeekerE`, `SVSeeker`...) chép y đạn gốc, chỉ khác `Image`. MO còn cho tên lửa bay nhanh hơn (`Speed` 80-100, `Acceleration=50`); mod mình không lấy phần này.

## Tên lửa mới
Chọn đạn có sẵn trong bảng, ghi `Anim=MSLFRA` hoặc `MSLFRS`, cấp tinh nhuệ dùng đạn đuôi `E`. Dựng lại hình: `python3 tools/make_missiles.py <normals.json> assets/fx`. `tests/test_missiles.py` kiểm tra. Chưa thử trong game.
