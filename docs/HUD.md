# HUD riêng cho khối Xô Viết

Thanh bên và thanh lệnh bằng thép, vẽ lại từ đầu. Giữ nguyên bố cục gốc (ô cameo, vị trí nút), màn radar búa liềm và biểu tượng vàng trên thanh lệnh.
Áp cho cả ba phe khối Xô Viết (Russia, Eastern Bastion, Latin Union) vì game chọn HUD theo khối (Side), không theo từng nước.
Đồng Minh và Yuri giữ HUD gốc.

## Dựng file HUD

Repo chỉ chứa mã vẽ. File ra (`sidec02.mix`) vẫn còn hình của game nên không đưa lên repo.

```bash
pip install ra2mix numpy pillow
```

```bash
python3 tools/make_hud_xoviet.py duong-dan/ra2.mix hud-xoviet
```

Rồi đóng gói mod với `--extra hud-xoviet`. Muốn về HUD gốc thì bỏ `--extra` đó.

## Đã kiểm, chưa kiểm

- Đã chạy trong game: thanh bên, ô cameo, các nút và thanh lệnh hiện đúng chỗ.
- Chưa bấm thử từng nút, chưa xem hiệu ứng mở radar.
- Chưa đối chiếu được với HUD của Mental Omega (không có ảnh đủ rõ).
