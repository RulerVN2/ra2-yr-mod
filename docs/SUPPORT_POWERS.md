# Chiêu hỗ trợ: ba phe Xô Viết, Pacific Coalition và Bomber Run của America

Cách xếp theo Mental Omega: nhà đầu trận có một chiêu nhẹ, nhà nghiên cứu giữ các chiêu chính, gần như chiêu nào cũng tốn tiền. Thời gian hồi tính bằng phút; 1 giây = 15 khung hình.

## Nga (đã có từ bản 115)
| Công trình | Chiêu | Giá, hồi | Có Ural Secret Center | Mental Omega |
|---|---|---|---|---|
| Commissariat | Instant Shelter (`SVFieldBunkerSW`): một Battle Bunker | 800$, 5,5 | | Instant Shelter 800$, 5,5 |
| Radar Tower | Emergency Grid (`SVGridSW`): +1000 điện trong 30 giây | 500$, 5 | +1200 điện | không có |
| Red Star Citadel | Tank Drop (`SVTankDropSW`): 4 Rhino, 2 Medved APC | 3500$, 8 | 5 Rhino | 4 xe chống tăng, 2400$, 6,5 |
| Red Star Citadel | Tesla Overload (`SVOverloadSW`): Tesla Groza, Rhino, Volt Trooper, Boris cả bản đồ +25% sát thương, 10 giây | 1000$, 5 | 15 giây | Overcharge: +50%, 20 giây, vùng 5 ô, 1000$, 5 |
| Red Star Citadel | Terror Drop (`SVTerrorDropSW`): 2 Terror Drone | 1100$, 5 | | 2 Terror Drone, 1100$, 5 |
| Ural Secret Center | Elite Training (`SVEliteTrainSW`): 45 giây | 1500$, 8 | cần Ural | Elite Reserves 1500$, 8, khoảng 1,5 phút |

- **Phần thưởng của Ural** là một bản riêng của chiêu (đuôi `USW`). Có Ural thì bản mạnh thay bản thường, nhờ `SW.AuxBuildings` và `SW.NegBuildings`, như Cryoshot và Cryospear của MO. Lúc đổi, chiêu hồi lại từ đầu. Không làm bằng nút ẩn gọi kèm (`SW.Next`), vì Ares chỉ ẩn được nút của chiêu tự bắn.
- **Emergency Grid** và **Elite Training** tạo một nhà ẩn ngoài bản đồ (`LimboDelivery` của Phobos), tự mất khi hết giờ (`AutoDeath`). Nhà ẩn không giữ người chơi sống (`KeepAlive=no`), không tính điểm. Grid có `IsPowered=no` nên vẫn hồi và bấm được khi mất điện.
- **Elite Training** dùng Academy của Ares: cấp bậc đặt lúc đơn vị *bắt đầu* sản xuất. Áp dụng cho Conscript, Flak Trooper, Rhino, Medved APC, War Miner. Chó, Engineer và Terror Drone không lên cấp được theo luật game. Xe thả bằng Tank Drop trong lúc này cũng là tinh nhuệ, vì cũng là đơn vị mới tạo.
- **Tesla Overload** không cộng dồn; mũi tên xanh nhỏ chỉ lên (`SVOVA`) hiện cạnh từng đơn vị.
- Bấm nút là chạy ngay, không phải chọn chỗ, với Emergency Grid, Tesla Overload, Elite Training (`SW.UseAITargeting=yes`, như Elite Reserves của MO). Máy tính cũng dùng các chiêu này.
- Instant Shelter chỉ còn ở Nga: Eastern Bastion có Efficient Training từ bản 116, Latin Union có Resistance Training từ bản 118.

## Eastern Bastion (đã có từ bản 116)
| Công trình | Chiêu | Giá, hồi | Có Nuclear Converter | Mental Omega |
|---|---|---|---|---|
| Commissariat | Efficient Training (`EBTrainSW`): bộ binh -20% giá, 45 giây | miễn phí, 5 | | không có |
| Radar Tower | Armor Reinforcement (`EBReinfSW`): mọi xe nhận ít hơn 15% sát thương, 8 giây | 500$, 5 | 10 giây | không có |
| Nuclear Heart | Nuclear Drones (`EBDroneSW`): 2 drone tự sát, mỗi chiếc để lại một vùng phóng xạ | 1200$, 7 | 3 drone | Rad Attack: 2 máy bay, 1200$, 7 |
| Nuclear Heart | Venom Minibots (`EBMinibotSW`): 3 nhện nhỏ thả dù | 1000$, 5 | | gần với Terror Drop: 2 Terror Drone, 1100$, 5 |
| Nuclear Converter | Nuclear Enchantment (`EBEnchantSW`): 20 giây, mọi xe +30% sát thương, bắn nhanh hơn 10%, chạy nhanh hơn 15%, -30% giáp | 1000$, 6,5 | cần Converter | Irradiation: 800 đến 1000$, 5 đến 6,5 |

- **Efficient Training** là một nhà ẩn kiểu Industrial Plant (`FactoryPlant`, `InfantryCostBonus=.8`) tự mất sau 45 giây; game tính lại giá lúc nhà ẩn xuất hiện và lúc nó mất.
- **Nuclear Drones** dùng kiểu `EMPulse`, như Wallbuster phóng từ nhà nghiên cứu của MO. Game chỉ cho một viên đạn mỗi lần phóng, nên viên đầu không có hình, nổ ngay ở miệng phóng (`Trajectory.Straight.DetonationDistance` rất lớn) và tách thành 2 hoặc 3 drone thật (`Airburst.UseCluster`, `AroundTarget`). Drone tự dẫn (`ROT=20`, `Acceleration=10`, như Wallbuster của MO). Tới bản 124 dùng `Trajectory=Bombard`: bắn xa thì leo quá chậm, bay lố qua mục tiêu, gần mép map thì mất luôn. Nuclear Heart phải còn điện. Không nhắm được sát nhà (dưới 4 ô).
- Mỗi drone 170 sát thương, vùng 2,5 ô: chết bộ binh, xe hạng nặng mất khoảng một phần tư máu, nhà mất ít. Phóng xạ 180 (MO: 250 nhưng máy bay chỉ gây 20 sát thương). Có hại cả quân mình.
- **Venom Minibot (`EBVNM`)** nhỏ hơn Terror Drone, là xe dùng SHP xếp khung như Terror Drone (`tools/make_minibot.py`). Tia phóng xạ mạnh với bộ binh, để lại ô nhiễm xạ, gần như vô hại với xe, không bắn được công trình. 110 máu, không bị nhiễm xạ, không bị điều khiển tâm trí, không mua được trong xưởng.
- **Nuclear Enchantment**: giáp x 0,7 nghĩa là nhận thêm 43% sát thương; sát thương gây ra theo thời gian cũng tăng 43% (1,3 x 1,1). Dùng để đánh nhanh, không dùng để chống đỡ.
- Biểu tượng trạng thái: khiên xanh dương nhỏ bên trái (Armor Reinforcement), mũi tên xanh lá chỉ lên bên phải (Nuclear Enchantment). Hai chiêu dùng cùng lúc thì hiện cả hai, không đè nhau.

## Latin Union (đã có từ bản 118)
| Công trình | Chiêu | Giá, hồi | Mental Omega |
|---|---|---|---|
| Commissariat | Resistance Training (`LTTrainSW`): bộ binh ra nhanh hơn 50%, 45 giây | miễn phí, 5 | không có |
| Radar Tower | Flame Turret (`LTFlameTurretSW`): một tháp phun lửa 650 máu, tầm 6,5 | 500$, 4,5 | Flame Tower 500$, 4,5 |
| Latin War Lab | Smoke Bombs (`LTSmokeSW`): địch trong khói gây ít hơn 50% sát thương, 12 giây | 1000$, 6 | Smoke Bombs 1000$, 6, cùng mức giảm và thời gian |
| Latin War Lab | Ambush (`LTAmbushSW`): 3 Camaleon hiện ra từ màn khói | 2200$, 6 | Motor Ambush: 3 lính, 2000$, 5,5 |
| Napalm Storage | Napalm Surge (`LTSurgeSW`): Vulcan, Firebrand, Camaleon, Colibri đốt thêm ở mỗi phát trúng, 20 giây | 800$, 5,5 | không có |
| Napalm Storage | Wall Destroyer (`LTWallSW`): tên lửa phá một nhà trú quân hoặc tường trong 3 ô | 1200$, 8,5 | Wallbuster 1200$, 8,5 |

- **Resistance Training** đặt hai công trình vô hình (`LTTRAINB`, ô `0x0`) có `Factory=InfantryType`, tự mất sau 45 giây. Game nhân thời gian với `BuildTime.MultipleFactory` cho mỗi nhà lính thêm; bộ binh Latin dùng .8165 nên hai nhà cho 1 / .8165² = 1,5 lần. Không dùng `LimboDelivery` như Efficient Training: game chỉ cộng số nhà lính khi nhà đặt thật xuống bản đồ, nhưng lại trừ khi nhà ẩn mất đi, nên số nhà lính sẽ sai. `Factory.ExplicitOnly=yes` để không lính nào ra từ đó. Vì hệ số này ghi trên từng lính, Barracks thứ hai thật giờ rút thời gian 18% thay vì 15% cho bộ binh Conscript, Engineer, chó, Desolator, Flak Trooper, Terrorist, Crazy Ivan của cả ba phe Xô Viết.
- **Smoke Bombs** là một máy bay (`SpyPlane`) thả bom dọc đường bay. Công trình, phòng thủ và máy bay không bị; quân mình và đồng minh không bị. Không cộng dồn, mỗi đơn vị một biểu tượng nhỏ.
- **Napalm Surge** dùng Crit của Phobos: các đầu đạn có `Crit.Chance=0`, chỉ đơn vị mang `LTSurgeAE` mới được `Crit.ExtraChance=1`, nên lúc thường không đổi gì.
- **Wall Destroyer** kiểu `EMPulse`, phóng từ Napalm Storage, tên lửa tự dẫn như Wallbuster của MO (tới bản 124 dùng Bombard nên bắn xa hay trượt, xem Nuclear Drones). Các nhà dân trú quân được mang lớp giáp riêng (`garwood`, `garsteel`, `garconc`), Battle Bunker mang lớp `bunker`; với mọi vũ khí khác các lớp này tính y như lớp gốc. Xe mất khoảng 90 máu, công trình thường khoảng 90, tháp phòng thủ khoảng 220.
- **Flame Turret** không cần điện, không tính là công trình của căn cứ nên không xây lan từ nó được.

## Pacific Coalition (bản 129)
| Công trình | Chiêu | Giá, hồi | Mental Omega |
|---|---|---|---|
| Air Force Command | Recon Drone (`PAReconSW`): drone Kagami không vũ khí, sống 45 giây | miễn phí, 4 | Scout Raven miễn phí, 4 |
| Missile Command | Cryo Strike (`PACryoStrikeSW`): lính và xe nhẹ trong 2 ô đứng yên 12 giây | 800$, 4 | Cryoshot 800$, 4, 15 giây |
| Missile Command, có Cryo Nexus Spire | Cryo Storm (`PACryoStormSW`): mọi quân mặt đất trong 2,5 ô, thêm giáp -15% | 1000$, 5 | Cryospear 1000$, 5, 18 giây |
| Missile Command | Rocket Rain (`PARocketRainSW`): khoảng 14 rocket, mỗi quả 100 sát thương, vùng 3 ô | 1200$, 7 | Rad Attack 1200$, 7 |
| Cryo Nexus Spire | Cryo Shells (`PACryoShellsSW`): Arashi bắn thêm hơi lạnh, hơi lạnh của Fubuki lan 1,25 ô | tự động | không có |

- Quân bị đóng băng **vẫn bắn được**, chỉ không đi được. Hại cả quân mình. Không ảnh hưởng công trình và máy bay.
- Vòng tròn trên mặt đất hiện trước khi tên lửa chạm đất, để đối phương kịp tránh.
- **Cách làm:** `EMPulse` để tên lửa phóng thấy được ở nhà (`EMPulse.PulseBall`); chỗ trúng là chuỗi hoạt ảnh `SW.Animation`, vụ nổ do hoạt ảnh kích vũ khí (`Weapon=` của Phobos). Phobos lấy `Damage` **của hoạt ảnh** làm sát thương, không lấy của vũ khí.
- Mảng băng và vòng ngắm dùng `Layer=surface`. Với `Layer=ground`, băng vẽ đè lên xe đứng phía sau (thấy trong game thật).
- **Cryo Shells** đổi `PAZEP` thành `PAZEPC` (cùng chỉ số, thêm làm chậm 30%) và `PAFBK` thành `PAFBKC` (cùng sát thương, tầm thêm 0,5 ô, hơi lạnh lan 1,25 ô) bằng `Convert0`, `Convert1`. Từ bản 130 nằm ở Cryo Nexus Spire thay vì Battle Lab.

## America: Bomber Run (bản 130)
| Công trình | Chiêu | Giá, hồi | Mental Omega |
|---|---|---|---|
| Air Force Command HQ, có Battle Lab | Bomber Run (`USBomberRunSW`): một B-52 thả 12 bom thành vệt dài khoảng 9 ô | 1200$, 7,5 | Black Widow 1200$, 7,5, một máy bay |

- Mẫu B-52, tranh và ý tưởng từ gói của tác giả mod; voxel tạc lại (`tools/make_b52.py`), sải cánh 118, dài 116 (B-52 của MO 140 x 119).
- Gói gốc miễn phí, hồi 4 phút, 6 quả 190 nổ lan 2,2 ô vào một chỗ. Bản này tốn tiền và rải bom dọc đường bay: mỗi quả 125, nổ lan 1,8 ô. Thử trong game: lính trong vệt bom chết; xe ngay giữa vệt chết (Rhino nguyên máu đứng đúng tâm cũng chết); xe lệch 2 ô còn sống. Công trình và tháp phòng thủ nhận 30 đến 70%.
- Máy bay 900 máu, đối phương bắn rơi được trước khi thả hết bom. Bom hại cả quân mình.
- `Strafing=yes` với `Strafing.Shots=12`: mỗi quả rơi thẳng dưới đường bay. `Range=9` để vệt bom chia đều hai bên điểm chọn.
