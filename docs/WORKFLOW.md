# Quy trình làm việc

1. **Sửa nhỏ**: mỗi lần chỉ thêm 1–2 thứ để biết cái nào gây lỗi.
2. **Kiểm tra tĩnh**: `python3 tools/ra2lint.py ...` (xem README). Script bắt: section thiếu hoặc trùng, ID trùng, `Primary`/`Weapon` trỏ vào vũ khí không có, `Warhead`/`Projectile` thiếu, `Prerequisite` sai, `Owner` sai, giá trị số không hợp lệ, `include` hỏng.
3. **Thử trong game** (cửa sổ, map test). INI thường được đọc lại mỗi ván; `.mix` và DLL cần khởi động lại game.
4. **Báo lỗi**: dán nội dung log (`debug.txt`/log của Ares), ảnh chụp, và mô tả "mong đợi gì, thấy gì".
5. Mỗi lỗi lặp lại được thì thêm một luật vào `ra2lint` + một test.

## Lưu ý bản quyền
- Không commit file game gốc, `.mix`, model/âm thanh của người khác.
- Dùng Mental Omega và các mod khác để học, không sao chép nguyên nội dung khi chưa được phép.

## Ghi chú về ra2lint
- Vũ khí/đạn/đầu đạn chỉ cần có section, không bắt buộc nằm trong danh sách tương ứng (game chấp nhận).
- Bản YR gốc có vài mục "ma" (vd `CATIME`, `CALA02`); script sẽ báo, đó là đặc điểm của bản gốc, không phải lỗi của bạn.
