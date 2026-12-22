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

## Chuẩn chất lượng hình: 9/10 trở lên
Áp dụng ngay từ lần giao đầu cho mọi đơn vị và công trình mới, không đợi nhắc.

1. Dáng nhận ra được ở cỡ thật trong game; đặt cạnh đơn vị cùng phe để so.
2. Mặt phẳng sạch, không vạch vụn hay chấm lạc màu; màu phe nằm ở chỗ dễ thấy.
3. Có một điểm nhấn nói lên chức năng (ví dụ cửa nhà chứa sáng đèn).
4. Đủ mọi trạng thái. Công trình: xây, hoạt động, hư hại. Xe: xác xe. Lính: di chuyển, bắn, chết.
5. Chi tiết nào làm rối thì bỏ, dù đã làm xong.
6. Giữ dáng, chỉ số và cameo gốc; muốn đổi thì hỏi trước.
7. Tự chấm điểm và nói rõ điểm yếu còn lại. Chỉ chấm 10/10 sau khi đã xem trong game.

## Cameo kiểu ảnh chụp
Phong cách chung cho đơn vị của Mỹ: góc máy thấp và sát, xe choán gần hết khung, nắng thật, trời xanh, dải chữ trong suốt. Ảnh PCX 256 màu, 60x48.

    python3 tools/make_hero_cameo.py <data.json> <thu_muc_ra> <don_vi> [anh_lon.png]

- `don_vi` nằm trong bảng `UNITS` của script; thêm xe mới chỉ cần một dòng (file VXL, góc quay, bề rộng, màu đất).
- Trong art: `CameoPCX=`, `AltCameoPCX=` (Elite). Cameo SHP cũ vẫn giữ; muốn quay lại thì xóa hai dòng này.
- Bộ binh: `python3 tools/make_infantry_cameo.py <thu_muc_ra>`, dùng tranh nửa người trong `tools/cameo_src` (cắt từ gói V5 và gói PeaceTrooper), cùng khung và kiểu chữ.
- Bộ binh, bản tự dựng bằng khối 3D (dự trữ, chưa dùng): `python3 tools/make_sculpt_cameo.py <thu_muc_ra> <ranger|hunter|mortar|peace>`, kết quả ở `mod/reserve/cameo_tu_dung`. Cùng tên file với bản đang dùng, chép đè vào `assets` là đổi.
