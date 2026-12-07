# Báo cáo Đồ án: Hệ thống Hỗ trợ Ra quyết định Điều phối Robot Kho hàng (Warehouse Robot DSS)

**Môn học:** Hệ thống hỗ trợ ra quyết định (Decision Support Systems)  
**Công cụ mô phỏng:** NetLogo 7.0.4 (Agent-based Modeling & BehaviorSpace)  
**Kho lưu trữ:** `https://github.com/lunatran141/warehouse-robot-dss`  
**Thời gian thực hiện:** 20/11/2026 – 10/12/2026  

---

## 1. Tóm tắt đề tài

Trong vận hành kho hàng thông minh, người quản lý phải lựa chọn chiến lược phân công robot nhận và giao đơn hàng sao cho phù hợp với bối cảnh vận hành thực tế (lưu lượng đơn, mức độ tắc nghẽn, tình trạng pin và sự cố) cũng như mục tiêu ưu tiên tại từng thời điểm (tốc độ giao hàng, tỷ lệ đúng hạn, tiết kiệm năng lượng, cân bằng tải hay khả năng phục hồi). Vì việc thử nghiệm trực tiếp nhiều chính sách trên kho thật tốn kém và tiềm ẩn rủi ro gián đoạn, đồ án xây dựng **Warehouse Robot DSS** — một hệ thống hỗ trợ ra quyết định hướng mô hình (*Model-driven DSS*) kết hợp mô phỏng đa tác tử trên **NetLogo 7.0.4**.

Hệ thống triển khai ba phương án điều phối trên cùng điều kiện đầu vào và hạt giống ngẫu nhiên (`sim-seed`): **Nearest** (robot gần nhất), **Least workload** (robot ít tải nhất) và **Multi-criteria** (chấm điểm đa tiêu chí theo 5 yếu tố: khoảng cách, pin, tải công việc, độ ưu tiên đơn và tắc nghẽn tuyến đường). Sau mô phỏng, mô-đun đo lường thu thập **5 KPI cốt lõi** (`Speed`, `On-time`, `Energy`, `Balance`, `Resilience`), chuẩn hóa theo phương pháp Min-Max về thang `[0, 1]`, nhân trọng số theo mục tiêu quản lý để xếp hạng và sinh **khuyến nghị tham khảo** kèm **lý do định lượng** và **cảnh báo đánh đổi**.

Kết quả thực nghiệm trên **120 lượt chạy benchmark** (4 kịch bản × 3 chiến lược × 10 seed) và **240 lượt so sánh mục tiêu** cho thấy không có chiến lược nào thống trị tuyệt đối: `Nearest` dẫn đầu ở `38.8%` lượt (nổi bật tại kịch bản `Peak`), `Multi-criteria` ở `31.3%` lượt (nổi bật khi cần cân bằng nhiều tiêu chí xung đột hoặc giữ ổn định tải `Balance = 1.000` ở `Normal`/`Peak`) và `Least workload` ở `30.0%` lượt (mạnh ở `Normal` và `Congestion` về sản lượng và tiết kiệm pin). Hệ thống nhấn mạnh vai trò **hỗ trợ tham khảo**, cung cấp đủ dữ liệu để **người quản lý là người đưa ra quyết định cuối cùng**.

---

## 2. Giới thiệu và câu hỏi quyết định

### 2.1. Bối cảnh và vấn đề quản lý

Hoạt động phân phối hàng hóa nội bộ bằng đội robot tự chủ trong kho hàng đối mặt với nhiều xung đột mục tiêu:
- Chiến lược ưu tiên rút ngắn quãng đường di chuyển rỗng (như `Nearest`) có thể nhanh trong điều kiện thông thoáng, nhưng dễ dồn nhiều robot vào cùng khu vực lấy hàng gây tắc nghẽn và lệch tải giữa các robot.
- Chiến lược ưu tiên chia đều việc (như `Least workload`) giúp cân bằng hao mòn đội xe, nhưng có thể điều robot ở xa đi nhận đơn khiến thời gian di chuyển và tiêu thụ pin tăng lên khi kho quá tải.
- Khi có đơn hàng khẩn (`high priority`), pin yếu hoặc sự cố khóa lối đi/hỏng robot, việc chỉ dựa vào một tiêu chí đơn lẻ không phản ánh được toàn bộ đánh đổi vận hành.

### 2.2. Câu hỏi quyết định trung tâm

> *“Với bối cảnh vận hành kho hiện tại (`num-robots`, `order-spawn-rate`, `priority-order-ratio`, `initial-battery`, `congestion-level`, `incident-prob`) và mục tiêu ưu tiên của người quản lý, điều kiện nào nên sử dụng chiến lược điều phối nào — **Nearest**, **Least workload** hay **Multi-criteria** — và người quản lý cần chấp nhận đánh đổi gì?”*

### 2.3. Đối tượng sử dụng, phạm vi và liên hệ lý thuyết DSS

- **Đối tượng sử dụng:** Quản lý vận hành kho hàng (cấp trung/điều phối ca làm việc).
- **Tính chất bài toán theo lý thuyết quyết định:** Đây là bài toán **bán cấu trúc (Semi-structured)** theo phân loại của Herbert A. Simon (1960). Các chỉ số vận hành có thể định lượng bằng mô hình toán và mô phỏng, nhưng việc chọn đánh đổi nào chấp nhận được (ví dụ: chấp nhận tốn thêm pin để kịp hạn giao hàng cao điểm) đòi hỏi phán đoán ngữ cảnh của con người.
- **Chu trình Simon 4 pha trong hệ thống:**
  1. **Intelligence:** Xác định bối cảnh kho (4 kịch bản) và mục tiêu ưu tiên (6 mục tiêu / trọng số tùy chỉnh).
  2. **Design:** Mô hình hóa 3 phương án điều phối trên cùng cấu hình và giả lập diễn biến theo `ticks`.
  3. **Choice:** Chuẩn hóa KPI, tính `Strategy Score`, xếp hạng, phân tích độ nhạy (*What-if analysis* khi đổi mục tiêu/trọng số) và xuất `Trade-off Warning`.
  4. **Implementation:** Người quản lý xem xét bảng KPI, lý do và cảnh báo đánh đổi để ra quyết định cuối cùng.

```text
[Người quản lý: Thiết lập kịch bản & Mục tiêu/Trọng số]
                        ↓
[Tầng 1 - Mô phỏng ABM: Chạy 3 chiến lược trên cùng sim-seed]
                        ↓
[Tầng 2 - Đo lường: Thu thập 5 KPI cốt lõi + 8 chỉ số phụ]
                        ↓
[Tầng 3 - Decision Engine: Chuẩn hóa Min-Max → Tính điểm → Xếp hạng → Giải thích & Cảnh báo]
                        ↓
[Người quản lý xem xét ưu/nhược điểm & đánh đổi → Quyết định cuối cùng]
```

---

## 3. Cơ sở lý thuyết NetLogo

### 3.1. Mô hình hóa dựa trên tác tử (Agent-based Modeling — ABM)

Khác với mô hình toán học tĩnh hoặc hàng đợi thuần túy (thường giả định đồng nhất và bỏ qua tương tác không gian), **ABM** mô phỏng trực tiếp hành vi cục bộ của từng thực thể tự chủ (*agent*) trong môi trường không gian rời rạc. Từ các quy tắc tương tác đơn giản ở cấp vi mô (nhường đường, tránh kệ, đi sạc khi pin thấp, chuyển hướng khi gặp lối đi bị khóa), hệ thống tự bộc lộ các hiện tượng vĩ mô như tắc nghẽn hành lang hay suy giảm thông lượng. Đây là lý do ABM đặc biệt phù hợp để thử nghiệm chính sách điều phối trước khi triển khai thật.

### 3.2. Thành phần NetLogo 7.0.4 được sử dụng

- **Patches:** Biểu diễn lưới không gian kho `33 × 33` (`pxcor`, `pycor` từ `-16` đến `16`, tắt *wrapping*). Mỗi patch lưu trạng thái loại ô, tình trạng khóa sự cố và mức tắc nghẽn.
- **Turtles (`breeds`):** Gồm hai giống tác tử riêng biệt là `robots` (di chuyển, mang hàng, sạc pin, hỏng/phục hồi) và `orders` (đại diện cho nhu cầu vận chuyển có vị trí lấy/giao và thời hạn).
- **Observer:** Điều phối chu kỳ mô phỏng (`setup`, `go`), thực thi lần lượt 3 chiến lược trong `run-comparison` và tính toán tổng hợp trên toàn hệ thống.
- **Tick:** Đơn vị thời gian rời rạc; mỗi lượt chuẩn chạy `sim-max-ticks = 300` ticks.
- **BehaviorSpace:** Công cụ chạy thực nghiệm hàng loạt tự động theo cấu hình XML (`experiments/experiments.xml`), hỗ trợ lặp nhiều hạt giống ngẫu nhiên (`sim-seed = 1..10`) và xuất CSV để phân tích định lượng trong môi trường Docker headless.

---

## 4. Mô hình khái niệm

### 4.1. Môi trường kho (`patches-own`)

Bản đồ kho có kích thước `33 × 33` (`1.089` patches) được chia thành 6 loại khu vực:
- `"aisle"`: Lối đi chính để robot di chuyển.
- `"shelf"`: 6 dãy kệ dọc tại `pxcor ∈ {-10, -6, -2, 2, 6, 10}`, `|pycor| ≤ 10` (robot tuyệt đối không đi xuyên qua).
- `"pickup"`: Hàng lấy hàng phía trên (`pycor = 14`, `-12 ≤ pxcor ≤ 12`).
- `"packing"`: Hàng đóng gói/giao hàng phía dưới (`pycor = -14`, `-12 ≤ pxcor ≤ 12`).
- `"charger"`: 4 trạm sạc ở cạnh phải (`pxcor = 14`, `pycor ∈ {-9, -3, 3, 9}`).
- `"waiting-zone"`: 4 vị trí chờ ở cạnh trái (`pxcor = -14`, `pycor ∈ {-9, -3, 3, 9}`).

| Biến `patches-own` | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `patch-type` | String | Loại khu vực của ô (`"aisle"`, `"shelf"`, `"pickup"`, `"packing"`, `"charger"`, `"waiting-zone"`) |
| `is-blocked?` | Boolean | `true` nếu ô đang bị sự cố khóa tạm thời |
| `blocked-until` | Number (`>= 0`) | Tick mà ô bị khóa tự động mở lại (`0` nếu không khóa) |
| `congestion-score` | Number (`>= 0`) | Chỉ số mật độ/tắc nghẽn tức thời tại ô |

### 4.2. Tác tử Robot (`robots-own`) và Máy trạng thái 7 trạng thái

Mỗi robot tuân theo máy trạng thái hữu hạn gồm 7 trạng thái: `"idle"`, `"assigned"`, `"to-pickup"`, `"carrying"`, `"waiting"`, `"charging"`, `"broken"`.

```text
  [idle] ──(nhận đơn)──→ [assigned] ──→ [to-pickup] ──(tới pickup)──→ [carrying]
    ↑   ↖                                    │                             │
    │    └────────(giao xong & pin > 20%)────┴─────────────────────────────┘
    │                                        │ (kẹt / nhường đường)
    │                                        ↓
    │                                    [waiting] ──(hết kẹt)──→ quay lại tác vụ
    │
    ├──(pin <= 20% khi idle/xong đơn)──→ [charging] ──(pin >= 95%)──→ [idle]
    │
    └──(hết hạn broken-until)←────────── [broken] ←──(sự cố / pin <= 0)
```

| Biến `robots-own` | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `robot-state` | String | Trạng thái hiện tại (1 trong 7 trạng thái) |
| `battery` | Number (`0..100`) | Phần trăm pin hiện tại |
| `energy-used` | Number (`>= 0`) | Tổng năng lượng đã tiêu thụ |
| `current-order` | Agent / `nobody` | Đơn hàng đang phụ trách |
| `target-patch` | Patch / `nobody` | Ô đích đang hướng tới |
| `orders-done` | Number (`>= 0`) | Số đơn đã hoàn thành |
| `distance-traveled` | Number (`>= 0`) | Tổng số ô đã di chuyển |
| `wait-ticks` | Number (`>= 0`) | Tổng số tick phải đứng chờ |
| `active-ticks` | Number (`>= 0`) | Tổng số tick di chuyển/làm việc |
| `charge-count` | Number (`>= 0`) | Số lần vào trạm sạc |
| `broken-until` | Number (`>= 0`) | Tick phục hồi từ trạng thái `"broken"` |
| `wait-streak` | Number (`>= 0`) | Số tick kẹt liên tiếp (kích hoạt đổi tuyến ở `routing.nls`) |

### 4.3. Tác tử Đơn hàng (`orders-own`)

| Biến `orders-own` | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `order-status` | String | `"waiting"` → `"assigned"` → `"picked"` → `"completed"` |
| `priority` | String | `"normal"` (hạn `+90` ticks) hoặc `"high"` (hạn `+45` ticks) |
| `created-tick` | Number | Tick phát sinh đơn |
| `deadline-tick` | Number | Tick hạn giao đơn |
| `completed-tick` | Number | Tick hoàn thành (`-1` nếu chưa xong) |
| `pickup-patch` | Patch | Ô lấy hàng |
| `delivery-patch` | Patch | Ô đóng gói/giao hàng |
| `assigned-robot` | Agent / `nobody` | Robot được phân công |
| `was-reassigned?` | Boolean | `true` nếu đơn từng bị thu hồi khi robot hỏng để đo phục hồi |

### 4.4. Quy tắc vận hành và ánh xạ sang 5 KPI

- Mỗi bước di chuyển thành công tiêu hao `1` đơn vị pin (`consume-battery 1`), tăng `distance-traveled` và `total-energy-consumed`. Khi `battery <= 20`, robot ở trạng thái rảnh sẽ tới trạm sạc gần nhất (`charge-rate = 4.0` %/tick) tới khi `battery >= 95`.
- Nếu `battery <= 0` ngoài trạm sạc hoặc bị `incidents.nls` tác động, robot chuyển sang `"broken"`, giải phóng đơn đang giữ qua `release-order` (`was-reassigned? = true`, tăng `total-orders-reassigned`).
- Dữ liệu tích lũy toàn cục (`total-orders-created`, `total-orders-completed`, `total-orders-ontime`, `total-energy-consumed`, `total-wait-ticks`, `total-broken-ticks`, cùng `orders-done` của từng robot) được `metrics.nls` chuyển đổi trực tiếp thành 5 KPI cốt lõi.

---

## 5. Kiến trúc code

Mã nguồn được tổ chức theo kiến trúc phân tầng rõ ràng trong thư mục `model/src/` và file chính `model/WarehouseRobot.nlogox`, tuân thủ hợp đồng dữ liệu và chữ ký hàm tại `docs/dss-contract.md`:

```text
warehouse-robot-dss/
├── .github/workflows/ci.yml        # CI kiểm tra cấu trúc, Docker build, smoke-test & T09 assertions
├── docker/                         # Dockerfile (Java 17 + NetLogo 7.0.4)
├── docs/                           # Đặc tả hợp đồng, test case (T05–T12), tài liệu thực nghiệm & báo cáo
├── experiments/                    # experiments.xml, t12-regression.xml và thư mục results/*.csv
├── model/
│   ├── WarehouseRobot.nlogox       # Giao diện 2D/3D, plots, sliders, monitors và __includes 12 module
│   └── src/
│       ├── core.nls                # Vòng đời setup, go, setup-for-strategy, run-single-strategy-to-end
│       ├── environment.nls         # Dựng lưới kho 33x33, accessible-neighbors, trạm sạc, pickup/packing
│       ├── scenarios.nls           # 4 preset tham số (Normal, Peak, Congestion, Incidents)
│       ├── robot.nls               # Máy trạng thái 7 trạng thái, available-robots, assign-task, travel-one-step
│       ├── battery.nls             # consume-battery, is-low-battery?, send-to-charger, charge-battery
│       ├── orders.nls              # generate-orders, unassigned-orders, assign-unassigned-orders, release/complete
│       ├── basic-strategies.nls    # select-robot-nearest, select-robot-least-workload
│       ├── routing.nls             # next-step-toward, move-robot-step, estimated-trip-ticks
│       ├── congestion.nls          # update-congestion, path-congestion
│       ├── incidents.nls           # update-incidents, break-robot, block-aisle-segment, trigger-manual-incident
│       ├── metrics.nls             # 5 KPI reporters chính, 8 chỉ số phụ và collect-current-kpi-snapshot
│       └── decision-engine.nls     # select-robot-multi-criteria, run-comparison, chuẩn hóa, xếp hạng & giải thích
└── scripts/                        # run-experiments.sh, run-experiments.ps1, summarize-t11-results.py, run-t09-tests.py
```

**Luồng dữ liệu liên module trong mỗi lượt `go`:**
1. `core.nls` gọi theo đúng thứ tự: `generate-orders` → `assign-unassigned-orders` → `update-incidents` → `update-congestion` → `ask robots [ update-one-robot ]` → `tick` → `update-orders` → `update-metrics`. *(Thứ tự `update-orders` sau `tick` đã được sửa tại T12 để tránh lệch bộ đếm đơn trễ tại tick biên).*
2. Khi chạy `run-comparison`, `decision-engine.nls` lặp qua 3 chiến lược với cùng `sim-seed`, thu `collect-current-kpi-snapshot` từ `metrics.nls` vào `comparison-results`, chuẩn hóa sang `normalized-results`, tính điểm ra `strategy-ranking` và đóng gói `decision-summary-data` (9 phần tử) để `generate-recommendation` sinh lời giải thích.

---

## 6. Các phương án điều phối

Hệ thống chỉ xét tập ứng viên `available-robots` (đang `"idle"`, không hỏng, không sạc, pin trên ngưỡng an toàn). Khi hòa điểm, các chiến lược dùng tie-break xác định theo `who` nhỏ hơn để bảo đảm tái lập theo `sim-seed`.

### 6.1. Nearest (`basic-strategies.nls`)
- **Nguyên tắc:** Chọn robot $r \in \text{available-robots}$ có khoảng cách Euclid `distance [pickup-patch] of ord` nhỏ nhất.
- **Ưu điểm:** Giảm quãng đường di chuyển rỗng, phản ứng nhanh ở điều kiện tải cao.
- **Nhược điểm:** Không xét pin còn lại, tải đã làm hay tắc nghẽn phía trước; dễ dồn robot về một phía kho.

### 6.2. Least workload (`basic-strategies.nls`)
- **Nguyên tắc:** Chọn robot có `orders-done` nhỏ nhất; nếu bằng nhau mới xét khoảng cách đến `pickup-patch` nhỏ nhất, rồi `who` nhỏ nhất.
- **Ưu điểm:** Phân bổ công việc đồng đều, tránh một số robot bị khai thác quá mức.
- **Nhược điểm:** Có thể điều động robot ở rất xa điểm lấy hàng, làm tăng tiêu thụ năng lượng và thời gian tiếp cận khi đơn phát sinh dồn dập.

### 6.3. Multi-criteria (`decision-engine.nls`)
Chấm điểm mọi robot ứng viên theo 5 tiêu chí đã chuẩn hóa Min-Max trên tập ứng viên hiện tại:

$$\text{score}(r, o) = w_d \cdot d_{\text{score}} + w_b \cdot b_{\text{score}} + w_w \cdot w_{\text{score}} + w_p \cdot p_{\text{score}} + w_c \cdot c_{\text{score}}$$

Trong đó:
- `distance_score`: chuẩn hóa ngược khoảng cách tới `pickup-patch`.
- `battery_score`: chuẩn hóa thuận mức `battery` hiện tại.
- `workload_score`: chuẩn hóa ngược `orders-done`.
- `priority_score`: với đơn `"high"`, chuẩn hóa thuận độ dư hạn $\text{slack}(r,o) = (\text{deadline-tick} - \text{ticks}) - \text{estimated-trip-ticks}(r, o)$; với đơn `"normal"`, gán `0.5` trung tính.
- `congestion_score`: chuẩn hóa ngược `path-congestion` giữa vị trí robot và `pickup-patch`.

5 trọng số điều phối `mc-w-*` tự động ánh xạ theo `management-goal` (hoặc kẹp trong `[0.14, 0.44]` khi dùng chế độ `Custom`) để luôn giữ bản chất đa tiêu chí, không bị suy biến thành `Nearest` hay `Least workload`.

---

## 7. Mô hình ra quyết định

Mô hình ra quyết định thuộc nhóm **Model-Driven DSS** đa tiêu chí có trọng số (Weighted Sum Model sau chuẩn hóa Min-Max):

### 7.1. Năm KPI cốt lõi (`metrics.nls`)

| # | Trục mục tiêu | Reporter | Công thức | Đơn vị | Chiều tốt |
|---|---|---|---|---|---|
| 1 | **Speed** | `kpi-avg-completion-time` | Trung bình `(completed-tick - created-tick)` các đơn `"completed"` | `ticks/đơn` | Thấp hơn tốt (`min`) |
| 2 | **On-time** | `kpi-ontime-rate` | `(total-orders-ontime / count(completed hoặc quá hạn)) × 100` | `%` | Cao hơn tốt (`max`) |
| 3 | **Energy** | `kpi-energy-per-order` | `total-energy-consumed / total-orders-completed` | `pin/đơn` | Thấp hơn tốt (`min`) |
| 4 | **Balance** | `kpi-load-balance` | $\max(0, 1 - \sigma(\text{orders-done}) / \mu(\text{orders-done}))$ | `0..1` | Cao hơn tốt (`max`) |
| 5 | **Resilience** | `kpi-resilience` | $0.5 \cdot \frac{\text{completed}}{\max(1,\text{created})} + 0.5 \cdot \left(1 - \frac{\text{wait} + \text{broken}}{\max(1, N_{\text{robot}} \cdot \text{ticks})}\right)$ | `0..1` | Cao hơn tốt (`max`) |

### 7.2. Chuẩn hóa, Trọng số và Xếp hạng

1. **Chuẩn hóa Min-Max** trên 3 giá trị thô của 3 chiến lược trong cùng lượt `run-comparison`:
   - KPI càng cao càng tốt: $\text{norm}(x) = \frac{x - \min}{\max - \min}$ (nếu $\max = \min$ thì gán `1.0`).
   - KPI càng thấp càng tốt: $\text{norm}(x) = \frac{\max - x}{\max - \min}$ (nếu $\max = \min$ thì gán `1.0`).
2. **Trọng số theo 6 mục tiêu quản lý** (tổng luôn chuẩn hóa về `1.0`):

| `management-goal` | `w-speed` | `w-ontime` | `w-energy` | `w-balance` | `w-resilience` |
|---|---:|---:|---:|---:|---:|
| **Balanced** | 20 | 25 | 20 | 15 | 20 |
| **Fast Delivery** | 45 | 25 | 10 | 10 | 10 |
| **Minimize Late Orders** | 20 | 45 | 5 | 15 | 15 |
| **Save Energy** | 10 | 15 | 50 | 15 | 10 |
| **Load Balance** | 10 | 15 | 15 | 50 | 10 |
| **Incident Resilience** | 10 | 20 | 10 | 15 | 45 |

3. **Strategy Score & Ranking:** $\text{Score}(s) = \sum_{k=1}^{5} u_k \cdot \text{norm}_k(s)$. Chiến lược có điểm cao nhất được đề xuất làm `recommended-strategy` (tham khảo).
4. **Giải thích và Cảnh báo đánh đổi (`generate-recommendation`):** Đọc `decision-summary-data` để trình bày chiến lược hạng 1, điểm số, 2 KPI đóng góp lớn nhất, mức chênh thực tế so với hạng 2, cảnh báo **sát điểm** nếu `score-gap < 0.05`, và liệt kê các KPI mà chiến lược hạng 1 bị thua thiệt so với hạng 2 hoặc hạng 3.

---

## 8. Thiết kế giao diện

Giao diện NetLogo `model/WarehouseRobot.nlogox` được tổ chức thành hai phân khu chức năng rõ ràng nhằm phục vụ cả quan sát mô phỏng và hỗ trợ ra quyết định:
- **Khu vực điều khiển mô phỏng & bản đồ (2D/3D):** Cho phép chọn `scenario-preset`, cấu hình số robot, tốc độ sinh đơn, tỷ lệ đơn ưu tiên, pin ban đầu, mức tắc nghẽn, xác suất sự cố, `sim-seed`, chuyển đổi góc nhìn 2D và pseudo-3D (`view-mode`), cùng nút kích hoạt sự cố demo (`Trigger Manual Incident`).
- **Khu vực Decision Support:** Cho phép chọn `management-goal` (hoặc tùy chỉnh 5 slider `w-*`), bấm nút **`Run Comparison`** để chạy công bằng cả 3 chiến lược trên cùng `sim-seed`. Giao diện hiển thị bảng so sánh KPI, `Strategy Ranking`, `Suggested Strategy (Tham khảo)`, `Explanation` (lý do định lượng), `Trade-off Warning`, các biểu đồ theo dõi theo thời gian và ghi chú rõ **người quản lý là người đưa ra quyết định cuối cùng**.

---

## 9. Thiết kế thực nghiệm

Để bảo đảm kết luận không phụ thuộc vào một lần chạy ngẫu nhiên đơn lẻ, nhóm thiết kế thực nghiệm tự động qua **BehaviorSpace** (`experiments/experiments.xml`) và chạy tái lập bằng **Docker** (`NetLogo 7.0.4`, Java 17):

- **Bốn kịch bản chuẩn:**

| Kịch bản | `num-robots` | `order-spawn-rate` | `priority-order-ratio` | `initial-battery` | `congestion-level` | `incident-prob` | `sim-max-ticks` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Normal** | 8 | 0.20 | 0.15 | 100 | 0.1 | 0.000 | 300 |
| **Peak** | 8 | 0.55 | 0.35 | 100 | 0.3 | 0.005 | 300 |
| **Congestion** | 12 | 0.40 | 0.25 | 100 | 0.8 | 0.015 | 300 |
| **Incidents** | 8 | 0.35 | 0.30 | 60 | 0.4 | 0.035 | 300 |

- **Hai bộ thí nghiệm chính:**
  1. `t11-strategy-benchmark`: **120 lượt chạy** (4 kịch bản × 3 chiến lược × 10 seed `1..10`), xuất `t11-strategy-benchmark.csv` và tổng hợp thành `t11-kpi-summary.csv`.
  2. `t11-dss-goal-matrix`: **240 lượt `run-comparison`** (4 kịch bản × 6 mục tiêu quản lý × 10 seed `1..10`, tương đương 720 lượt mô phỏng con), xuất `t11-dss-goal-matrix.csv` và `t11-dss-matrix-summary.csv`.

---

## 10. Kết quả và phân tích

Toàn bộ nhận định dưới đây được đối chiếu trực tiếp từ `experiments/results/t11-kpi-summary.csv` và `experiments/results/t11-dss-matrix-summary.csv` (mỗi ô là `mean ± stdev` trên 10 seed `1..10`).

### 10.1. Kết quả KPI theo 4 kịch bản

#### Kịch bản `Normal` (tải nhẹ, không sự cố)

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) |
|---|---:|---:|---:|---:|---:|---:|
| Nearest | 99.15 ± 3.86 | 14.73 ± 3.45 | 110.29 ± 3.86 | 0.965 ± 0.075 | 0.620 ± 0.014 | 16.00 |
| Least workload | **93.72 ± 8.19** | 15.55 ± 2.60 | **105.92 ± 4.36** | 0.950 ± 0.080 | **0.623 ± 0.012** | **16.30** |
| Multi-criteria | 99.61 ± 8.20 | **16.91 ± 3.35** | 110.22 ± 3.17 | **1.000 ± 0.000** | 0.619 ± 0.020 | 16.00 |

- **Phân tích:** Khi kho thông thoáng, `Least workload` đạt `Speed` nhanh nhất (`93.72` ticks/đơn) và `Energy` thấp nhất (`105.92` pin/đơn), đồng thời hoàn thành nhỉnh hơn (`16.30` đơn). `Multi-criteria` nổi bật ở `On-time` cao nhất (`16.91%`, hơn `Nearest` `+2.18` điểm %) và giữ `Balance = 1.000` tuyệt đối trên cả 10 seed (đúng 2 đơn/robot). Tuy nhiên, `Least workload` có độ biến động tốc độ cao hơn `Nearest` (`±8.19` so với `±3.86`).

#### Kịch bản `Peak` (cao điểm đơn hàng `0.55`, ưu tiên `0.35`)

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Pending (tb) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nearest | **109.98 ± 3.54** | 4.13 ± 0.62 | **114.12 ± 3.86** | 0.965 ± 0.075 | **0.533 ± 0.005** | **16.00** | **144.60** |
| Least workload | 111.27 ± 4.56 | 3.55 ± 1.05 | 119.53 ± 5.93 | 0.863 ± 0.098 | 0.530 ± 0.006 | 15.40 | 153.00 |
| Multi-criteria | 112.32 ± 3.32 | **4.49 ± 0.99** | 114.56 ± 1.58 | **1.000 ± 0.000** | **0.533 ± 0.003** | **16.00** | 148.40 |

- **Phân tích:** Dưới áp lực tồn đọng lớn (`144.60–153.00` đơn tồn), `Least workload` suy giảm rõ trên mọi KPI (`Completed` giảm còn `15.40`, `Energy` tăng lên `119.53`, `Balance` hạ xuống `0.863`) vì điều robot ít tải đi xa làm tăng quãng đường rỗng. Cuộc cạnh tranh diễn ra giữa `Nearest` (nhanh nhất `109.98`, tiết kiệm pin nhất `114.12`) và `Multi-criteria` (`On-time` cao nhất `4.49%`, `Balance = 1.000` ổn định tuyệt đối, `Energy` ít dao động nhất với `stdev = 1.58`, và tỷ lệ phục hồi `Recovery = 50.58%`).

#### Kịch bản `Congestion` (12 robot, `congestion-level = 0.8`, sự cố `0.015`)

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) |
|---|---:|---:|---:|---:|---:|---:|
| Nearest | **91.16 ± 6.47** | 9.30 ± 1.87 | 116.83 ± 8.66 | 0.864 ± 0.139 | **0.578 ± 0.011** | 22.70 |
| Least workload | 94.00 ± 6.28 | **10.27 ± 0.96** | **112.10 ± 4.52** | **0.903 ± 0.111** | 0.577 ± 0.009 | **23.50** |
| Multi-criteria | 92.26 ± 8.59 | 10.00 ± 1.96 | 114.18 ± 5.88 | 0.883 ± 0.110 | 0.573 ± 0.007 | 23.10 |

- **Phân tích:** Khi tăng đội xe lên 12 robot, `Nearest` vẫn nhanh trung bình nhất (`91.16`) nhưng tốn năng lượng nhất (`116.83`, cực đại tới `135.79`) và dễ mất cân bằng (`Balance = 0.864`, cực tiểu `0.578`) do các robot gần cụm lấy hàng bị dồn cục. `Least workload` phân tán robot đều hơn nên đạt sản lượng cao nhất (`23.50` đơn), `On-time` cao nhất (`10.27%`), `Energy` thấp nhất (`112.10`), `Balance` cao nhất (`0.903`) và `Recovery` cao nhất (`33.44%`). `Multi-criteria` giữ vị trí cân bằng giữa hai thái cực.

#### Kịch bản `Incidents` (`initial-battery = 60%`, `incident-prob = 0.035`)

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Recovery ↑ (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nearest | 120.16 ± 23.01 | 3.48 ± 1.44 | **118.99 ± 14.83** | **0.546 ± 0.129** | **0.535 ± 0.023** | 14.60 | 36.39 |
| Least workload | **112.68 ± 11.51** | **4.51 ± 2.45** | 123.44 ± 32.42 | 0.542 ± 0.202 | 0.534 ± 0.035 | **14.70** | **43.26** |
| Multi-criteria | 119.09 ± 15.41 | 2.68 ± 1.40 | 122.76 ± 16.82 | **0.546 ± 0.131** | 0.531 ± 0.013 | 13.90 | 36.85 |

- **Phân tích:** Khi pin thấp và sự cố xảy ra liên tục, độ lệch chuẩn của cả 3 chiến lược tăng mạnh (ví dụ `Energy` của `Least workload` dao động `87.57–191.50` pin/đơn, `Speed` của `Nearest` dao động `86.24–168.93` ticks/đơn). `Least workload` đạt trung bình `Speed` tốt nhất (`112.68`), `On-time` cao nhất (`4.51%`) và phục hồi đơn tốt nhất (`43.26%`), nhưng `Nearest` tiết kiệm năng lượng trung bình hơn (`118.99`) và thắng nhiều lượt ở các mục tiêu đơn lẻ trong ma trận DSS.

### 10.2. Tổng hợp phân bố khuyến nghị từ 240 lượt ma trận DSS

Trên `240` lượt chạy `run-comparison` (4 kịch bản × 6 mục tiêu × 10 seed):
- **Tỷ lệ đứng hạng 1:** `Nearest` đạt `93/240` lượt (`38.8%`), `Multi-criteria` đạt `75/240` (`31.3%`), `Least workload` đạt `72/240` (`30.0%`).
- **Không có chiến lược thắng tuyệt đối:** Không có bất kỳ ô `(kịch bản, mục tiêu)` nào đạt tỷ lệ thắng `10/10` seed (tối đa là `8/10` ở `Peak / Incident Resilience` cho `Nearest`).
- **Tỷ lệ sát điểm (`score-gap < 0.05`):** Xuất hiện ở `19/240` lượt (`7.9%`), nhiều nhất tại `Normal / Fast Delivery` (`3/10` lượt) và `Peak / Balanced` (`2/10` lượt). Điều này chứng minh việc hiển thị `Trade-off Warning` là cần thiết thay vì chỉ chọn mù quáng hạng 1.

### 10.3. Kết quả kiểm thử tích hợp và hồi quy (T12)

Kiểm thử tích hợp (`docs/T12_test_report.md`) trên 4 kịch bản (`Balanced`, `seed = 10`, `300` ticks) phát hiện 2 lỗi tích hợp (`#19` sai lệch bộ đếm `total-orders-late` ở `core.nls`, `#20` lệch chiến lược hiển thị KPI sau `run-comparison` ở `decision-engine.nls`). Sau khi sửa và retest tại commit `e1e3f25` (PR `#21` đã merge):
- Batch E2E đạt **56/56 điều kiện PASS (100%)** trên cả 4 kịch bản.
- Regression bổ sung đạt **7/7 test PASS**, **1.200/1.200** lần kiểm tra bộ đếm theo tick không sai lệch (`TOTAL-FAILURES = 0`).

---

## 11. Khuyến nghị tham khảo cho quản lý

Dựa trên số liệu thực nghiệm 240 lượt trong `t11-dss-matrix-summary.csv`, bảng dưới đây tổng hợp **ma trận khuyến nghị tham khảo** theo từng bối cảnh và mục tiêu. Mọi đề xuất chỉ là cơ sở hỗ trợ; **người quản lý ra quyết định cuối cùng** dựa trên mức độ chấp nhận đánh đổi của kho.

| Điều kiện kho | Mục tiêu quản lý | Khuyến nghị tham khảo (Tỷ lệ thắng / 10 seed) | Ưu điểm định lượng chính | Đánh đổi cần chấp nhận |
|---|---|---|---|---|
| **Normal** | Balanced / Save Energy / Incident Resilience / Fast Delivery | **Least workload** (6/10, 6/10, 5/10, 4/10) | `Speed` nhanh (`93.72`), `Energy` thấp (`105.92`), `Completed` cao (`16.30`) | `Speed` dao động lớn (`±8.19`); khi ưu tiên `Fast Delivery` có `3/10` lượt sát điểm |
| **Normal** | Minimize Late Orders | **Multi-criteria** (4/10) | `On-time` cao nhất (`16.91%`), `Balance = 1.000` | Đánh đổi `Energy` (`7/10` lượt) và `Speed` (`4/10` lượt) |
| **Peak** | Balanced / Fast Delivery / Save Energy / Load Balance / Incident Resilience | **Nearest** (5/10 đến 8/10; tổng 36/60 lượt ở Peak) | `Speed` nhanh nhất (`109.98`), `Energy` thấp nhất (`114.12`), `Pending` ít nhất (`144.60`) | Giảm `On-time` (`4.13%` vs `4.49%`) và kém ổn định tải hơn `Multi-criteria` |
| **Peak** | Minimize Late Orders | **Nearest / Multi-criteria** (hòa 5/10 – 5/10) | `Multi-criteria` giữ `On-time` cao nhất (`4.49%`) và `Balance = 1.000`; `Nearest` nhanh hơn (`109.98`) | `Multi-criteria` chậm hơn nhẹ (`112.32`); `Nearest` có `score-gap` sát (`0.045` tại seed 10) |
| **Congestion** | Balanced / Load Balance | **Multi-criteria** (4/10, 4/10) | Dung hòa tốt tốc độ (`92.26`), `On-time` (`10.00%`) và cân bằng tải (`0.883`) | Đánh đổi `Energy` (`6–7/10` lượt) và `Speed` (`4–5/10` lượt) |
| **Congestion** | Fast Delivery / Save Energy | **Nearest / Least workload** (hòa 4/10 – 4/10) | `Nearest` lợi thế `Speed` (`91.16`); `Least workload` lợi thế `Energy` (`112.10`) và sản lượng (`23.50`) | `Nearest` hao pin (`116.83`); `Least workload` chậm hơn (`94.00`) |
| **Incidents** | Minimize Late Orders | **Least workload** (5/10) | `On-time` cao nhất (`4.51%`), `Speed` TB nhanh (`112.68`), `Recovery` cao (`43.26%`) | Dao động `Energy` cực lớn (`87.57–191.50` pin/đơn) |
| **Incidents** | Save Energy | **Multi-criteria** (5/10) | Tổng năng lượng tiêu thụ thấp nhất (`1677.2` đv pin), ít biến động hơn `Least workload` | Đánh đổi `Speed` (`7/10` lượt) và `On-time` thấp nhất (`2.68%`) |
| **Incidents** | Balanced / Load Balance / Incident Resilience | **Nearest** (5/10, 5/10, 5/10) | Tiết kiệm pin/đơn (`118.99`), giữ `Resilience` (`0.535`) ổn định hơn ở các seed nhiều sự cố | Độ lệch chuẩn `Speed` rất cao (`±23.01`), cần theo dõi biến động thực tế |

---

## 12. GitHub và Docker

Quy trình cộng tác và tái lập thực nghiệm được chuẩn hóa hoàn toàn:
- **Quản lý mã nguồn (GitHub):** Bảo vệ nhánh `main`, mọi module phát triển trên nhánh riêng theo mã task (`feature/T03-*` đến `docs/T13-*`), kiểm tra chéo qua Pull Request và gộp bằng *squash merge*.
- **Tích hợp liên tục (GitHub Actions — `.github/workflows/ci.yml`):** Tự động kiểm tra cấu trúc dự án, validate `docker-compose.yml`, build image Docker (`eclipse-temurin:17-jre-jammy` + `NetLogo 7.0.4` kiểm tra SHA-256), chạy `smoke-test` và `run-t09-tests.py`.
- **Lệnh chạy tái lập kết quả thực nghiệm (Docker headless):**
  ```powershell
  # Build image và chạy smoke test
  docker compose build
  .\scripts\run-experiments.ps1 -Experiment smoke-test

  # Tái lập toàn bộ 120 lượt benchmark và 240 lượt ma trận DSS của T11
  .\scripts\run-experiments.ps1 -Experiment all-t11 -Threads 4

  # Tổng hợp CSV ra bảng Markdown
  python scripts/summarize-t11-results.py --print-markdown
  ```

---

## 13. Đánh giá, giới hạn và hướng phát triển

Phần này đánh giá trung thực các giả định đơn giản hóa và giới hạn kỹ thuật của mô hình hiện tại, giúp người quản lý hiểu rõ phạm vi áp dụng hợp lệ của các khuyến nghị DSS.

### 13.1. Danh sách các giới hạn có ảnh hưởng đến kết quả

1. **Độ phức tạp và tính cục bộ của thuật toán tìm đường (`routing.nls`):**
   - Hàm `next-step-toward` sử dụng thuật toán **tham lam cục bộ (local greedy)** đánh giá 4 ô lân cận (`accessible-neighbors`) theo tổng trọng số `distance + 0.35 * congestion-score + 3.0 * other-robots + detour-factor`, kết hợp nhường đường ngẫu nhiên và đổi hướng khi `wait-streak >= 2`.
   - **Ảnh hưởng:** Dù nhẹ về tính toán (độ phức tạp $O(1)$ mỗi bước cho mỗi robot) và đủ để tránh kệ hàng, né ô khóa đơn giản, thuật toán **không phải là tìm đường toàn cục tối ưu (như A\* hay D\* Lite)**. Trong trường hợp một cụm lối đi bị khóa tạo thành ngõ cụt sâu hình chữ U, robot có thể phải thử đi vòng nhiều bước hoặc rơi vào `"waiting"` lâu hơn so với đường đi ngắn nhất thực sự.
2. **Giả định vật lý và tương tác không gian đơn giản hóa:**
   - Kho được mô hình hóa trên lưới rời rạc `33 × 33` không có gia tốc, bán kính quay đầu hay tải trọng hàng hóa khác nhau theo từng đơn (`1` bước = `1` đơn vị pin cố định).
   - Nhiều robot vẫn có thể đứng trùng một patch nếu không kích hoạt nhường đường (tắc nghẽn được phản ánh qua `congestion-score` và xác suất nhường đường `0.6`, không mô phỏng va chạm vật lý cứng).
3. **Chỉ số chờ tắc nghẽn (`avg-wait-time`, `congestion-events`) rất thấp:**
   - Số liệu T11 ghi nhận `avg_wait_mean` chỉ đạt `0.00–0.02` ticks/robot ngay cả ở kịch bản `Congestion`. Nguyên nhân là `routing.nls` chủ động rẽ nhánh né patch đông thay vì đứng yên tại chỗ. Do đó, chi phí tắc nghẽn thực tế nằm ở **độ dài đường đi vòng** (làm tăng `Energy/đơn` và phân tán `Speed`), không thể chỉ nhìn vào `avg-wait-time` để kết luận kho không bị tắc nghẽn.
4. **Hiệu ứng nhịp chu kỳ pin tại giới hạn `sim-max-ticks = 300`:**
   - Với lưới `33 × 33`, `8` robot pin `100%` ở kịch bản `Normal` và `Peak`, mỗi robot hoàn thành đều đặn ~`2` đơn kèm `2` lần sạc trong `300` ticks (`Completed ≈ 16`, `Charges = 16.00`, `Multi-criteria` đạt `Balance = 1.000` trên cả 10 seed). Chân trời `300` ticks chưa đủ dài để bộc lộ sự phân rã đồng pha khi vận hành nhiều ca liên tiếp.
5. **Bản chất tương đối của chuẩn hóa Min-Max trên 3 chiến lược:**
   - Trong `run-comparison`, chuẩn hóa Min-Max ép giá trị tốt nhất thành `1.0` và kém nhất thành `0.0` trên đúng 3 phương án tại seed đang xét. Khi cả 3 chiến lược có kết quả gần như bằng nhau (ví dụ `Resilience` ở `Peak` chỉ chênh `0.530` và `0.533`), sự khác biệt nhỏ vẫn bị khuếch đại thành khoảng cách `0.0` và `1.0` trong điểm chuẩn hóa, dễ gây cảm giác chênh lệch lớn nếu người quản lý không đọc bảng KPI thô.
6. **Giới hạn dữ liệu giả lập và độ nhạy theo seed ở kịch bản `Incidents`:**
   - Dữ liệu đơn hàng, vị trí sự cố và xác suất hỏng hóc hoàn toàn được sinh ngẫu nhiên (không lấy từ log kho thực tế). Ở kịch bản `Incidents`, độ lệch chuẩn rất lớn (`Completed` từ `8` đến `21` đơn), nên kết luận từ 1 lần chạy đơn lẻ trên UI dễ bị nhiễu nếu không đối chiếu với kết quả đa seed BehaviorSpace.

### 13.2. Khi nào người quản lý BẮT BUỘC tự quyết định cuối

Hệ thống chỉ hỗ trợ tham khảo; người quản lý cần tự quyết định cuối cùng và không nên làm theo máy móc `Suggested Strategy` trong các trường hợp sau:
1. **Khi xuất hiện cảnh báo sát điểm (`score-gap < 0.05`):** Ví dụ tại `Peak / Balanced` (seed 10 có `score-gap = 0.045`), điểm tổng hợp giữa `Multi-criteria` và `Nearest` gần như tương đương — người quản lý cần nhìn trực tiếp vào ưu tiên nghiệp vụ thực tế (chọn `Nearest` để giảm tồn đọng hoặc `Multi-criteria` để giữ cân bằng đội xe).
2. **Khi cảnh báo đánh đổi chạm ngưỡng giới hạn thực tế của kho:** Nếu kho đang có chi phí điện cao hoặc trạm sạc quá tải, việc chọn chiến lược hạng 1 nhưng bị cảnh báo thua thiệt mạnh về `Energy` là không khả thi dù điểm tổng hợp cao nhất.
3. **Khi bối cảnh thực tế vượt ngoài giả định mô hình:** Ví dụ phát sinh đơn hàng có khối lượng/kích thước khác nhau, khu vực bảo trì kéo dài nhiều giờ, hoặc chính sách ưu tiên SLA phạt nặng đơn trễ theo hợp đồng cụ thể.

### 13.3. Hướng phát triển

1. **Nâng cấp thuật toán tìm đường:** Thay thế heuristic cục bộ trong `routing.nls` bằng thuật toán **A\*** hoặc **Cooperative A\* (CA\*)** có trọng số tắc nghẽn động và đặt chỗ ô theo thời gian (*space-time reservation*) để tránh ngõ cụt và kẹt đối đầu hoàn toàn.
2. **Mở rộng chân trời mô phỏng & dữ liệu thật:** Chạy thực nghiệm dài hạn (`1.000–3.000` ticks) để loại bỏ hiệu ứng đồng pha chu kỳ pin ở `300` ticks, và hỗ trợ nhập file lịch sử đơn hàng thực tế (`CSV`) vào `orders.nls`.
3. **Cải tiến mô hình chấm điểm DSS:** Bổ sung chuẩn hóa theo ngưỡng tham chiếu cố định (*reference-point / TOPSIS*) bên cạnh Min-Max nội bộ để khắc phục hiện tượng khuếch đại sai số nhỏ giữa 3 phương án.

---

## 14. Phân công và đóng góp

| Mã TV | Họ và tên | Vai trò & Module phụ trách | Đóng góp vào chuỗi Dữ liệu → KPI → Quyết định |
|---|---|---|---|
| **TV1** | Trần Võ Thanh Ngân | Nhóm trưởng; CI/Docker; `core.nls`, `environment.nls`, `scenarios.nls`, Giao diện 2D/3D (T01, T03, T10, T15) | Xây nền mô phỏng đồng nhất, vòng đời `go`, bản đồ 33×33, preset kịch bản và giao diện tương tác cho người quản lý |
| **TV2** | Trần Quốc Tuấn | `robot.nls`, `battery.nls`, Kiểm thử tích hợp E2E (T04, T12) | Cung cấp dữ liệu trạng thái robot, tiêu hao/sạc pin; kiểm chứng 56/56 E2E & 7/7 regression đảm bảo KPI và DSS chính xác |
| **TV3** | Nguyễn Khánh Vân | `orders.nls`, `basic-strategies.nls`, Giải thích khuyến nghị `T09`, Kịch bản demo (T05, T09, T14) | Sinh dữ liệu đơn hàng & deadline, cài 2 chiến lược đối chứng, chuyển `decision-summary-data` thành `Explanation` & `Trade-off Warning` |
| **TV4** | Nguyễn Đức Tiến | `routing.nls`, `congestion.nls`, `incidents.nls`, Phân tích kết quả & Báo cáo (T06, T13) | Tạo điều kiện vận hành động (tránh kệ, đo tắc nghẽn tuyến cho `Multi-criteria`, sự cố & phục hồi cho KPI `Resilience`); tổng hợp phân tích & đánh giá giới hạn |
| **TV5** | Phạm Đăng Khôi | Hợp đồng kỹ thuật `T02`, `metrics.nls`, `decision-engine.nls`, Thực nghiệm BehaviorSpace (T02, T07, T08, T11) | Khóa hợp đồng dữ liệu 12 module, cài đặt 5 KPI, lõi chuẩn hóa/xếp hạng DSS, `Multi-criteria` và thực hiện 360 lượt benchmark/ma trận trên Docker |

---

## 15. Phụ lục

### 15.1. Danh mục tài liệu tham khảo và minh chứng kèm theo trong Repository

- Hợp đồng kỹ thuật & Data Dictionary chuẩn: [`docs/dss-contract.md`](dss-contract.md)
- Tài liệu mô tả mô hình và thuật toán: [`docs/model-description.md`](model-description.md), [`docs/algorithms.md`](algorithms.md)
- Báo cáo thực nghiệm T11 và dữ liệu CSV gốc: [`docs/experiments.md`](experiments.md), [`experiments/results/t11-kpi-summary.csv`](../experiments/results/t11-kpi-summary.csv), [`experiments/results/t11-dss-matrix-summary.csv`](../experiments/results/t11-dss-matrix-summary.csv)
- Biên bản kiểm thử từng module và tích hợp T12: [`docs/T05_test_case.md`](T05_test_case.md), [`docs/T06_test_case.md`](T06_test_case.md), [`docs/T07_test_case.md`](T07_test_case.md), [`docs/T08_test_case.md`](T08_test_case.md), [`docs/T09_test_case.md`](T09_test_case.md), [`docs/T12_test_report.md`](T12_test_report.md)
- Minh chứng hồi quy T12: [`docs/evidence/T12/Retest/04-regression-results.txt`](evidence/T12/Retest/04-regression-results.txt)

### 15.2. Hướng dẫn chạy nhanh trên máy cá nhân

1. **Chạy giao diện trực quan (NetLogo 7.0.4):** Mở `model/WarehouseRobot.nlogox`, chọn `scenario-preset` và `management-goal`, bấm **Setup**, sau đó bấm **Run Comparison** để quan sát kết quả xếp hạng và khuyến nghị.
2. **Chạy thực nghiệm tái lập (Docker):** Thực thi `docker compose build` và `.\scripts\run-experiments.ps1 -Experiment all-t11 -Threads 4`.
