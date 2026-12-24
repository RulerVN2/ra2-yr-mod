# Vũ khí tia: quy tắc chung

Rút ra từ 118 vũ khí tia đang dùng trong Mental Omega 3.3.6. Chỉ học cách làm; màu, hình và tiếng đều là của mình.

## Mental Omega làm thế nào
| Khía cạnh | Số liệu | Mod trước bản 68 |
|---|---|---|
| Màu theo loại vũ khí, không theo màu người chơi | chỉ 3 trong 118 tia theo màu phe | Prism Tower và Prism Tank theo màu người chơi |
| Laser thường là một màu phẳng, lõi và viền giống nhau | 61 tia | lõi hồng nhạt, viền nhấp nháy |
| Có chớp ở đầu nòng | 101 tia | laser đỏ không có |
| Có vết nổ ở chỗ trúng, to nhỏ theo sức súng | 97 tia | laser đỏ không có |
| Lính chết kiểu riêng (cháy laser, vỡ Prism) | 98 tia | dùng kiểu điện giật của game gốc |
| Ánh đèn hắt ra chỉ mang màu tia | 41 tia | ánh trắng |
| Lên tinh nhuệ: tia sáng hơn, lưu lâu hơn 1,5 đến 2 lần | gần như mọi laser | y hệt bản thường |
| Laser mặt đất bị vách đá chặn | mọi xe và Tanya | bắn xuyên vách đá |

## Bảng màu của mod
| Loại tia | Màu | Ai dùng |
|---|---|---|
| Laser Mỹ | đỏ `212,10,6`, tinh nhuệ `255,24,16` | Abrams, Apache, F-22, Robot Tank, Linebacker (bản laser), Aegis AI Tank |
| Helion Rifle | xanh ngọc | Tanya, kể cả khi ngồi trong Bradley hoặc IFV |
| Prism | xanh băng | Prism Trooper, Prism Tank, Prism Tower; Prism Gunship dùng tia dày một màu |
| Chrono | xanh lam | Chrono Tank |
| Cryo | lõi `60,110,250`, viền `10,30,245` (MO: `100,100,245`; hạ đỏ vì trên cỏ sáng tia bị trắng) | Fubuki |

## Cách đặt cho vũ khí mới
- Vũ khí: `IsHouseColor=no`, `LaserInnerColor` bằng `LaserOuterColor` với laser thường, `LaserDuration` 7 đến 8 cho súng phụ, 10 cho súng chính, 12 trở lên cho súng mạnh. Bản tinh nhuệ sáng hơn và lâu gấp rưỡi.
- Đầu đạn: `AnimList` theo cỡ, `InfDeathAnim`, `CombatLightSize` 40 đến 60%, `CLDisable*` để tắt các màu không thuộc tia.
- Súng mặt đất dùng `USLaserP` (vách đá chặn). Máy bay dùng `LLine` hoặc `F22Beam`.

## Laser phụ bắn mọi mục tiêu mặt đất
| Đơn vị | Cách bắn vào xe và công trình | Laser cộng thêm so với vũ khí chính |
|---|---|---|
| M1 Abrams (Laser) | pháo, hai loạt laser trong lúc nạp, rồi pháo tiếp | xe 21 đến 31%, công trình 17 đến 18% |
| Apache (Laser) | hai tên lửa, các loạt laser, rồi tên lửa tiếp | đo trong game (bản 125): xe nhanh hơn bản thường 24 đến 27%, công trình 21% |
| F-22 Raptor (Laser) | mỗi tên lửa phóng kèm một tia | xe khoảng 21%, công trình 23 đến 24% |

- Bản 99: tên lửa Apache còn 2 x 48, laser phụ lên xe và công trình giảm theo cùng tỉ lệ.
- Bắn lính vẫn chỉ dùng laser, sát thương mỗi giây như cũ (Abrams 2 x 32 nhịp 18, Apache 2 x 33 nhịp 24).
- Abrams, Apache: bắn vũ khí chính xong thì `USLaserGapAE` được gắn lên chính xe, khóa vũ khí chính trong lúc nạp nên xe tự chuyển sang laser. Hết hiệu ứng thì vũ khí chính bắn tiếp, nhịp vẫn khoảng 58 đến 66 khung hình như trước. Đổi nhịp: sửa `AttachEffect.DurationOverrides` của `M1LaserGapWH`, `APLaserGapWH`.
- Bản 125: Apache bản laser từng **chậm hơn** bản thường 18% (158 giây so với 134, bia xe 3000 máu) vì trong game thật khóa kéo dài hơn phép tính tay. Khóa 46 hay 34 khung đều dính; 20 đến 24 khung thì đúng. Đổi số này thì phải đo lại bằng `tools/wine_range.py`.
- MO làm Abrams bằng `Ammo` và `NoAmmoWeapon`. Ở đây không dùng, vì trong game gốc mỗi lần bắn là đồng hồ nạp đạn chạy lại từ đầu, và xe đổi từ bản súng máy sang bản laser có số đạn không khớp.
- F-22: Phobos giữ nguyên một vũ khí suốt đợt tấn công, nên tia đi kèm ngay trên tên lửa (`IsLaser`, `ExtraWarheads=F22BeamWH`).
- Tầm laser phải bằng tầm vũ khí chính: laser Abrams tăng từ 6,5 lên 7,5 cho bằng pháo, để xe không phải tiến lên lùi xuống giữa hai phát.

## Hiệu ứng
`python3 tools/make_laser_fx.py <palette.json> assets/allied`. Hình vẽ theo chỉ số bảng màu nên một hình dùng cho nhiều loại tia, chỉ đổi file `.pal`.

| Hình | Dùng cho |
|---|---|
| `uslmz` | chớp đầu nòng, vòng sáng nở ra |
| `uslh1`, `uslh2` | chỗ trúng nhỏ (Abrams, Apache, F-22) và vừa (Robot Tank) |
| `uslh3` | trúng máy bay (Linebacker), không có bụi đất |
| `uslh4` | chỗ trúng của Tanya |
| `usldie` | lính chết: rực sáng, sạm thành than rồi rã tro |

Âm thanh: `USLaserHit`, `USLaserDeath`.

## Không lấy
- `SubjectToBuildings`: MO có đặt nhưng Ares chỉ xét công trình có khai báo chiều cao chắn đạn, mà không công trình nào của họ khai báo, nên không có tác dụng.
- Tường không chặn laser: laser của mod không phá được tường, để tường chặn thì xe đứng bắn tường mãi.

Kiểm tra: `tests/test_laser.py`. Chưa thử trong game.

## Palette 6 bit (sửa ở bản 131)
Mỗi kênh màu trong tệp `.pal` chỉ được từ 0 đến 63. Ba palette `uslfx`, `ustnfx`, `eulfx` từng có ô bằng 64, game tràn về 0 nên lõi sáng nhất của tia đỏ hiện thành xanh ngọc. `tests/test_laser.py` kiểm tra mọi palette.
