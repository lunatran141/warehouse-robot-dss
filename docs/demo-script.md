# Kịch bản demo Warehouse Robot DSS

- **Phụ trách:** Nguyễn Khánh Vân.
- **Thời lượng:** Tối đa 15 phút, gồm 13 phút trình bày/demo và 2 phút hỏi đáp.
- **Bản tham chiếu:** Commit `e79b03e`.
- **Commit thực tế mở khi demo:** `[điền kết quả git rev-parse --short HEAD trước buổi trình bày]`.
- **Môi trường:** NetLogo 7.0.4, mô hình `model/WarehouseRobot.nlogox`.
- **Slide trình chiếu:** `[điền link hoặc tên file PowerPoint/Canva/PDF]`.
- **Video dự phòng:** `[điền link hoặc vị trí file MP4]`.

## Mục tiêu

Trình bày luồng từ chọn tham số, quan sát robot xử lý đơn, tạo sự cố, so sánh chiến lược, đổi mục tiêu quản lý và đọc khuyến nghị. Người quản lý cân nhắc lý do và đánh đổi để quyết định cuối cùng.

## Phân bổ thời gian

| Thời gian | Nội dung | Phụ trách |
|---|---|---|
| 00:00–01:00 | Bài toán và câu hỏi quyết định | TV1 |
| 01:00–02:00 | Mô hình kho, robot và pin | TV2 |
| 02:00–03:00 | Đơn hàng và ba chiến lược | TV3 |
| 03:00–04:00 | KPI, trọng số và xếp hạng | TV5 |
| 04:00–05:30 | Màn 1 – Kho bình thường | TV1, TV2, TV3 |
| 05:30–07:00 | Màn 2 – Tạo sự cố chủ động | TV4 |
| 07:00–10:30 | Màn 3 – So sánh và đổi mục tiêu quản lý | TV5 |
| 10:30–11:30 | Thiết kế thực nghiệm và kết quả tổng hợp | TV1 |
| 11:30–12:00 | Nhận xét và giới hạn mô hình | TV4 |
| 12:00–13:00 | Quyết định của người quản lý và câu kết | TV3 |
| 13:00–15:00 | Hỏi đáp | Cả nhóm |

**Điều phối:** TV3 theo dõi thời gian. Nếu phần chạy trực tiếp vượt mốc chờ đã định, chuyển sang video hoặc ảnh kết quả chuẩn bị trước.

---

# Phần 1. NỘI DUNG SLIDE

## Slide 1 — Bài toán và câu hỏi ra quyết định

**Phụ trách:** TV1 · **Thời lượng:** 00:00–01:00.

- Nhiều robot cùng nhận đơn, lấy hàng, giao hàng và sạc pin.
- Lượng đơn, mức pin, tắc nghẽn và sự cố ảnh hưởng đến hiệu quả điều phối.

> **Câu hỏi:** Với điều kiện kho và mục tiêu hiện tại, nên chọn chiến lược nào và chấp nhận đánh đổi gì?

**Tham số → Mô phỏng → Đo chỉ số → Xếp hạng → Giải thích → Người quản lý quyết định.**

![Ảnh minh họa giao diện kho ở kịch bản Peak](evidence/T12/End-to-End/33a-peak-interface-upper.webp)

*Nguồn ảnh: Minh chứng kiểm thử của nhóm, kịch bản Peak. File `docs/evidence/T12/End-to-End/33a-peak-interface-upper.webp`. Ảnh dùng để giới thiệu bố cục kho.*

---

## Slide 2 — Mô hình kho, robot và pin

**Phụ trách:** TV2 · **Thời lượng:** 01:00–02:00.

- **Kho 33 × 33:** Lối đi, kệ, khu lấy hàng, khu giao hàng, trạm sạc và vùng chờ.
- **Robot:** Nhận nhiệm vụ, di chuyển, giao hàng, chờ, sạc hoặc hỏng.
- Mỗi bước di chuyển thành công tiêu hao **1 đơn vị pin**.
- Robot rảnh có pin **dưới 20%** đi sạc.
- Ngay sau khi giao xong, robot có pin **≤20%** được đưa đi sạc.
- Tại trạm, robot sạc đến **ít nhất 95%** rồi trở lại rảnh.

*Minh họa bằng phần bản đồ của ảnh Slide 1, chỉ vào một robot và trạm sạc.*

*Nguồn code: `model/src/environment.nls`, `model/src/robot.nls`, `model/src/battery.nls`.*

---

## Slide 3 — Đơn hàng và ba chiến lược điều phối

**Phụ trách:** TV3 · **Thời lượng:** 02:00–03:00.

**Đơn hàng:** Chờ → Được phân công → Đã lấy → Hoàn thành.

**Hạn giao:** Đơn ưu tiên **45 tick**, đơn thường **90 tick** kể từ lúc tạo.

| Chiến lược | Cách chọn robot đủ điều kiện |
|---|---|
| **Nearest – Gần nhất** | Gần điểm lấy hàng nhất |
| **Least workload – Ít tải nhất** | Đã hoàn thành ít đơn nhất, sau đó xét khoảng cách |
| **Multi-criteria – Đa tiêu chí** | Xét khoảng cách, pin, tải, độ gấp và tắc nghẽn |

**Phần giải thích:** Chuyển kết quả xếp hạng thành lý do định lượng và cảnh báo đánh đổi.

*Nguồn: `model/src/orders.nls`, `model/src/basic-strategies.nls`, `model/src/decision-engine.nls`.*

---

## Slide 4 — Các chỉ số đánh giá và cách xếp hạng

**Phụ trách:** TV5 · **Thời lượng:** 03:00–04:00.

| Chỉ số đánh giá | Chiều tốt |
|---|---|
| Thời gian hoàn thành | Thấp ↓ |
| Tỷ lệ đúng hạn | Cao ↑ |
| Năng lượng mỗi đơn | Thấp ↓ |
| Cân bằng tải | Cao ↑ |
| Khả năng phục hồi | Cao ↑ |

**Đo chỉ số → Chuẩn hóa → Áp trọng số theo mục tiêu → Tính điểm → Xếp hạng.**

**Tỷ lệ đúng hạn:** Đếm đơn hoàn thành đúng hạn trên tập đơn đã hoàn thành hoặc đã quá hạn.

**Thử thay đổi mục tiêu:** Giữ kịch bản cao điểm và seed 10, đổi **Cân bằng → Tiết kiệm năng lượng**, chạy lại và quan sát khuyến nghị.

*Nguồn: `model/src/metrics.nls`, `model/src/decision-engine.nls`.*

---

## Slide 5 — Demo màn 1: Kho vận hành bình thường

**Phụ trách:** TV1, TV2, TV3 · **Thời lượng:** 04:00–05:30.

**Normal · Nearest · Balanced · seed 10**

**Setup → Go**

Quan sát:

1. Robot nhận nhiệm vụ, đi lấy và giao hàng.
2. Nhãn pin thay đổi khi di chuyển.
3. Biểu đồ **Completed vs Pending Orders** cập nhật.

**Cấu hình bình thường:** 8 robot, pin ban đầu 100%, xác suất sinh đơn mỗi tick 0,20 và xác suất sự cố 0.

*Nguồn: `model/src/scenarios.nls`. Chuyển sang NetLogo để minh họa trực tiếp.*

<!-- Sau khi tập, có thể chèn ảnh Normal do nhóm tự chụp. Ghi rõ kịch bản, seed và phiên bản dùng để chụp. -->

---

## Slide 6 — Demo màn 2: Robot gặp sự cố

**Phụ trách:** TV4 · **Thời lượng:** 05:30–07:00.

**Kịch bản nền:** Incidents / Nearest / Balanced / seed 10.

### Thiết lập minh họa

- Tạm đặt xác suất sự cố tự phát bằng 0 sau khi khởi tạo.
- Chạy 10 tick.
- Chủ động làm hỏng một robot đang giữ đơn trong 30 tick.

**Quan sát:** Robot chuyển đỏ → Nhả đơn về hàng chờ → Tiếp tục mô phỏng để phân công lại.

![Giao diện kịch bản có sự cố trong minh chứng kiểm thử](evidence/T12/Retest/02-e2e-retest-interface-upper.png)

*Nguồn ảnh: `docs/evidence/T12/Retest/02-e2e-retest-interface-upper.png`, minh họa kịch bản Incidents. Lượt demo sử dụng sự cố được kích hoạt chủ động.*

*Nguồn code: `model/src/incidents.nls`, procedure `break-robot`.*

---

## Slide 7 — Demo màn 3: So sánh và thay đổi mục tiêu quản lý

**Phụ trách:** TV5 · **Thời lượng:** 07:00–10:30.

### A. Mục tiêu cân bằng

**Peak / Balanced / seed 10**

**Setup → Run Comparison**

| Nội dung | Multi-criteria | Nearest |
|---|---:|---:|
| Điểm tổng hợp | **0,787** | 0,742 |
| Thời gian hoàn thành (tick/đơn) | **111,63** | 116,00 |
| Năng lượng mỗi đơn (đơn vị pin) | **111,06** | 114,31 |
| Tỷ lệ đúng hạn | 3,31% | **3,91%** |

- **Lý do 1:** Nhanh hơn khoảng **4,37 tick/đơn** theo phần giải thích được xuất.
- **Lý do 2:** Tiết kiệm **3,25 đơn vị pin/đơn**.
- **Đánh đổi:** Đúng hạn thấp hơn khoảng **0,6 điểm phần trăm**.
- **Cảnh báo sát điểm:** Chênh lệch **0,045 < 0,05**.

![Bảng xếp hạng ở kịch bản cao điểm với mục tiêu cân bằng](evidence/T12/End-to-End/34-e2e-peak-balanced-ranking.png)

*Nguồn ảnh: `docs/evidence/T12/End-to-End/34-e2e-peak-balanced-ranking.png`. Cắt vùng Strategy Ranking khi làm slide.*

*Nguồn số liệu: `docs/evidence/T12/Retest/01-e2e-retest-results.txt`, đoạn Peak.*

### B. Đổi sang mục tiêu tiết kiệm năng lượng

Giữ **Peak / seed 10**, đổi **Balanced → Save Energy**, bấm **Run Comparison**.

| Mục tiêu | Hạng 1 | Điểm hạng 1 | Hạng 2 |
|---|---|---:|---|
| Cân bằng | Multi-criteria | 0,787 | Nearest |
| Tiết kiệm năng lượng | Nearest | 0,900 | Multi-criteria |

**Trong lượt mới:**

- Nearest tiết kiệm khoảng **4,95 đơn vị pin/đơn** so với Multi-criteria theo phần giải thích được xuất.
- Đánh đổi là thời gian hoàn thành cao hơn **3,6 tick/đơn**.

*Nguồn thứ hạng: `experiments/results/t11-dss-goal-matrix.csv`, dòng Peak / Save Energy / seed 10. Phần giải thích đã được đối chiếu bằng lượt chạy lại NetLogo 7.0.4.*

**Lưu ý:** Đổi mục tiêu cập nhật cả trọng số xếp hạng và trọng số điều phối Multi-criteria. Các chỉ số sau khi chạy lại có thể thay đổi.

<!-- Bổ sung ảnh hoặc video Save Energy từ lượt tập. Đọc số của lượt mới, tránh dùng lại KPI Multi-criteria của Balanced. -->

---

## Slide 8 — Thiết kế thực nghiệm và kết quả tổng hợp

**Phụ trách:** TV1 · **Thời lượng:** 10:30–11:30.

### Quy mô thực nghiệm

- **120 lượt đo chỉ số:** 4 kịch bản × 3 chiến lược × 10 seed.
- **240 lượt so sánh:** 4 kịch bản × 6 mục tiêu quản lý × 10 seed.
- Báo cáo dùng **trung bình ± độ lệch chuẩn** để đánh giá kết quả qua nhiều lượt chạy.

### Kịch bản cao điểm qua 10 seed

| Chiến lược | Thời gian ↓ (tick/đơn) | Đúng hạn ↑ (%) | Năng lượng ↓ (pin/đơn) |
|---|---:|---:|---:|
| Nearest | **109,98 ± 3,54** | 4,13 ± 0,62 | **114,12 ± 3,86** |
| Least workload | 111,27 ± 4,56 | 3,55 ± 1,05 | 119,53 ± 5,93 |
| Multi-criteria | 112,32 ± 3,32 | **4,49 ± 0,99** | 114,56 ± 1,58 |

**Nhận xét:** Nearest có thời gian hoàn thành và năng lượng mỗi đơn trung bình thấp nhất. Multi-criteria có tỷ lệ đúng hạn trung bình cao nhất.

*Nguồn: `docs/experiments.md`, mục 3.2; `experiments/results/t11-kpi-summary.csv`.*

*Bảng tổng hợp 10 seed. Kết quả màn demo thuộc riêng seed 10. Các chiến lược dùng cùng cấu hình và tập seed, nhưng số đơn có thể khác do diễn biến sử dụng chuỗi ngẫu nhiên.*

---

## Slide 9 — Nhận xét và giới hạn mô hình

**Phụ trách:** TV4 · **Thời lượng:** 11:30–12:00.

### Số lượt đứng hạng 1 trong 240 lượt so sánh

- **Nearest:** 93 lượt — 38,8%.
- **Multi-criteria:** 75 lượt — 31,3%.
- **Least workload:** 72 lượt — 30,0%.

> **Lựa chọn phụ thuộc vào tình trạng kho và mục tiêu quản lý.**

**Phạm vi thử nghiệm:** Lưới 33 × 33, tìm đường cục bộ, 300 tick và tập seed đã thử.

*Nguồn: `experiments/results/t11-dss-matrix-summary.csv`, `docs/experiments.md`, `model/src/routing.nls`.*

<!-- Dựng một biểu đồ cột ngang từ ba số 93, 75 và 72. Giữ một kết luận chính trên slide. -->

---

## Slide 10 — Người quản lý quyết định và hỏi đáp

**Phụ trách:** TV3 và cả nhóm · **Thời lượng:** 12:00–15:00.

### Quyết định minh họa

Với **Peak / Save Energy / seed 10**, người quản lý chọn **Nearest** vì:

- Điểm tổng hợp cao nhất theo mục tiêu tiết kiệm năng lượng.
- Năng lượng mỗi đơn thấp hơn Multi-criteria trong lượt mới.
- Chấp nhận thời gian hoàn thành cao hơn **3,6 tick/đơn**.

> **Hệ thống đưa ra khuyến nghị tham khảo. Người quản lý đưa ra quyết định cuối cùng.**

### 13:00–15:00 — Hỏi đáp

- **TV1:** Vòng lặp mô phỏng, giao diện và cấu hình kho.
- **TV2:** Robot, pin và kiểm thử.
- **TV3:** Đơn hàng, hai chiến lược cơ sở và giải thích khuyến nghị.
- **TV4:** Tìm đường, tắc nghẽn và sự cố.
- **TV5:** Chỉ số đánh giá, trọng số, xếp hạng và thực nghiệm.

*Nguồn quyết định minh họa: Lượt Peak / Save Energy / seed 10. Kết luận áp dụng cho chính cấu hình này.*

---

# Phần 2. SCRIPT

## I. Bài toán và câu hỏi ra quyết định | 00:00–01:00 | TV1

**Màn hình:** Slide 1.

> “Trong kho, nhiều robot cùng nhận đơn và di chuyển. Lượng đơn tăng, pin thấp hoặc sự cố có thể làm thay đổi hiệu quả điều phối.
>
> Câu hỏi của nhóm là: với điều kiện kho và mục tiêu hiện tại, nên chọn chiến lược gần nhất, ít tải nhất hay đa tiêu chí, và chấp nhận đánh đổi gì?
>
> Hệ thống mô phỏng các phương án, đo kết quả rồi tạo khuyến nghị có giải thích. Mời bạn tiếp theo giới thiệu mô hình kho và robot.”

---

## II. Mô hình kho, robot và pin | 01:00–02:00 | TV2

**Màn hình:** Slide 2, chỉ robot và trạm sạc.

> “Kho được chia thành lưới 33 × 33 ô, gồm lối đi, kệ, khu lấy hàng, khu giao hàng và trạm sạc. Robot và đơn hàng là hai loại tác tử.
>
> Robot có thể nhận việc, lấy hàng, giao hàng, chờ, sạc hoặc hỏng. Mỗi bước di chuyển thành công tiêu hao một đơn vị pin.
>
> Khi rảnh, robot có pin dưới 20% sẽ đi sạc. Ngay sau khi giao xong, robot có pin từ 20% trở xuống cũng được đưa đi sạc. Tại trạm, robot sạc đến ít nhất 95%. Mời bạn tiếp theo trình bày đơn hàng và cách phân công.”

---

## III. Đơn hàng và ba chiến lược | 02:00–03:00 | TV3

**Màn hình:** Slide 3.

> “Mỗi đơn đi từ hàng chờ đến được phân công, đã lấy hàng và hoàn thành. Đơn ưu tiên có hạn 45 bước thời gian, đơn thường có hạn 90 bước kể từ lúc tạo.
>
> Nearest chọn robot đủ điều kiện gần điểm lấy hàng nhất. Least workload ưu tiên robot đã hoàn thành ít đơn nhất. Multi-criteria xét khoảng cách cùng pin, tải công việc, độ gấp và tắc nghẽn.
>
> Phần giải thích khuyến nghị chuyển kết quả xếp hạng thành lý do định lượng và cảnh báo đánh đổi. Tiếp theo là cách hệ thống đo và chấm điểm các phương án.”

---

## IV. Chỉ số đánh giá, trọng số và xếp hạng | 03:00–04:00 | TV5

**Màn hình:** Slide 4.

> “Nhóm dùng năm chỉ số gồm thời gian hoàn thành, tỷ lệ đúng hạn, năng lượng mỗi đơn, cân bằng tải và khả năng phục hồi.
>
> Hệ thống chuẩn hóa các chỉ số, áp trọng số theo mục tiêu quản lý rồi xếp hạng. Tỷ lệ đúng hạn tính cả các đơn còn tồn đã quá hạn trong mẫu số.
>
> Ở màn cuối, nhóm sẽ đổi mục tiêu từ cân bằng sang tiết kiệm năng lượng để quan sát khuyến nghị thay đổi.”

---

## V. Màn 1 – Kho bình thường | 04:00–05:30 | TV1, TV2, TV3

**Màn hình:** Slide 5 → NetLogo.

### 04:00–04:20 — TV1 thiết lập

**Thao tác:** Chọn Normal, Balanced, Nearest, seed 10 rồi bấm **Setup**.

> “Em chọn điều kiện kho bình thường, mục tiêu cân bằng và chiến lược gần nhất. Khi bấm Setup, mô hình tạo bản đồ cùng tám robot tại thời điểm bắt đầu.”

### 04:20–05:05 — TV1 bấm Go, TV2 chỉ robot

**Thao tác:** Bấm **Go**, chỉ vào robot đã chọn khi tập.

> “Robot này nhận nhiệm vụ, di chuyển đến khu lấy hàng rồi giao hàng. Màu và trạng thái thay đổi theo công việc đang làm. Nhãn phần trăm cho thấy mức pin trong quá trình di chuyển.”

### 05:05–05:30 — TV3 chỉ biểu đồ

**Thao tác:** Chỉ **Completed vs Pending Orders**.

> “Chiến lược gần nhất ưu tiên robot đủ điều kiện gần điểm lấy hàng nhất. Khi giao xong, số đơn hoàn thành tăng trên biểu đồ và được dùng để tính các chỉ số. Tiếp theo, nhóm tạo một sự cố để minh họa phản ứng của hệ thống.”

**Chuyển màn:** Tắt Go nếu còn chạy.

**Dự phòng:** Nếu tới 04:50 hình chưa đủ rõ, chuyển đoạn Normal trong video, chỉ robot và biểu đồ đã chọn khi tập.

---

## VI. Màn 2 – Tạo sự cố chủ động | 05:30–07:00 | TV4

**Màn hình:** Slide 6 → NetLogo và Command Center ở chế độ Observer.

### 05:30–05:55 — Chuẩn bị trạng thái có đơn

**Thao tác:** Đảm bảo Go đã tắt. Dán một dòng vào Command Center:

```netlogo
set scenario-preset "Incidents" set management-goal "Balanced" set active-strategy "Nearest" set sim-seed 10 setup set incident-prob 0 repeat 10 [ go ]
```

> “Em dùng kịch bản có sự cố, tạm tắt sự cố tự phát và chạy mười bước. Sau đó em chủ động làm hỏng một robot đang giữ đơn để thấy rõ việc thu hồi đơn.”

### 05:55–06:20 — Làm hỏng robot đang giữ đơn

Dán một dòng:

```netlogo
let candidates robots with [current-order != nobody and robot-state != "broken"] ifelse any? candidates [ let victim min-one-of candidates [who] let ord [current-order] of victim break-robot victim 30 show (list "ROBOT" [who] of victim "STATE" [robot-state] of victim "ORDER" [who] of ord "ORDER-STATUS" [order-status] of ord "ASSIGNED-ROBOT" [assigned-robot] of ord) ] [ show "Khong co robot dang giu don - mo video du phong" ]
```

**Thao tác:** Chỉ vào robot đỏ và kết quả Command Center.

> “Robot này chuyển sang trạng thái hỏng trong 30 bước. Đơn đang giữ được trả về hàng chờ và tách khỏi robot, để hệ thống có thể phân công cho robot khác.”

### 06:20–06:45 — Tiếp tục xử lý

Bấm Go ở tốc độ phù hợp để quan sát, hoặc chạy:

```netlogo
repeat 5 [ go ] show total-orders-reassigned show count orders with [was-reassigned? and order-status != "waiting"]
```

> “Khi tiếp tục mô phỏng, đơn được đưa vào vòng phân công lại. Việc đơn có được nhận ngay hay chưa phụ thuộc vào robot đang sẵn sàng.”

### 06:45–07:00 — Chuyển màn

> “Tình huống vừa rồi giúp quan sát cách hệ thống xử lý khi một robot không thể tiếp tục nhiệm vụ. Màn tiếp theo sẽ khởi tạo lại kho cao điểm để so sánh ba chiến lược.”

**Dự phòng:** Nếu đến 06:05 chưa chọn được robot đang giữ đơn hoặc thao tác lỗi, mở đoạn sự cố chủ động đã quay.

**Ghi chú cho người thao tác:** `trigger-manual-incident` tạo ngay một sự cố nhưng vẫn chọn ngẫu nhiên loại sự cố và robot. Kịch bản này dùng `break-robot` để minh họa robot đang giữ đơn.

---

## VII. Màn 3 – So sánh và đổi mục tiêu quản lý | 07:00–10:30 | TV5

**Màn hình:** Slide 7 → NetLogo.

### 07:00–07:45 — Chạy mục tiêu cân bằng

**Thao tác:** Chọn Peak, Balanced, Nearest, seed 10. Bấm **Setup → Run Comparison**.

> “Em chuyển sang kho cao điểm và chọn mục tiêu cân bằng. Khi bấm Run Comparison, hệ thống chạy ba chiến lược, đo các chỉ số rồi tính điểm và xếp hạng.”

**Mốc chuyển dự phòng:** Nếu tới 07:45 chưa có kết quả, mở đoạn Balanced đã quay.

### 07:45–08:40 — Giải thích kết quả

**Thao tác:** Chỉ Strategy Ranking, Recommendation và Trade-off Warning.

> “Chiến lược đa tiêu chí đứng đầu với 0,787 điểm, còn chiến lược gần nhất đạt 0,742 điểm.
>
> Theo phần giải thích được xuất, đa tiêu chí nhanh hơn khoảng 4,37 bước thời gian mỗi đơn và tiết kiệm 3,25 đơn vị pin mỗi đơn.
>
> Đánh đổi là tỷ lệ đúng hạn thấp hơn khoảng 0,6 điểm phần trăm. Chênh lệch điểm chỉ 0,045 nên hệ thống cảnh báo hai phương án sát điểm.
>
> Nếu mục tiêu của ca chuyển sang tiết kiệm năng lượng thì đề xuất sẽ thế nào?”

### 08:40–09:25 — Đổi sang tiết kiệm năng lượng

**Thao tác:** Giữ Peak và seed 10, đổi `management-goal` thành **Save Energy**, bấm **Run Comparison**.

> “Em đổi mục tiêu sang tiết kiệm năng lượng và chạy lại. Mục tiêu mới làm thay đổi trọng số chấm điểm và trọng số điều phối của chiến lược đa tiêu chí, nên kết quả vận hành cũng có thể thay đổi.”

**Mốc chuyển dự phòng:** Nếu tới 09:25 chưa có kết quả, mở đoạn Save Energy đã quay.

### 09:25–10:15 — Đọc khuyến nghị mới

> “Khuyến nghị đã đổi sang chiến lược gần nhất với 0,900 điểm. Đa tiêu chí đạt khoảng 0,286 điểm.
>
> Trong lượt mới, chiến lược gần nhất dùng ít hơn đa tiêu chí khoảng 4,95 đơn vị pin mỗi đơn theo phần giải thích được xuất. Đánh đổi là thời gian hoàn thành cao hơn 3,6 bước mỗi đơn.
>
> Người quản lý có thể thay đổi mục tiêu, xem phương án phù hợp và cân nhắc những bất lợi đi kèm.”

### 10:15–10:30 — Chuyển sang kết quả thực nghiệm

> “Hai lượt vừa rồi minh họa việc đổi mục tiêu ở một cấu hình cụ thể. Tiếp theo, nhóm trình bày kết quả qua nhiều lượt chạy để xem xu hướng và mức dao động của các chiến lược.”

**Ghi chú:** Nếu đã chuyển sang video dự phòng, tiếp tục phần so sánh theo video để giữ mốc thời gian.

---

## VIII. Thiết kế thực nghiệm và kết quả tổng hợp | 10:30–11:30 | TV1

**Màn hình:** Slide 8.

> “Màn vừa rồi là một lượt minh họa. Để đánh giá qua nhiều lượt, nhóm thực hiện 120 lượt đo trên bốn kịch bản, ba chiến lược và mười hạt giống ngẫu nhiên. Nhóm còn chạy 240 lượt so sánh theo sáu mục tiêu quản lý.
>
> Bảng này tổng hợp kết quả kho cao điểm bằng trung bình và độ lệch chuẩn. Chiến lược gần nhất có thời gian hoàn thành trung bình thấp nhất, khoảng 109,98 bước, và dùng khoảng 114,12 đơn vị pin mỗi đơn. Đa tiêu chí có tỷ lệ đúng hạn trung bình cao nhất, khoảng 4,49%.
>
> Vì vậy, lựa chọn cần gắn với mục tiêu người quản lý đang ưu tiên.”

**Thao tác:** Chỉ vào các ô được in đậm. Giải thích ngắn rằng dấu ± biểu diễn độ lệch chuẩn, thể hiện mức dao động giữa các lượt chạy.

**Chuyển lời:** “Mời bạn tiếp theo nêu nhận xét tổng hợp và giới hạn mô hình.”

---

## IX. Kết luận và hỏi đáp | 11:30–15:00 | Cả nhóm

### 11:30–12:00 — TV4 nêu giới hạn

**Màn hình:** Slide 9.

> “Qua 240 lượt so sánh, chiến lược dẫn đầu phụ thuộc vào điều kiện kho và mục tiêu quản lý. Kết quả hiện áp dụng trong phạm vi lưới 33 × 33, tìm đường cục bộ, thời lượng 300 bước và tập hạt giống ngẫu nhiên đã thử. Khi áp dụng vào kho khác, cần đối chiếu điều kiện vận hành thực tế.”

### 12:00–13:00 — TV3 quyết định và kết thúc trình bày

**Màn hình:** Slide 10.

> “Sau khi đổi mục tiêu sang tiết kiệm năng lượng trong ca cao điểm vừa chạy, tôi chọn chiến lược gần nhất. So với đa tiêu chí trong chính lượt này, tôi chấp nhận thời gian hoàn thành cao hơn 3,6 bước mỗi đơn.
>
> Với điều kiện và mục tiêu hiện tại, hệ thống đưa ra khuyến nghị tham khảo là chiến lược gần nhất vì đạt kết quả tốt ở năng lượng mỗi đơn và tỷ lệ đúng hạn so với đa tiêu chí trong lượt này. Đánh đổi chính là thời gian hoàn thành dài hơn. Người quản lý sẽ cân nhắc các thông tin này để đưa ra quyết định cuối cùng.
>
> Nhóm xin nhận câu hỏi.”

### 13:00–15:00 — Hỏi đáp

- **TV1:** Vòng lặp mô phỏng, giao diện và cấu hình kho.
- **TV2:** Robot, pin và kiểm thử.
- **TV3:** Đơn hàng, hai chiến lược cơ sở và giải thích khuyến nghị.
- **TV4:** Tìm đường, tắc nghẽn, sự cố và giới hạn.
- **TV5:** Chỉ số đánh giá, trọng số, xếp hạng và thực nghiệm.

**Điều phối:** Người đúng chuyên môn trả lời trước. TV3 theo dõi mốc 15:00. Dùng bảng thực nghiệm đầy đủ làm tài liệu tra cứu khi cần.

---

## X. Slide, video dự phòng và kiểm tra trước buổi demo

### 1. Slide trình chiếu

- Dựng bộ slide thực tế từ Phần 1.
- Slide 9 giữ một biểu đồ phân bố và một kết luận.
- Để bảng thực nghiệm đầy đủ trong phụ lục.
- Xuất thêm PDF dự phòng.
- Link PowerPoint/Canva: `[điền]`.
- File PDF: `[điền]`.

### 2. Video dự phòng

Quay đủ:

1. Kho bình thường xử lý đơn và cập nhật biểu đồ.
2. Sự cố chủ động, đơn được nhả về hàng chờ.
3. Kho cao điểm với mục tiêu cân bằng và phần giải thích.
4. Đổi sang mục tiêu tiết kiệm năng lượng, xem thứ hạng và đánh đổi mới.

Video dùng đúng cấu hình, seed và phiên bản đã ghi trong tài liệu. Giữ rõ vùng tham số, kết quả và lời giải thích.

### 3. Mốc phát

- Kho bình thường: `[mm:ss]`.
- Sự cố chủ động: `[mm:ss]`.
- Kho cao điểm / Cân bằng đã hiện Done: `[mm:ss]`.
- Đổi sang Tiết kiệm năng lượng: `[mm:ss]`.
- Tiết kiệm năng lượng đã hiện Done: `[mm:ss]`.
- Link hoặc vị trí MP4: `[điền]`.

### 4. Checklist trước buổi trình bày

- Xác nhận mã commit thực tế bằng `git rev-parse --short HEAD`.
- Ghi riêng mã commit dùng chạy mô hình và phiên bản tài liệu nếu khác nhau.
- Tắt thông báo Windows và các ứng dụng có thể bật thông báo.
- Chỉnh zoom, cỡ chữ và bố trí NetLogo để nhìn rõ trên máy chiếu.
- Mở sẵn Command Center ở chế độ Observer.
- Chuẩn bị sẵn các lệnh màn sự cố.
- Thử độ phân giải, chế độ trình chiếu và âm thanh nếu video có lời.
- Lưu slide, PDF và MP4 trên máy, kiểm tra mở được khi không có mạng.
- Tránh lưu các giá trị slider đã thay đổi khi demo vào model.
- Chạy thử trọn luồng có bấm giờ, dành đủ hai phút hỏi đáp.
- Mỗi thành viên giải thích được phần mình phụ trách bằng ngôn ngữ dễ hiểu.

### 5. Kiểm tra khớp số liệu trước khi chốt

- Peak / Balanced / seed 10: Multi-criteria khoảng 0,787 điểm, Nearest khoảng 0,742.
- Peak / Save Energy / seed 10: Nearest khoảng 0,900 điểm, Multi-criteria khoảng 0,286.
- Lượt Save Energy phải đọc các chỉ số mới.
- Nếu kết quả khác trên bản nhóm chốt, cập nhật slide và video theo kết quả đã kiểm chứng.
- Ghi rõ số liệu nào thuộc một lượt minh họa, số liệu nào là trung bình qua nhiều lượt.
- Quyết định minh họa phải gắn với điều kiện kho và mục tiêu đang xét.

### 6. Nguồn số liệu và ảnh

- `docs/experiments.md`.
- `experiments/results/t11-kpi-summary.csv`.
- `experiments/results/t11-dss-matrix-summary.csv`.
- `experiments/results/t11-dss-goal-matrix.csv`.
- `docs/evidence/T12/Retest/01-e2e-retest-results.txt`.
- Ảnh trong `docs/evidence/T12/`.

### 7. Điều kiện bàn giao

- Có kịch bản đã review.
- Có slide trình chiếu và bản PDF.
- Có video dự phòng cùng các mốc phát.
- Đã tập đủ ba màn và thao tác đổi mục tiêu quản lý.
- Đã ghi nhận lượt tập tối đa 15 phút, gồm hai phút hỏi đáp.
- Đã điền đúng phiên bản dùng để demo.

**Trạng thái:** Tài liệu đã cập nhật. Việc hoàn tất được xác nhận sau khi có slide, video và kết quả chạy thử có bấm giờ.