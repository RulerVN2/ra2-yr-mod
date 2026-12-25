# Hải quân Liên Xô (bản 135, Dreadnought làm lại ở bản 136)

Cả ba phe Liên Xô dùng chung, trừ Typhoon: từ bản 138 Latin Union dùng Piranha. Đổi hình và cameo, **giữ nguyên giá, máu tàu và sát thương**. Model tự dựng bằng `tools/make_soviet_navy.py`, dáng theo tàu cùng loại của game gốc, chi tiết theo tàu Nga ngoài đời; cameo do `tools/make_cameos.py` kết từ chính model.

| Đơn vị | Model | Điểm chính | Mốc Mental Omega (dài x rộng x cao) | Của mod |
|---|---|---|---|---|
| **Typhoon Attack Sub** (`SUB`) | `svsub` | thân dẹt đôi, mười nắp ống phóng trước tháp, tháp chỉ huy bậc thang, hai chân vịt trong vòng | Typhoon 96 x 33 x 38 | 97 x 31 x 38 |
| **Sea Scorpion** (`HYD`) | `svhyd`, `svhydtur` | xuồng có hai phao bên, tháp flak đôi xoay được | Seawolf 74 x 55 x 33 | 76 x 50 x 37 (bản 137 nới hai phao ra bằng tay đỡ, trước đó rộng 34) |
| **Dreadnought** (`DRED`) | `svdrd`, `svdrdwo`, `svdms` | boong mũi dài, hai tên lửa cỡ lớn, tháp chỉ huy như pháo đài, đai giáp hai bên, ống tên lửa dự trữ dọc mạn | Kuznetsov 149 x 43 x 50 | 168 x 47 x 69 |
| **Armored Transport** (`SAPC`) | `svtrs` | tàu đệm khí kiểu Zubr: khoang hàng dài, cửa mũi, sáu quạt nâng, ba quạt đẩy | Zubr 109 x 69 x 40 | 102 x 62 x 44 |

## Dreadnought ở bản 136
| | Trước | Bản 136 | Mental Omega |
|---|---|---|---|
| Máu tên lửa | 50 | 150 | 150 |
| Góc dựng trước khi phóng | 45 độ | 90 độ | 90 độ |
| Độ cao bay | 768 | 1400 | 1400 |
| Trúng tàu | chỉ tóe nước | nổ (`SVDMH`, tinh nhuệ `SVDME`) | nổ |
| Sát thương | 300, tinh nhuệ 400 | giữ nguyên | 300, tinh nhuệ 400 |

- Khói phóng và vệt khói dùng chung với V3 (`SVV3TO`, `SVV3TR`).
- `Conventional=no` trên đầu đạn mới có vụ nổ khi trúng tàu; `Conventional.IgnoreUnits` của Phobos không có tác dụng với loại tên lửa này (đã thử trong game).
- Thượng tầng lùi về sau `DOI = -8` đơn vị; đổi số đó thì phải đổi `PrimaryFireFLH`.

## Piranha (ID `LTPRN`, bản 138, riêng của Latin Union, thay Typhoon)
Ý tưởng, tranh và gói mẫu là của tác giả mod. Model dựng lại theo tranh bằng `piranha()` trong `tools/make_soviet_navy.py`; cameo cắt từ tranh (`tools/cameo_src/piranha.jpg`).

| | Gói gốc | Bản trong mod | Mốc Mental Omega (Piranha Minisub) |
|---|---|---|---|
| Giá, máu, tốc độ | 500$, 270, 9 | 650$, 260, 9 | 800$, 255, 9 |
| Ngư lôi | 48 x2 / 68, tầm 6 | 40 x2 / 80, tầm 6 | 70 / 75, tầm 6,5 |
| Kích thước | 67 x 24 x 20 | 75 x 31 x 30 | 78 x 34 x 25 |

- `[SUB] ForbiddenHouses=Confederation`: Russia và Eastern Bastion vẫn có Typhoon. Đội tàu của máy đổi 3 tàu ngầm thành 5 Piranha.
- Không lặn được, vỏ mỏng, không bắn lên bờ. Bù lại rẻ, nhanh, đi thành bầy và nhìn thấy tàu ngầm trong 7 ô.
- Đầu đạn dùng `APSplash` của ngư lôi gốc: mạnh với tàu lớn, còn 65% với tàu nhẹ.
- Đo trong game: 2 Piranha (1300$) và Typhoon (1000$), cách 4 ô: mất một xuồng ở giây 26, tàu ngầm chìm ở giây 28. Với khu trục (1150$) kết quả cũng vậy: mất một xuồng ở giây 26, khu trục chìm ở giây 28.

## Cần biết khi sửa
- **Tên lửa Dreadnought:** khối trên giá (`svdrd`) và quả bay đi (`svdms`) vẽ bằng cùng một hàm. Đuôi quả tên lửa trên giá phải trùng `PrimaryFireFLH`, góc nghiêng của giá phải trùng `[General] DMislPitchInitial`. Lệch một trong hai thì quả tên lửa nhảy chỗ lúc phóng.
- **`grid(sau, truoc, ...)`:** tham số đầu là phần sau, thứ hai là phần trước. Đảo hai số thì khối bị cắt mất, tệp vẫn hợp lệ. `tests/test_soviet_navy.py` canh chiều dài.
- **Sea Scorpion:** `Turret=yes`, tháp quay riêng khỏi thân như Seawolf của MO, nên vừa chạy vừa bắn được. Bản gốc phải quay cả tàu.
- Armored Transport vẫn không có súng như bản gốc (Zubr của MO có flak nhẹ 15 x2 / 20).
- Giant Squid và xưởng đóng tàu giữ của game gốc.
