# Quy tắc cho AI làm việc trong repo này

- Trả lời bằng tiếng Việt.
- **LUÔN ĐỐI CHIẾU VỚI MENTAL OMEGA TRƯỚC KHI NÂNG CẤP** (người dùng dặn ghi nhớ kỹ, bản 85). Áp dụng cho mọi thứ: hình, cỡ, độ sáng, cách hiển thị, logic, chỉ số, hiệu ứng, âm thanh. Đo món tương đương của MO trước, sửa sau, rồi so lại cùng tỉ lệ. Các bước: `docs/WORKFLOW.md`, mục "Tiêu chuẩn chung". Chỉ học cách làm, không chép nội dung của họ.
- **Cameo không có hiệu ứng bắn** (người dùng dặn, bản 88): chỉ đơn vị trên nền, không lửa đầu nòng, tia, đạn hay vệt khói. **Bộ cameo từ bản 89 là ảnh của người dùng với font cũ của mod**: không dựng đè; bộ ảnh mới thì in lại chữ bằng `tools/restamp_cameos.py`.
- Mod chạy trên Yuri's Revenge 1.001 (bản Steam) với **cả Ares và Phobos**. Được dùng key của cả hai khi thiết kế.
- INI nền đặt trong `base/` (không commit). Phần của mod nằm trong `mod/`, nạp bằng `[#include]` + `+=`.
- Không đưa lên repo công khai: file game gốc, `.mix`, INI của Mental Omega, PB_LAB hay người khác.
- Mỗi lần sửa chạy `python3 tools/ra2lint.py ...` và `python3 -m unittest discover -s tests`. Lỗi mới lặp lại thì thêm luật và test.
- Không chạy được game ở môi trường AI; người dùng thử bằng map test và báo log.

## Nguyên tắc thiết kế
- **Độ chi tiết model (voxel/sprite) tăng theo tier của đơn vị.** Tier 1 cố ý đơn giản, nhẹ; tier cao thì chi tiết hơn. Đừng coi model Tier 1 ít voxel là thiếu sót; chỉ so sánh model với các đơn vị cùng tier.
- Số liệu hiện có (voxel, thân + tháp): Bulldog ~5,3 nghìn, Bradley ~4 nghìn (Tier 1). Hai mốc tham khảo cho tier cao: HTNK2 ~20 nghìn, L1A5 ~31 nghìn (của người khác, không nằm trong repo).
- Hình công trình và xe nay đi qua Blender hoặc `tools/blender/to_khoi.py`: đọc mục "Dựng hình bằng Blender" trong `docs/WORKFLOW.md` trước khi sửa hình. So sánh ở đúng cỡ trong game rồi mới chọn.
