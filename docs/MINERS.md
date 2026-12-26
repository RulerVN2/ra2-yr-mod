# War Miner và Chrono Miner

Hai xe đào quặng dùng chung cho mọi nước trong phe. Kinh tế giữ nguyên bản gốc: giá 1400, thùng 40 và 20, tốc độ 4. Phần đổi là hình, súng, tiếng, hiệu ứng và vài chỉ số nhỏ.

| | War Miner (ID `HARV`, hình `SVHRV`) | Chrono Miner (ID `CMIN`, hình `ALCMN`) |
|---|---|---|
| Lúc đổ quặng | `HORV`, hình `SVHRVU` | `CMON`, hình `ALCMNU` |
| Máu (gốc 1000) | 1200 | 1100 |
| Tốc độ xoay thân (gốc 5) | 8 | 8 |
| Tiền lại khi bán vào máy nghiền (gốc 1400) | 700 | 700 |
| Tự cán lính trên đường đi | không (vẫn cán khi ra lệnh) | không |
| Vũ khí | pháo hai nòng 23 mm, tầm 6 | không |

## Hình
- Tự tạc bằng `tools/make_miners.py`, giữ nét nhận ra của bản gốc. War Miner: xích, thùng quặng vàng nâu có sườn, buồng lái lệch một bên, tay băng tải gàu xúc bên kia, súng trên nóc. Chrono Miner: xích, vòm kính xanh, vành chrono ôm thân, trống nghiền trước mũi, thùng hàng có mũi tên.
- Lúc đổ quặng thùng hất lên 31 độ quanh bản lề đuôi, cửa sau mở, quặng trào ra. Đầu xe không xê dịch nên không giật hình khi game đổi mẫu.
- `HORV` không có tháp pháo nên khẩu súng được đúc luôn vào `SVHRVU`, chỉ thẳng về trước. Nếu súng đang quay hướng khác lúc vào nhà máy lọc thì nó sẽ nhảy về trước, giống bản gốc.
- Xác xe: War Miner bật tháp súng, Chrono Miner bật thùng hàng; mỗi xe hai bản.

## Súng War Miner
- `SVMinerGun`: 30 sát thương mỗi 20 khung, như bản gốc; tầm 5,5 → 6. Đầu đạn `HARVWH`: mạnh với lính, rất yếu với xe tăng và công trình. Chớp lửa theo tám hướng thay cho chớp chung.
- `SVMinerGunE` (tinh nhuệ): 50 sát thương mỗi 25 khung, đạn tăng cỡ nhỏ, cùng đầu đạn. Tách khỏi `20mmRapidE` vì đơn vị khác của game còn dùng tên đó.

## Hiệu ứng (`tools/make_miner_fx.py`)
- Bụi đào quặng riêng cho từng xe, bụi nằm đúng miệng xúc ở cả tám hướng. Mỏ vàng văng vụn vàng, mỏ đá quý (loại quặng số 1) văng vụn xanh tím. Dùng `OreGathering.*` của Phobos; bốn loại quặng đều khai báo, thiếu loại nào thì loại đó rơi về hình của game gốc.
- Thứ tự khung: khối thứ k ứng với hướng 7 − k (0 là bắc, theo chiều kim đồng hồ).
- Chrono Miner nhảy: vòng thu lại rồi tắt ở chỗ cũ (`ALCWO`), loé hẹp rồi vòng nở ra ở nhà máy lọc (`ALCWI`), có vệt sáng xanh mảnh theo xe. Hình nhỏ và tắt nhanh để không che căn cứ.
- Tiếng: War Miner có `SVMinerGun` và tiếng máy `ROMinerMove`. **Chrono Miner giữ nguyên tiếng của game gốc** (người dùng dặn, bản 157): dịch chuyển là `ChronoMinerTeleport`, không có tiếng máy hay tiếng trúng đạn riêng.

## Học từ Mental Omega
Máu 1200 / 1100, tiền bán lại một nửa, không tự cán lính, tầm súng 6, thùng hất lên khi đổ quặng, vệt sáng sau Chrono Miner. Không theo: sức chứa 20 / 10 của họ, vì quặng của họ đáng giá hơn.

Kiểm tra: `tests/test_miners.py`. Chưa thử trong game; cần xem kỹ bụi đào có đúng miệng xúc và thùng hất có chạm nhà máy lọc không.

## Chỗ đổ quặng
Cả hai xe đổ được ở Ore Refinery của hai phe và ở Ore Purifier (`Dock=NAREFN,GAREFN,GAOREP`).
