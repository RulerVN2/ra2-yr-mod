# Hải quân Liên Xô (bản 135, Dreadnought làm lại ở bản 136)

Cả ba phe Liên Xô dùng chung. Đổi hình và cameo, **giữ nguyên giá, máu tàu và sát thương**. Model tự dựng bằng `tools/make_soviet_navy.py`, dáng theo tàu cùng loại của game gốc, chi tiết theo tàu Nga ngoài đời; cameo do `tools/make_cameos.py` kết từ chính model.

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

## Cần biết khi sửa
- **Tên lửa Dreadnought:** khối trên giá (`svdrd`) và quả bay đi (`svdms`) vẽ bằng cùng một hàm. Đuôi quả tên lửa trên giá phải trùng `PrimaryFireFLH`, góc nghiêng của giá phải trùng `[General] DMislPitchInitial`. Lệch một trong hai thì quả tên lửa nhảy chỗ lúc phóng.
- **`grid(sau, truoc, ...)`:** tham số đầu là phần sau, thứ hai là phần trước. Đảo hai số thì khối bị cắt mất, tệp vẫn hợp lệ. `tests/test_soviet_navy.py` canh chiều dài.
- **Sea Scorpion:** `Turret=yes`, tháp quay riêng khỏi thân như Seawolf của MO, nên vừa chạy vừa bắn được. Bản gốc phải quay cả tàu.
- Armored Transport vẫn không có súng như bản gốc (Zubr của MO có flak nhẹ 15 x2 / 20).
- Giant Squid và xưởng đóng tàu giữ của game gốc.
