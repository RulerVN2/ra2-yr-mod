# Hải quân Liên Xô (bản 135)

Cả ba phe Liên Xô dùng chung. Bản này đổi hình và cameo, **giữ nguyên giá, máu và sức bắn**. Model tự dựng bằng `tools/make_soviet_navy.py`, dáng theo tàu cùng loại của game gốc, chi tiết theo tàu Nga ngoài đời; cameo do `tools/make_cameos.py` kết từ chính model.

| Đơn vị | Model | Điểm chính | Mốc Mental Omega (dài x rộng x cao) | Của mod |
|---|---|---|---|---|
| **Typhoon Attack Sub** (`SUB`) | `svsub` | thân dẹt đôi, mười nắp ống phóng trước tháp, tháp chỉ huy bậc thang, hai chân vịt trong vòng | Typhoon 96 x 33 x 38 | 97 x 31 x 38 |
| **Sea Scorpion** (`HYD`) | `svhyd`, `svhydtur` | xuồng có hai phao bên, tháp flak đôi xoay được | Seawolf 74 x 55 x 33 | 76 x 34 x 37 |
| **Dreadnought** (`DRED`) | `svdrd`, `svdrdwo`, `svdms` | hai tên lửa trên giá nghiêng, tháp chỉ huy bậc thang, ra-đa lưới, sân đáp sau | Kuznetsov 149 x 43 x 50 | 149 x 36 x 56 |
| **Armored Transport** (`SAPC`) | `svtrs` | tàu đệm khí kiểu Zubr: khoang hàng dài, cửa mũi, sáu quạt nâng, ba quạt đẩy | Zubr 109 x 69 x 40 | 102 x 62 x 44 |

## Cần biết khi sửa
- **Tên lửa Dreadnought:** khối trên giá (`svdrd`) và quả bay đi (`svdms`) vẽ bằng cùng một hàm. Đuôi quả tên lửa trên giá phải trùng `PrimaryFireFLH`, góc nghiêng của giá phải trùng `[General] DMislPitchInitial`. Lệch một trong hai thì quả tên lửa nhảy chỗ lúc phóng.
- **`grid(sau, truoc, ...)`:** tham số đầu là phần sau, thứ hai là phần trước. Đảo hai số thì khối bị cắt mất, tệp vẫn hợp lệ. `tests/test_soviet_navy.py` canh chiều dài.
- **Sea Scorpion:** `Turret=yes`, tháp quay riêng khỏi thân như Seawolf của MO, nên vừa chạy vừa bắn được. Bản gốc phải quay cả tàu.
- Armored Transport vẫn không có súng như bản gốc (Zubr của MO có flak nhẹ 15 x2 / 20).
- Giant Squid và xưởng đóng tàu giữ của game gốc.
