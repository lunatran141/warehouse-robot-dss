# T14 – Kịch bản demo Warehouse Robot DSS

- **Phụ trách:** TV3 – Nguyễn Khánh Vân.
- **Thời lượng:** Tối đa 15 phút, gồm hỏi đáp.
- **Bản tham chiếu:** Commit `55aa930`, gồm nội dung đã merge của T12–T13. Trước buổi demo, nhóm xác nhận lại phiên bản trình chiếu.
- **Môi trường:** NetLogo 7.0.4, mô hình `model/WarehouseRobot.nlogox`.
- **Video dự phòng:** `[điền link hoặc vị trí file MP4 sau khi quay]`.

**Mục tiêu:** Trình bày luồng từ chọn tham số kho, quan sát robot xử lý đơn, so sánh ba chiến lược, đọc khuyến nghị và đánh đổi, đến quyết định cuối cùng của người quản lý.

**Chuẩn bị:** Mở sẵn slide, NetLogo, trang GitHub Actions và video dự phòng. TV3 theo dõi thời gian. TV1 thao tác màn 1, TV4 thao tác màn 2 và TV5 thao tác màn 3.

---

# Phần 1. NỘI DUNG SLIDE

## Slide 1 — Bài toán và câu hỏi ra quyết định

**Phụ trách:** TV1 · **Thời lượng:** 00:00–01:30.

### Bối cảnh

- Nhiều robot cùng nhận đơn, lấy hàng, giao hàng và sạc pin.
- Đơn tăng, tắc nghẽn và sự cố có thể làm thay đổi hiệu quả điều phối.
- Người quản lý cần cân nhắc tốc độ, đúng hạn, năng lượng, cân bằng tải và khả năng phục hồi.

### Câu hỏi quyết định

> Với điều kiện kho và mục tiêu hiện tại, nên dùng **Nearest**, **Least workload** hay **Multi-criteria**, và phải chấp nhận đánh đổi gì?

**Chọn tham số → Mô phỏng → Đo KPI → Xếp hạng → Giải thích → Người quản lý quyết định.**

![Toàn cảnh kho trên giao diện NetLogo](evidence/T12/End-to-End/33a-peak-interface-upper.webp)

*Nguồn ảnh: Minh chứng T12, file `docs/evidence/T12/End-to-End/33a-peak-interface-upper.webp`. Khi làm slide, có thể cắt phần bản đồ kho ở giữa ảnh.*

---

## Slide 2 — Mô hình kho, robot và pin

**Phụ trách:** TV2 · **Thời lượng:** 01:30–03:00.

### Không gian kho 33 × 33

Sáu loại ô gồm lối đi, kệ hàng, khu lấy hàng, khu giao hàng, trạm sạc và vùng chờ.

### Robot và cơ chế năng lượng

- Bảy trạng thái gồm `idle`, `assigned`, `to-pickup`, `carrying`, `waiting`, `charging`, `broken`.
- Mỗi bước di chuyển thành công tiêu hao 1 đơn vị pin.
- Robot rảnh kiểm tra pin dưới 20% để đi sạc.
- Ngay sau khi giao xong, robot có pin ≤20% được đưa đi sạc.
- Tại trạm, robot sạc theo `charge-rate` và trở lại rảnh khi pin đạt ít nhất 95%.

![Robot, nhãn pin và các khu vực trong kho](evidence/T12/End-to-End/33a-peak-interface-upper.webp)

*Nguồn ảnh: `docs/evidence/T12/End-to-End/33a-peak-interface-upper.webp`. Cắt cận bản đồ và chỉ vào robot, khu lấy hàng, khu giao hàng, trạm sạc.*

*Nguồn code: `model/src/environment.nls`, `model/src/robot.nls`, `model/src/battery.nls`.*

---

## Slide 3 — Đơn hàng và ba phương án điều phối

**Phụ trách:** TV3 · **Thời lượng:** 03:00–04:30.

### Vòng đời đơn hàng

**Chờ → Được phân công → Đã lấy hàng → Hoàn thành.**

Nếu robot gặp sự cố và nhả đơn, đơn có thể quay về hàng chờ.

- Đơn `high` có hạn **45 tick**.
- Đơn `normal` có hạn **90 tick**.
- Hàng đợi ưu tiên `high`, sau đó thời điểm tạo và mã `who`.

### Ba chiến lược

| Chiến lược | Cách chọn robot đủ điều kiện |
|---|---|
| **Nearest** | Khoảng cách đến điểm lấy hàng nhỏ nhất |
| **Least workload** | Số đơn đã hoàn thành ít nhất, sau đó xét khoảng cách |
| **Multi-criteria** | Chấm điểm khoảng cách, pin, tải công việc, độ gấp của đơn và tắc nghẽn |

**T09:** Chuyển dữ liệu xếp hạng thành hai lý do định lượng và cảnh báo đánh đổi.

*Nguồn: `model/src/orders.nls`, `model/src/basic-strategies.nls`, `model/src/decision-engine.nls`, `docs/T09_test_case.md`.*

---

## Slide 4 — KPI, trọng số và xếp hạng DSS

**Phụ trách:** TV5 · **Thời lượng:** 04:30–06:00.

| KPI | Ý nghĩa | Chiều tốt |
|---|---|---|
| **Speed** | Thời gian hoàn thành trung bình của các đơn đã hoàn thành | Thấp ↓ |
| **On-time** | Tỷ lệ hoàn thành đúng hạn trên tập đơn đã hoàn thành hoặc đã quá hạn | Cao ↑ |
| **Energy** | Năng lượng tiêu thụ trên mỗi đơn hoàn thành | Thấp ↓ |
| **Balance** | Mức cân bằng số đơn hoàn thành giữa các robot | Cao ↑ |
| **Resilience** | Tổng hợp tỷ lệ hoàn thành và mức duy trì hoạt động | Cao ↑ |

**Đo KPI → Chuẩn hóa Min-Max về [0,1] → Áp trọng số → Tính điểm → Xếp hạng.**

Người quản lý chọn `management-goal`, hoặc dùng `Custom` để điều chỉnh trọng số.

*Nguồn: `model/src/metrics.nls`, `model/src/decision-engine.nls`.*

---

## Slide 5 — Demo màn 1: Kho bình thường

**Phụ trách:** TV1, TV2, TV3 · **Thời lượng:** 06:00–08:00.

### Cấu hình

**Normal · Nearest · Balanced · seed 10 · 300 tick.**

**Thao tác:** Chọn tham số → **Setup → Go**.

### Quan sát

1. Robot nhận nhiệm vụ, đi lấy và giao hàng.
2. Nhãn pin thay đổi khi robot di chuyển.
3. Biểu đồ **Completed vs Pending Orders** cập nhật.

### Tham số Normal

| Số robot | Xác suất sinh đơn mỗi tick | Tỷ lệ đơn ưu tiên | Pin ban đầu | Mức tắc nghẽn | Xác suất sự cố |
|---:|---:|---:|---:|---:|---:|
| 8 | 0,20 | 0,15 | 100% | 0,1 | 0 |

*Nguồn cấu hình: `model/src/scenarios.nls`.*

**Màn này chuyển sang NetLogo để chạy trực tiếp.**

<!-- Bổ sung ảnh lượt Normal sau khi tập nếu cần. Chụp lúc thấy robot làm việc và biểu đồ có dữ liệu. Không dùng ảnh Incidents để minh họa kết quả Normal. -->

---

## Slide 6 — Demo màn 2: Sự cố trong kho

**Phụ trách:** TV4 · **Thời lượng:** 08:00–10:00.

### Cấu hình

**Incidents · Nearest · Balanced · seed 10.**

Pin ban đầu **60%**, xác suất sự cố **0,035**.

**Thao tác:** **Setup → Go**.

### Hiện tượng cần chỉ

- Lối đi bị chặn, robot kiểm tra các ô có thể đi tiếp.
- Hoặc robot hỏng khi giữ đơn, đơn được trả về hàng chờ để phân công lại.

![Giao diện kịch bản Incidents tại tick 300](evidence/T12/Retest/02-e2e-retest-interface-upper.png)

*Nguồn ảnh: Kiểm thử lại T12, file `docs/evidence/T12/Retest/02-e2e-retest-interface-upper.png`. Ảnh minh họa giao diện Incidents. Khi demo, chỉ sự cố cụ thể đang xuất hiện trong lượt chạy hoặc video.*

*Nguồn code: `model/src/incidents.nls`, `model/src/routing.nls`, `model/src/congestion.nls`.*

---

## Slide 7 — Demo màn 3: So sánh và giải thích khuyến nghị

**Phụ trách:** TV5 · **Thời lượng:** 10:00–12:30.

### Cấu hình

**Peak · Balanced · Nearest · seed 10.**

**Thao tác:** **Setup → Run Comparison**.

### Kết quả tham chiếu của một lượt T12

| Chiến lược | Điểm | Speed ↓ | On-time ↑ | Energy ↓ |
|---|---:|---:|---:|---:|
| **Multi-criteria** | **0,787** | **111,63** | 3,31% | **111,06** |
| **Nearest** | 0,742 | 116,00 | **3,91%** | 114,31 |
| **Least workload** | 0,021 | 115,53 | 1,59% | 122,20 |

*Speed tính bằng tick/đơn, Energy tính bằng đơn vị pin/đơn.*

- **Lý do 1:** Multi-criteria nhanh hơn Nearest khoảng **4,37 tick/đơn** theo phần giải thích được xuất.
- **Lý do 2:** Tiết kiệm **3,25 đơn vị pin/đơn**.
- **Đánh đổi:** Tỷ lệ đúng hạn thấp hơn khoảng **0,6 điểm phần trăm**.
- **Cảnh báo sát điểm:** Chênh lệch **0,045 < 0,05**.

![Xếp hạng các chiến lược ở Peak, Balanced, seed 10](evidence/T12/End-to-End/34-e2e-peak-balanced-ranking.png)

*Nguồn ảnh: `docs/evidence/T12/End-to-End/34-e2e-peak-balanced-ranking.png`. Cắt riêng vùng Strategy Ranking khi đưa vào slide.*

*Nguồn số liệu: `docs/evidence/T12/Retest/01-e2e-retest-results.txt`, đoạn `SCENARIO` là `Peak`, các dòng `RAW KPI`, `RANKING`, `REASON` và `TRADE-OFF`. Số liệu được làm tròn để trình bày.*

---

## Slide 8 — GitHub, Docker và thực nghiệm T11

**Phụ trách:** TV1 · **Thời lượng:** 12:30–13:30.

### Tái lập

- **GitHub:** Lưu phiên bản, kết quả và minh chứng kiểm thử.
- **Docker:** Chạy NetLogo headless.
- **GitHub Actions:** Chạy smoke test và bộ kiểm thử T09.

### Quy mô T11

- **120 lượt benchmark:** 4 kịch bản × 3 chiến lược × 10 seed.
- **240 lượt so sánh DSS:** 4 kịch bản × 6 mục tiêu × 10 seed.
- Dùng **trung bình ± độ lệch chuẩn** để đánh giá qua nhiều lượt.

### Peak qua 10 seed

| Chiến lược | Speed ↓ (tick/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) |
|---|---:|---:|---:|
| **Nearest** | **109,98 ± 3,54** | 4,13 ± 0,62 | **114,12 ± 3,86** |
| **Least workload** | 111,27 ± 4,56 | 3,55 ± 1,05 | 119,53 ± 5,93 |
| **Multi-criteria** | 112,32 ± 3,32 | **4,49 ± 0,99** | 114,56 ± 1,58 |

*Nguồn bảng: `docs/experiments.md`, mục 3.2 – Peak, và `experiments/results/t11-kpi-summary.csv`.*

*Các chiến lược dùng cùng cấu hình và tập seed. Do dùng chung PRNG trong mô phỏng, cùng seed có thể tạo ra số lượng đơn khác giữa chiến lược.*

<!-- Khi trình bày, mở sẵn trang GitHub Actions của bản chốt. Bảng đầy đủ của cả bốn kịch bản nằm trong docs/experiments.md để tra cứu khi hỏi đáp. -->

---

## Slide 9 — Khuyến nghị qua nhiều lượt và giới hạn

**Phụ trách:** TV4 · **Thời lượng:** 13:30–14:00.

### Phân bố đứng hạng 1 trong 240 lượt

- **Nearest:** 93/240 lượt — **38,8%**.
- **Multi-criteria:** 75/240 lượt — **31,3%**.
- **Least workload:** 72/240 lượt — **30,0%**.
- **19/240 lượt** có chênh lệch điểm dưới 0,05.

### Ví dụ theo kịch bản và mục tiêu

| Kịch bản / Mục tiêu | Chiến lược đứng đầu nhiều nhất | Số lượt trên 10 seed |
|---|---|---:|
| Normal / Balanced | Least workload | 6 |
| Peak / Balanced | Nearest | 6 |
| Peak / Save Energy | Nearest | 5 |
| Congestion / Balanced | Multi-criteria | 4 |
| Incidents / Minimize Late Orders | Least workload | 5 |

**Giới hạn:** Tìm đường cục bộ, lưới 33 × 33, chân trời 300 tick và dữ liệu phát sinh ngẫu nhiên.

*Nguồn: `experiments/results/t11-dss-matrix-summary.csv`, `docs/experiments.md`, `model/src/routing.nls`.*

<!-- Chỉ nói một nhận xét chính trong 30 giây. Giữ bảng để người xem tham khảo. Số lượt dẫn đầu trong bảng phản ánh phạm vi 10 seed đã thử. -->

---

## Slide 10 — Người quản lý quyết định và hỏi đáp

**Phụ trách:** Cả nhóm · **Thời lượng:** 14:00–15:00.

### Phân công trả lời

- **TV1:** Giao diện, cấu hình kho, core, GitHub và Docker.
- **TV2:** Robot, pin và kiểm thử tích hợp.
- **TV3:** Đơn hàng, hai chiến lược cơ sở và giải thích T09.
- **TV4:** Tìm đường, tắc nghẽn, sự cố và giới hạn.
- **TV5:** KPI, trọng số, xếp hạng và thực nghiệm T11.

### Quyết định minh họa

Ở lượt **Peak / Balanced / seed 10**, người quản lý ưu tiên đúng hạn có thể chọn **Nearest**, chấp nhận thời gian hoàn thành và năng lượng cao hơn.

> **DSS đưa ra khuyến nghị tham khảo. Người quản lý đưa ra quyết định cuối cùng.**

*Nguồn quyết định minh họa: `docs/evidence/T12/Retest/01-e2e-retest-results.txt`, kết quả Peak.*

---

# Phần 2. SCRIPT

## I. Bài toán và câu hỏi ra quyết định | 00:00–01:30 | TV1

**Màn hình:** Slide 1.

> “Trong một kho có nhiều robot, mỗi đơn hàng cần được giao cho robot phù hợp. Khi lượng đơn tăng hoặc kho gặp sự cố, người quản lý còn phải cân nhắc pin, tải công việc và khả năng duy trì vận hành.
>
> Câu hỏi của nhóm là: với điều kiện kho và mục tiêu hiện tại, nên dùng Nearest, Least workload hay Multi-criteria, và phải chấp nhận đánh đổi gì?
>
> Nhóm xây mô hình NetLogo để chạy thử các phương án, đo KPI và tạo khuyến nghị có giải thích. Trong code, `scenarios.nls` áp dụng tham số kịch bản, còn `core.nls` thiết lập và điều phối từng bước mô phỏng.”

**Chuyển lời:** “Mời TV2 giới thiệu môi trường kho, robot và cơ chế pin.”

---

## II. Tác tử, trạng thái và mô hình kho | 01:30–03:00 | TV2

**Màn hình:** Slide 2. Chỉ vào bản đồ, robot và trạm sạc.

> “Kho được mô hình hóa bằng lưới 33 × 33 ô, gồm lối đi, kệ, khu lấy hàng, khu giao hàng, trạm sạc và vùng chờ. Hai loại tác tử chính là robot và đơn hàng.
>
> `robot.nls` xử lý bảy trạng thái của robot, từ rảnh, nhận đơn, lấy hàng, giao hàng đến chờ, sạc hoặc hỏng. `battery.nls` quản lý mức pin.
>
> Mỗi bước di chuyển thành công tiêu hao một đơn vị pin. Robot rảnh có pin dưới 20% sẽ đi sạc. Ngay sau khi giao xong, code cũng đưa robot có pin từ 20% trở xuống đi sạc. Tại trạm, robot sạc theo `charge-rate` cho tới khi đạt ít nhất 95%.”

**Chuyển lời:** “Mời TV3 trình bày đơn hàng và cách chọn robot thực hiện.”

---

## III. Đơn hàng và ba phương án điều phối | 03:00–04:30 | TV3

**Màn hình:** Slide 3.

> “Trong `orders.nls`, đơn đi từ hàng chờ đến được phân công, đã lấy hàng và hoàn thành. Nếu robot gặp sự cố và nhả đơn, đơn quay về hàng chờ.
>
> Đơn ưu tiên có hạn 45 tick, đơn thường có hạn 90 tick kể từ lúc tạo. Hàng đợi xếp đơn ưu tiên trước, sau đó theo thời điểm tạo và mã `who`.
>
> Nearest chọn robot đủ điều kiện gần điểm lấy hàng nhất. Least workload ưu tiên robot đã hoàn thành ít đơn nhất, rồi xét khoảng cách. Multi-criteria xét thêm pin, tải, độ gấp của đơn và tắc nghẽn bên cạnh khoảng cách.
>
> Phần T09 của em đọc `decision-summary-data` để sinh lý do định lượng và cảnh báo đánh đổi từ kết quả xếp hạng.”

**Chuyển lời:** “Mời TV5 giải thích cách đo KPI và chấm điểm các phương án.”

---

## IV. KPI, trọng số và xếp hạng | 04:30–06:00 | TV5

**Màn hình:** Slide 4.

> “`metrics.nls` tính năm KPI gồm thời gian hoàn thành, tỷ lệ đúng hạn, năng lượng mỗi đơn, cân bằng tải và khả năng phục hồi.
>
> Tỷ lệ đúng hạn dùng tập đơn đã hoàn thành hoặc đã quá hạn làm mẫu số, để tính cả đơn đang tồn quá hạn. Thời gian và năng lượng càng thấp càng tốt, ba chỉ số còn lại càng cao càng tốt.
>
> `decision-engine.nls` chuẩn hóa KPI bằng Min-Max, áp trọng số theo mục tiêu quản lý rồi tính điểm xếp hạng. Vì vậy, thay đổi ưu tiên quản lý có thể làm kết quả đề xuất thay đổi.”

**Chuyển lời:** “Bây giờ nhóm chạy mô hình bình thường để quan sát dữ liệu được tạo trên giao diện.”

---

## V. Màn 1 – Kho bình thường | 06:00–08:00 | TV1, TV2, TV3

**Màn hình:** Slide 5 → NetLogo.

### 06:00–06:25 — TV1 thiết lập

**Thao tác:** Chọn `Normal`, `Balanced`, `Nearest`, `sim-seed = 10`. Bấm **Setup**.

> “Em chọn Normal, Balanced, Nearest và seed 10. Khi bấm Setup, mô hình khởi tạo bản đồ và tám robot tại tick 0.”

### 06:25–07:15 — TV1 bấm Go, TV2 chỉ robot

**Thao tác:** Bấm **Go**, theo dõi một robot đã chọn khi tập.

> “Robot này đang thực hiện nhiệm vụ. Sau khi nhận đơn, robot đi đến khu lấy hàng rồi mang hàng đến khu giao. `robot.nls` xử lý chuyển trạng thái. Nhãn phần trăm cho thấy mức pin thay đổi trong quá trình di chuyển.”

### 07:15–08:00 — TV3 chỉ biểu đồ

**Thao tác:** Chỉ **Completed vs Pending Orders**. Nếu Go vẫn chạy, dừng trước khi đổi kịch bản.

> “Nearest chọn robot đủ điều kiện gần điểm lấy hàng nhất. Khi robot giao xong, số đơn hoàn thành tăng trên biểu đồ. Dữ liệu này tiếp tục được dùng để tính KPI. Mời TV4 chuyển sang tình huống có sự cố.”

---

## VI. Màn 2 – Sự cố trong kho | 08:00–10:00 | TV4

**Màn hình:** Slide 6 → NetLogo.

### 08:00–08:30 — Đổi kịch bản

**Thao tác:** Chọn `Incidents`, giữ `Nearest`, `Balanced`, seed 10. Bấm **Setup → Go**.

> “Em chuyển sang Incidents với pin ban đầu 60% và xác suất sự cố 0,035. Em giữ nguyên Nearest để quan sát tác động của điều kiện bất lợi.”

### 08:30–09:25 — Giải thích hiện tượng thực tế

**Chọn một lời thoại theo hiện tượng đang thấy.**

- **Lối đi bị chặn:** “Ô này đang bị khóa. `routing.nls` chọn bước tiếp theo từ các ô lân cận hợp lệ, có xét khoảng cách, tắc nghẽn và mật độ robot. Robot có thể đổi hướng nếu còn ô phù hợp. Khi không có ô đi tiếp, nó phải chờ.”
- **Robot hỏng khi giữ đơn:** “Robot màu đỏ đang ở trạng thái `broken`. Khi robot nhả đơn qua `release-order`, đơn trở về hàng chờ để robot khác đủ điều kiện nhận lại.”

**Dự phòng:** Nếu đến 09:00 chưa thấy hiện tượng đã tập, mở đoạn Incidents trong video và tiếp tục giải thích.

### 09:25–10:00 — Nối sang phần so sánh

**Thao tác:** Dừng Go nếu còn chạy.

> “`incidents.nls` tạo sự cố, `congestion.nls` đo mức tắc nghẽn và `routing.nls` chọn bước đi. Để đánh giá các chiến lược bằng KPI, màn tiếp theo chuyển sang cấu hình Peak và chạy cả ba phương án.”

---

## VII. Màn 3 – So sánh và giải thích khuyến nghị | 10:00–12:30 | TV5

**Màn hình:** Slide 7 → NetLogo.

### 10:00–10:35 — Thiết lập và chạy

**Thao tác:** Chọn `Peak`, `Balanced`, `Nearest`, seed 10. Bấm **Setup → Run Comparison**.

> “Em chọn Peak, Balanced và seed 10. Run Comparison chạy ba chiến lược theo cùng cấu hình và seed, thu KPI rồi chuẩn hóa, tính điểm và xếp hạng.”

### 10:35–11:10 — Đọc thứ hạng

**Thao tác:** Khi hiện Done, chỉ **Strategy Ranking** và **Recommended Strategy**.

> “Multi-criteria đứng đầu với 0,787 điểm, Nearest đạt 0,742 và Least workload đạt 0,021. `active-strategy` là Nearest, tương ứng với lượt mô phỏng đang giữ trên bản đồ. Recommended Strategy là Multi-criteria, kết quả xếp hạng theo Balanced.”

**Dự phòng:** Nếu đến 10:55 chưa hiện kết quả, mở đoạn Peak trong video tại khung đã hiện Done.

### 11:10–12:05 — Hai lý do và đánh đổi

**Thao tác:** Chỉ Recommendation và Trade-off Warning.

> “Multi-criteria hoàn thành trung bình khoảng 111,63 tick mỗi đơn, nhanh hơn mức 116 tick của Nearest khoảng 4,37 tick theo phần giải thích được xuất. Năng lượng mỗi đơn là 111,06, tiết kiệm khoảng 3,25 đơn vị pin so với Nearest.
>
> Đánh đổi là tỷ lệ đúng hạn khoảng 3,31%, thấp hơn 3,91% của Nearest khoảng 0,6 điểm phần trăm. Chênh lệch điểm chỉ 0,045, dưới ngưỡng 0,05, nên hệ thống cảnh báo sát điểm.”

### 12:05–12:30 — Chuyển sang T11

> “Trong lượt này, Multi-criteria có điểm cao nhất theo Balanced. Người quản lý ưu tiên đúng hạn có thể cân nhắc Nearest. Tiếp theo, TV1 trình bày cách tái lập và kết quả qua nhiều lượt thử.”

---

## VIII. GitHub, Docker và thực nghiệm T11 | 12:30–13:30 | TV1

**Màn hình:** Slide 8, mở sẵn GitHub Actions khi cần chỉ minh chứng.

> “GitHub lưu phiên bản và minh chứng. Docker chạy NetLogo headless, còn GitHub Actions chạy smoke test và bộ kiểm thử T09.
>
> T11 gồm 120 lượt benchmark qua bốn kịch bản, ba chiến lược và mười seed. Nhóm còn chạy 240 lượt so sánh DSS theo sáu mục tiêu quản lý. Bảng trên dùng trung bình và độ lệch chuẩn để đánh giá qua nhiều lượt.
>
> Các chiến lược dùng cùng cấu hình và tập seed. Tuy nhiên, chuỗi ngẫu nhiên có thể khác theo diễn biến mô phỏng, nên cùng seed có thể sinh số đơn khác nhau.”

**Chuyển lời:** “Mời TV4 nêu một nhận xét chính và giới hạn.”

---

## IX. Kết luận, giới hạn và hỏi đáp | 13:30–15:00 | Cả nhóm

### 13:30–14:00 — TV4 nhận xét

**Màn hình:** Slide 9.

> “Ở Peak qua mười seed, Nearest có thời gian hoàn thành trung bình thấp nhất, còn Multi-criteria có tỷ lệ đúng hạn cao nhất. Lựa chọn phụ thuộc vào mục tiêu. Kết quả hiện áp dụng cho mô hình tìm đường cục bộ, lưới 33 × 33 và thời lượng 300 tick.”

### 14:00–14:30 — Hỏi đáp

**Màn hình:** Slide 10.

- TV1 trả lời về core, giao diện, cấu hình và Docker.
- TV2 trả lời về robot, pin và kiểm thử.
- TV3 trả lời về đơn hàng, chiến lược cơ sở và T09.
- TV4 trả lời về routing, tắc nghẽn và sự cố.
- TV5 trả lời về KPI, xếp hạng và T11.

### 14:30–15:00 — TV3 quyết định và đọc câu kết

> “Ở lượt demo vừa rồi, nếu ca này ưu tiên đúng hạn, tôi có thể chọn Nearest và chấp nhận tốn thêm thời gian, năng lượng.
>
> Với điều kiện và mục tiêu hiện tại, hệ thống đưa ra khuyến nghị tham khảo là Multi-criteria vì đạt kết quả tốt ở thời gian hoàn thành và năng lượng trên mỗi đơn. Đánh đổi chính là tỷ lệ đúng hạn thấp hơn Nearest. Người quản lý sẽ cân nhắc các thông tin này để đưa ra quyết định cuối cùng.”

---

## X. Video dự phòng và kiểm tra trước buổi demo

### 1. Nội dung video

Quay đủ ba màn trên bản nhóm chốt:

- **Normal:** Thiết lập, robot xử lý đơn, biểu đồ cập nhật.
- **Incidents:** Một sự cố cụ thể và diễn biến xử lý.
- **Peak:** Run Comparison, Done, bảng xếp hạng, Recommendation và Trade-off Warning.

### 2. Mốc phát

- Màn Normal: `[mm:ss]`.
- Màn Incidents: `[mm:ss]`.
- Màn Peak bắt đầu so sánh: `[mm:ss]`.
- Màn Peak đã hiện Done: `[mm:ss]`.
- File hoặc link video: `[điền sau khi quay]`.

### 3. Chạy thử

- Tập trọn một lượt có bấm giờ, tổng thời gian tối đa 15 phút.
- Chốt robot sẽ chỉ ở màn 1 và hiện tượng sự cố ở màn 2.
- Đối chiếu số của lượt Peak trên bản chốt với Slide 7.
- Mỗi người giải thích được file mình phụ trách, đầu vào và kết quả tạo ra.
- Thử phát video trên máy trình chiếu.
- Dành mốc 14:30 cho quyết định của người quản lý và câu kết.

### 4. Tài liệu bàn giao

- `docs/demo-script.md`.
- Video MP4 đủ ba màn.
- Mã commit dùng để demo.
- Link hoặc vị trí video cùng các mốc phát.

### 5. Nguồn số liệu và minh chứng

- `docs/experiments.md`.
- `experiments/results/t11-kpi-summary.csv`.
- `experiments/results/t11-dss-matrix-summary.csv`.
- `docs/evidence/T12/Retest/01-e2e-retest-results.txt`.
- `docs/T12_test_report.md`.
- Ảnh trong `docs/evidence/T12/`.

Các bảng T11 phản ánh phạm vi thực nghiệm đã ghi nhận. Slide 7 phản ánh một lượt Peak / Balanced / seed 10. Trước khi trình bày, nhóm đối chiếu lại bản chốt và điền thông tin video.