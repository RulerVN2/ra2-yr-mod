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
| Laser Mỹ | đỏ `212,10,6`, tinh nhuệ `255,24,16` | Abrams, Apache, F-22, Robot Tank, Linebacker (bản laser) |
| Helion Rifle | xanh ngọc | Tanya, kể cả khi ngồi trong Bradley hoặc IFV |
| Prism | xanh băng | Prism Trooper, Prism Tank, Prism Tower |
| Chrono | xanh lam | Chrono Tank |

## Cách đặt cho vũ khí mới
- Vũ khí: `IsHouseColor=no`, `LaserInnerColor` bằng `LaserOuterColor` với laser thường, `LaserDuration` 7 đến 8 cho súng phụ, 10 cho súng chính, 12 trở lên cho súng mạnh. Bản tinh nhuệ sáng hơn và lâu gấp rưỡi.
- Đầu đạn: `AnimList` theo cỡ, `InfDeathAnim`, `CombatLightSize` 40 đến 60%, `CLDisable*` để tắt các màu không thuộc tia.
- Súng mặt đất dùng `USLaserP` (vách đá chặn). Máy bay dùng `LLine` hoặc `F22Beam`.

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
- Laser phụ của MO làm trầy được xe. Ở mod này laser phụ của Abrams, Apache, F-22 để 0% với xe, vì con số đó quyết định lúc nào đơn vị chuyển sang pháo hoặc tên lửa.
- Tường không chặn laser: laser của mod không phá được tường, để tường chặn thì xe đứng bắn tường mãi.

Sát thương, tầm và nhịp bắn không đổi. Kiểm tra: `tests/test_laser.py`. Chưa thử trong game.
