# Tile địa hình (bản 178)

150 tile 1×1 phẳng cho chiến trường ôn đới (`assets/tiles/*.tem`), tự vẽ bằng `python3 tools/make_tiles.py <isotem.pal> [ảnh xem trước]`.
Nhóm loại tile theo các bộ Mental Omega thêm vào (tên đọc trong `temperatmd.ini` của MO); hình không lấy từ MO hay game gốc.

| Bộ | Số tile | Loại đất |
|---|---|---|
| LAT Dry Grass, LAT Bare Soil, LAT Dark Pavement | 20 mỗi bộ | cỏ/đất: trống; bê tông: đường |
| Tall Grass, Grass Flowers, Clay | 6 mỗi bộ | trống |
| Stony Soil, Rubble | 6 mỗi bộ | gồ ghề |
| Cracked Pavement, Overgrown Pavement, Road Markings, Warning Stripes | 8 mỗi bộ | đường |
| Asphalt Bits | 10 | đường |
| Faction Logos, Hatches | 6 mỗi bộ | đường |
| Wood Planks | 6 | trống |

Mỗi nền LAT là hai bộ liền nhau: 4 mảng kín (`qdry`) và 16 mảnh viền (`qdrye`), viền 01–16 theo tổng các cạnh giáp cỏ: trên-phải 1, dưới-phải 2, dưới-trái 4, trên-trái 8 (cộng 1).
Trình vẽ bản đồ của mod (bản 180, `docs/EDITOR.md`) tự nối viền.

`pack_mod.py` nối `mod/temperatmod.ini` vào cuối `temperatmd.ini` nền (`--base`), nên số tile của bản đồ cũ không đổi. Thêm bộ mới phải thêm ở cuối.
Đã thử trong game bằng bản đồ dựng thử. Chưa thử trong FinalAlert 2.
