# Chiêu hỗ trợ ba phe Xô Viết

Cách xếp theo Mental Omega: nhà đầu trận có một chiêu nhẹ, nhà nghiên cứu giữ các chiêu chính, gần như chiêu nào cũng tốn tiền. Thời gian hồi tính bằng phút; 1 giây = 15 khung hình.

## Nga (đã có từ bản 115)
| Công trình | Chiêu | Giá, hồi | Có Ural Secret Center | Mental Omega |
|---|---|---|---|---|
| Commissariat | Instant Shelter (`SVFieldBunkerSW`): một Battle Bunker | 800$, 5,5 | | Instant Shelter 800$, 5,5 |
| Radar Tower | Emergency Grid (`SVGridSW`): +1000 điện trong 30 giây | 500$, 5 | +1200 điện | không có |
| Red Star Citadel | Tank Drop (`SVTankDropSW`): 4 Rhino, 2 Medved APC | 3500$, 8 | 5 Rhino | 4 xe chống tăng, 2400$, 6,5 |
| Red Star Citadel | Tesla Overload (`SVOverloadSW`): Tesla Groza, Rhino, Volt Trooper cả bản đồ +25% sát thương, 10 giây | 1000$, 5 | 15 giây | Overcharge: +50%, 20 giây, vùng 5 ô, 1000$, 5 |
| Red Star Citadel | Terror Drop (`SVTerrorDropSW`): 2 Terror Drone | 1100$, 5 | | 2 Terror Drone, 1100$, 5 |
| Ural Secret Center | Elite Training (`SVEliteTrainSW`): 45 giây | 1500$, 8 | cần Ural | Elite Reserves 1500$, 8, khoảng 1,5 phút |

- **Phần thưởng của Ural** là một bản riêng của chiêu (đuôi `USW`). Có Ural thì bản mạnh thay bản thường, nhờ `SW.AuxBuildings` và `SW.NegBuildings`, như Cryoshot và Cryospear của MO. Lúc đổi, chiêu hồi lại từ đầu. Không làm bằng nút ẩn gọi kèm (`SW.Next`), vì Ares chỉ ẩn được nút của chiêu tự bắn.
- **Emergency Grid** và **Elite Training** tạo một nhà ẩn ngoài bản đồ (`LimboDelivery` của Phobos), tự mất khi hết giờ (`AutoDeath`). Nhà ẩn không giữ người chơi sống (`KeepAlive=no`), không tính điểm. Grid có `IsPowered=no` nên vẫn hồi và bấm được khi mất điện.
- **Elite Training** dùng Academy của Ares: cấp bậc đặt lúc đơn vị *bắt đầu* sản xuất. Áp dụng cho Conscript, Flak Trooper, Rhino, Medved APC, War Miner. Chó, Engineer và Terror Drone không lên cấp được theo luật game. Xe thả bằng Tank Drop trong lúc này cũng là tinh nhuệ, vì cũng là đơn vị mới tạo.
- **Tesla Overload** không cộng dồn; mũi tên xanh nhỏ chỉ lên (`SVOVA`) hiện cạnh từng đơn vị.
- Bấm nút là chạy ngay, không phải chọn chỗ, với Emergency Grid, Tesla Overload, Elite Training (`SW.UseAITargeting=yes`, như Elite Reserves của MO). Máy tính cũng dùng các chiêu này.
- Instant Shelter tạm thời vẫn chung cho cả ba phe Xô Viết. Khi Latin Union và Eastern Bastion có chiêu riêng ở Commissariat thì khóa lại cho Nga.

## Eastern Bastion (đã chốt, chưa làm)
| Công trình | Chiêu | Giá, hồi | Có Nuclear Converter | Mental Omega |
|---|---|---|---|---|
| Commissariat | Efficient Training: bộ binh -20% giá, 45 giây | miễn phí, 5 | | không có |
| Radar Tower | Armor Reinforcement: xe nhận ít hơn 15% sát thương, 8 giây | 500$, 5 | 10 giây | không có |
| Nuclear Heart | Nuclear Drones: 2 chiếc lao xuống, để lại phóng xạ | 1200$, 7 | 3 chiếc | Rad Attack: 2 máy bay, 1200$, 7 |
| Nuclear Heart | Venom Minibots: 3 con bắn tia phóng xạ vào lính | 1000$, 5 | | không có |
| Nuclear Converter | Nuclear Enchantment: xe -30% giáp, +30% sát thương, bắn nhanh 10%, chạy nhanh 15%, 20 giây | 1000$, 6,5 | cần Converter | Irradiation 800 đến 1000$, 5 đến 6,5 |

## Latin Union (đã chốt, chưa làm)
| Công trình | Chiêu | Giá, hồi | Mental Omega |
|---|---|---|---|
| Commissariat | Resistance Training: bộ binh ra nhanh hơn 50%, 45 giây | miễn phí, 5 | không có |
| Radar Tower | Flame Turret | 500$, 4,5 | Flame Tower 500$, 4,5 |
| Latin War Lab | Smoke Bombs: địch giảm 50% sát thương, 12 giây | 1000$, 6 | Smoke Bombs 1000$, 6 |
| Latin War Lab | Ambush: 3 Camaleon | 2200$, 6 | Motor Ambush: 3 lính, 2000$, 5,5 |
| Napalm Storage | Napalm Surge: Vulcan, Firebrand, Camaleon, Colibri gây thêm cháy, 20 giây | 800$, 5,5 | không có |
| Napalm Storage | Wall Destroyer: tên lửa phá một nhà trú quân hoặc tường | 1200$, 8,5 | Wallbuster 1200$, 8,5 |
