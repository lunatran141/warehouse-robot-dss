# Kết quả Thực nghiệm BehaviorSpace & Docker — Task T11

Tài liệu này ghi nhận thiết kế thực nghiệm, quy trình tái lập headless bằng BehaviorSpace / Docker, bảng tổng hợp KPI trên 10 seed và ma trận khuyến nghị tham khảo cho toàn bộ 4 kịch bản vận hành của mô hình `model/WarehouseRobot.nlogox` (NetLogo 7.0.4).

## 1. Thiết kế thực nghiệm & quy tắc so sánh công bằng

- **Mô hình kiểm thử**: `model/WarehouseRobot.nlogox` tích hợp đủ 12 module `model/src/*.nls` trên lưới kho `33×33` (`-16..16`, tắt wrapping).
- **Quy tắc công bằng**: Mọi chiến lược điều phối (`Nearest`, `Least workload`, `Multi-criteria`) đều chạy trên cùng bản đồ kho, cùng bộ tham số kịch bản, cùng giới hạn `sim-max-ticks = 300` và cùng tập 10 hạt giống ngẫu nhiên `sim-seed = 1..10`.
- **Hai thí nghiệm chính trong `experiments/experiments.xml`**:
  1. `t11-strategy-benchmark` (**120 lượt chạy** = 4 kịch bản × 3 chiến lược × 10 seed, `management-goal = "Balanced"`): đo 5 KPI cốt lõi (`Speed`, `On-time`, `Energy`, `Balance`, `Resilience`) cùng 8 chỉ số bổ trợ (`Completed`, `Pending`, `Late rate`, `Total energy`, `Avg wait`, `Charges`, `Congestion events`, `Recovery rate`).
  2. `t11-dss-goal-matrix` (**240 lượt `run-comparison`** = 4 kịch bản × 6 mục tiêu quản lý × 10 seed, tương đương 720 lượt mô phỏng con bên trong Decision Engine): đo phân bố chiến lược hạng 1, điểm tổng hợp `Strategy Score`, độ chênh lệch hạng 1–hạng 2 (`score-gap`), tần suất sát điểm (`< 0.05`) và đánh đổi phổ biến.
- **Hai thí nghiệm hồi quy CI giữ nguyên**: `smoke-test` (10 ticks) và `decision-engine-smoke` (`Peak`, `Balanced`, `sim-seed = 1`).

### Bảng tham số 4 kịch bản (`model/src/scenarios.nls`)

| Kịch bản | `num-robots` | `order-spawn-rate` | `priority-order-ratio` | `initial-battery` | `congestion-level` | `incident-prob` | `sim-max-ticks` | Mục đích kiểm chứng |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Normal** | 8 | 0.20 | 0.15 | 100 | 0.1 | 0.000 | 300 | Kho thông thoáng, tải nhẹ, làm mốc so sánh |
| **Peak** | 8 | 0.55 | 0.35 | 100 | 0.3 | 0.005 | 300 | Cao điểm phát sinh đơn và đơn ưu tiên |
| **Congestion** | 12 | 0.40 | 0.25 | 100 | 0.8 | 0.015 | 300 | Mật độ robot cao, lối đi dễ tắc và bị khóa |
| **Incidents** | 8 | 0.35 | 0.30 | 60 | 0.4 | 0.035 | 300 | Pin khởi tạo thấp, nhiều sự cố hỏng robot và thu hồi đơn |

## 2. Quy trình tái lập bằng Docker & tổng hợp dữ liệu

### Chạy bằng Docker (Linux / macOS / Git Bash)

```bash
# Kiểm tra smoke-test mặc định (tương thích CI)
./scripts/run-experiments.sh

# Chạy từng thí nghiệm T11 với 4 luồng
./scripts/run-experiments.sh t11-strategy-benchmark 4
./scripts/run-experiments.sh t11-dss-goal-matrix 4

# Hoặc chạy cả 2 thí nghiệm T11 liên tiếp
./scripts/run-experiments.sh all-t11 4
```

### Chạy trên Windows PowerShell

```powershell
# Chạy trong Docker (mặc định -Engine docker)
.\scripts\run-experiments.ps1 -Experiment smoke-test
.\scripts\run-experiments.ps1 -Experiment all-t11 -Threads 4

# Tùy chọn chạy trực tiếp bằng NetLogo 7.0.4 cài sẵn trên máy
.\scripts\run-experiments.ps1 -Experiment all-t11 -Threads 4 -Engine native
```

### Tổng hợp CSV và xuất bảng Markdown

```bash
python scripts/summarize-t11-results.py --print-markdown
```

Bộ 4 tệp kết quả chính thức được lưu tại `experiments/results/`:
- `t11-strategy-benchmark.csv` (120 dòng dữ liệu thô)
- `t11-dss-goal-matrix.csv` (240 dòng dữ liệu thô)
- `t11-kpi-summary.csv` (12 nhóm kịch bản × chiến lược với `mean`, `stdev`, `min`, `max`)
- `t11-dss-matrix-summary.csv` (24 ô kịch bản × mục tiêu quản lý)

## 3. Kết quả so sánh KPI theo 4 kịch bản (10 seed `1..10`)

Chiều tốt của 5 KPI cốt lõi: **Speed** (`ticks/đơn`, thấp hơn tốt hơn), **On-time** (`%`, cao hơn tốt hơn), **Energy** (`đv pin/đơn`, thấp hơn tốt hơn), **Balance** (`0..1`, cao hơn tốt hơn), **Resilience** (`0..1`, cao hơn tốt hơn). Số liệu trong bảng có dạng `mean ± stdev (min–max)`.

### 3.1. Kịch bản `Normal`

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Pending (tb) | Charges (tb) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nearest | 99.15 ± 3.86 (93.38–107.25) | 14.73 ± 3.45 (9.43–20.00) | 110.29 ± 3.86 (104.00–116.80) | 0.965 ± 0.075 (0.811–1.000) | 0.620 ± 0.014 (0.588–0.644) | 16.00 | 44.60 | 16.00 |
| Least workload | **93.72 ± 8.19** (82.06–105.44) | 15.55 ± 2.60 (12.77–18.92) | **105.92 ± 4.36** (98.06–112.94) | 0.950 ± 0.080 (0.834–1.000) | **0.623 ± 0.012** (0.603–0.638) | **16.30** | 44.10 | 16.00 |
| Multi-criteria | 99.61 ± 8.20 (86.00–110.19) | **16.91 ± 3.35** (12.28–23.53) | 110.22 ± 3.17 (103.75–114.50) | **1.000 ± 0.000** (1.000–1.000) | 0.619 ± 0.020 (0.596–0.654) | 16.00 | 46.00 | 16.00 |

- **Nhận xét**: Khi kho thoáng và không có sự cố, `Least workload` đạt trung bình `Speed` nhanh nhất (`93.72` so với `99.15` của `Nearest`) và `Energy` thấp nhất (`105.92`), đồng thời hoàn thành nhỉnh hơn (`16.30` đơn). Ngược lại, `Multi-criteria` dẫn đầu `On-time` (`16.91%`, cao hơn `Nearest` `+2.18` điểm %) và giữ `Balance = 1.000` tuyệt đối trên cả 10 seed (`16.00 ± 0.00` đơn, đúng 2 đơn/robot). Đánh đổi là `Least workload` có độ phân tán `Speed` lớn hơn `Nearest` (`±8.19` so với `±3.86`).

### 3.2. Kịch bản `Peak`

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Pending (tb) | Recovery ↑ (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nearest | **109.98 ± 3.54** (104.94–116.00) | 4.13 ± 0.62 (3.36–5.60) | **114.12 ± 3.86** (106.47–121.93) | 0.965 ± 0.075 (0.811–1.000) | **0.533 ± 0.005** (0.524–0.538) | **16.00** | 144.60 | 49.53 |
| Least workload | 111.27 ± 4.56 (103.67–118.06) | 3.55 ± 1.05 (1.59–5.30) | 119.53 ± 5.93 (109.71–130.14) | 0.863 ± 0.098 (0.735–1.000) | 0.530 ± 0.006 (0.522–0.542) | 15.40 | 153.00 | 46.12 |
| Multi-criteria | 112.32 ± 3.32 (108.19–119.69) | **4.49 ± 0.99** (3.31–6.56) | 114.56 ± 1.58 (111.06–116.38) | **1.000 ± 0.000** (1.000–1.000) | **0.533 ± 0.003** (0.528–0.539) | **16.00** | 148.40 | **50.58** |

- **Nhận xét**: Dưới áp lực đơn cao (`order-spawn-rate = 0.55`, tồn đọng trung bình `145–153` đơn), `Least workload` tụt lại rõ rệt trên cả 5 KPI (`Completed` giảm xuống `15.40`, `Energy` tăng lên `119.53`, `Balance` hạ còn `0.863`) vì ưu tiên robot ít tải bất chấp quãng đường di chuyển rỗng dài. Cuộc đua chính diễn ra giữa `Nearest` (nhanh nhất `109.98`, tiết kiệm năng lượng nhất `114.12`) và `Multi-criteria` (`On-time` cao nhất `4.49%`, `Balance = 1.000` trên cả 10 seed, `Energy` ổn định nhất với `stdev = 1.58` và `Recovery = 50.58%`).

### 3.3. Kịch bản `Congestion`

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Charges (tb) | Recovery ↑ (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nearest | **91.16 ± 6.47** (80.64–101.16) | 9.30 ± 1.87 (5.62–11.90) | 116.83 ± 8.66 (107.42–135.79) | 0.864 ± 0.139 (0.578–1.000) | **0.578 ± 0.011** (0.555–0.590) | 22.70 | 24.00 | 28.84 |
| Least workload | 94.00 ± 6.28 (80.04–100.42) | **10.27 ± 0.96** (7.92–11.39) | **112.10 ± 4.52** (106.16–121.38) | **0.903 ± 0.111** (0.731–1.000) | 0.577 ± 0.009 (0.557–0.589) | **23.50** | 23.70 | **33.44** |
| Multi-criteria | 92.26 ± 8.59 (74.25–103.33) | 10.00 ± 1.96 (5.00–11.83) | 114.18 ± 5.88 (108.96–125.50) | 0.883 ± 0.110 (0.705–1.000) | 0.573 ± 0.007 (0.562–0.584) | 23.10 | 24.20 | 26.80 |

- **Nhận xét**: Khi đội xe tăng lên 12 robot kèm `congestion-level = 0.8`, tổng sản lượng tăng lên `22.70–23.50` đơn nhưng xuất hiện đánh đổi rõ giữa tốc độ trung bình và phân bổ đội xe. `Nearest` vẫn nhanh nhất (`91.16`) nhưng tốn năng lượng nhất (`116.83`, có seed lên `135.79`) và dễ mất cân bằng tải (`Balance = 0.864`, min `0.578`). `Least workload` đạt trung bình tốt nhất về sản lượng (`23.50`), `On-time` (`10.27%`, độ lệch chuẩn nhỏ nhất `0.96`), `Energy` (`112.10`), `Balance` (`0.903`) và `Recovery` (`33.44%`). `Multi-criteria` đứng giữa trên hầu hết chỉ số và đạt đỉnh tốc độ ở seed thuận lợi (`min = 74.25`).

### 3.4. Kịch bản `Incidents`

| Chiến lược | Speed ↓ (ticks/đơn) | On-time ↑ (%) | Energy ↓ (pin/đơn) | Balance ↑ (0–1) | Resilience ↑ (0–1) | Completed (tb) | Total Energy (tb) | Recovery ↑ (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nearest | 120.16 ± 23.01 (86.24–168.93) | 3.48 ± 1.44 (1.30–5.33) | **118.99 ± 14.83** (98.33–143.58) | **0.546 ± 0.129** (0.229–0.658) | **0.535 ± 0.023** (0.484–0.566) | 14.60 | 1710.3 | 36.39 |
| Least workload | **112.68 ± 11.51** (95.42–130.06) | **4.51 ± 2.45** (1.20–7.50) | 123.44 ± 32.42 (87.57–191.50) | 0.542 ± 0.202 (0.229–0.803) | 0.534 ± 0.035 (0.472–0.584) | **14.70** | 1699.3 | **43.26** |
| Multi-criteria | 119.09 ± 15.41 (102.92–157.69) | 2.68 ± 1.40 (0.00–4.92) | 122.76 ± 16.82 (94.50–156.18) | **0.546 ± 0.131** (0.334–0.794) | 0.531 ± 0.013 (0.513–0.546) | 13.90 | **1677.2** | 36.85 |

- **Nhận xét**: Khi pin khởi tạo giảm còn 60% và xác suất sự cố tăng lên `0.035`, cả 3 chiến lược đều chịu dao động mạnh theo chuỗi sự cố ngẫu nhiên (`Balance` rơi từ `0.86–1.00` xuống `~0.54`). `Least workload` dẫn đầu trung bình ở `Speed` (`112.68`, độ lệch chuẩn thấp nhất `11.51`), `On-time` (`4.51%`) và `Recovery` (`43.26%`), nhưng gặp rủi ro đuôi lớn về năng lượng/đơn (`stdev = 32.42`, max `191.50` ở seed hoàn thành ít đơn nhất `8` đơn). `Nearest` có `Energy/đơn` trung bình thấp nhất (`118.99`) và `Resilience` nhỉnh nhất (`0.535`), còn `Multi-criteria` giữ mức tiêu thụ tổng năng lượng thấp nhất (`1677.2`) và dải `Resilience` ít biến động nhất (`0.513–0.546`, `stdev = 0.013`).

## 4. Ma trận khuyến nghị tham khảo 4 kịch bản × 6 mục tiêu (10 seed)

Dữ liệu tổng hợp từ `experiments/results/t11-dss-matrix-summary.csv` (240 lượt `run-comparison`). Cột `Thắng (N/L/M)` lần lượt là số seed hạng 1 của `Nearest` / `Least workload` / `Multi-criteria` trên 10 seed.

| Kịch bản | Mục tiêu quản lý | Dẫn đầu (/10 seed) | Thắng (N/L/M) | Điểm hạng 1 (tb) | Gap (tb) | Sát điểm (<0.05) | Đánh đổi hay gặp |
|---|---|---|---:|---:|---:|---:|---|
| Normal | Balanced | Least workload | 3 / 6 / 1 | 0.814 | 0.276 | 1 | Speed (5/10), Energy (4/10) |
| Normal | Fast Delivery | Least workload | 3 / 4 / 3 | 0.794 | 0.275 | 3 | Energy (7/10), Resilience (5/10) |
| Normal | Minimize Late Orders | Multi-criteria | 3 / 3 / 4 | 0.832 | 0.266 | 1 | Energy (7/10), Speed (4/10) |
| Normal | Save Energy | Least workload | 0 / 6 / 4 | 0.791 | 0.240 | 0 | Speed (7/10), On-time (6/10) |
| Normal | Load Balance | Nearest / Least workload | 4 / 4 / 2 | 0.860 | 0.159 | 1 | Speed (6/10), Energy (6/10) |
| Normal | Incident Resilience | Least workload | 1 / 5 / 4 | 0.865 | 0.355 | 0 | Speed (8/10), Energy (4/10) |
| Peak | Balanced | Nearest | 6 / 0 / 4 | 0.817 | 0.247 | 2 | On-time (4/10), Resilience (4/10) |
| Peak | Fast Delivery | Nearest | 6 / 0 / 4 | 0.781 | 0.236 | 1 | On-time (6/10), Resilience (5/10) |
| Peak | Minimize Late Orders | Nearest / Multi-criteria | 5 / 0 / 5 | 0.786 | 0.231 | 1 | Speed (7/10), Energy (4/10) |
| Peak | Save Energy | Nearest | 5 / 1 / 4 | 0.839 | 0.290 | 1 | Speed (5/10), On-time (4/10) |
| Peak | Load Balance | Nearest | 6 / 0 / 4 | 0.868 | 0.199 | 1 | Speed (5/10), On-time (4/10) |
| Peak | Incident Resilience | Nearest | 8 / 0 / 2 | 0.862 | 0.343 | 0 | On-time (6/10), Energy (5/10) |
| Congestion | Balanced | Multi-criteria | 3 / 3 / 4 | 0.823 | 0.246 | 1 | Energy (7/10), Speed (4/10) |
| Congestion | Fast Delivery | Nearest / Least workload | 4 / 4 / 2 | 0.845 | 0.370 | 0 | Energy (6/10), Balance (6/10) |
| Congestion | Minimize Late Orders | Nearest / Multi-criteria | 4 / 2 / 4 | 0.860 | 0.321 | 1 | Energy (6/10), On-time (4/10) |
| Congestion | Save Energy | Nearest / Least workload | 4 / 4 / 2 | 0.833 | 0.316 | 0 | Speed (5/10), On-time (5/10) |
| Congestion | Load Balance | Multi-criteria | 3 / 3 / 4 | 0.835 | 0.212 | 1 | Energy (6/10), Speed (5/10) |
| Congestion | Incident Resilience | Nearest | 4 / 3 / 3 | 0.839 | 0.343 | 1 | Energy (8/10), Balance (5/10) |
| Incidents | Balanced | Nearest | 5 / 4 / 1 | 0.845 | 0.438 | 1 | Speed (5/10), On-time (2/10) |
| Incidents | Fast Delivery | Least workload / Multi-criteria | 2 / 4 / 4 | 0.821 | 0.344 | 1 | Resilience (6/10), Speed (4/10) |
| Incidents | Minimize Late Orders | Least workload | 3 / 5 / 2 | 0.896 | 0.463 | 0 | Speed (5/10), Resilience (4/10) |
| Incidents | Save Energy | Multi-criteria | 1 / 4 / 5 | 0.875 | 0.418 | 1 | Speed (7/10), Energy (2/10) |
| Incidents | Load Balance | Nearest | 5 / 3 / 2 | 0.910 | 0.520 | 0 | Speed (4/10), On-time (3/10) |
| Incidents | Incident Resilience | Nearest | 5 / 4 / 1 | 0.915 | 0.525 | 0 | Speed (4/10), Balance (3/10) |

### Kết luận DSS từ 240 lượt so sánh

1. **Không có chiến lược thống trị tuyệt đối**: Tổng cộng trên 240 lượt, `Nearest` đứng hạng 1 ở `93` lượt (`38.8%`), `Multi-criteria` ở `75` lượt (`31.3%`) và `Least workload` ở `72` lượt (`30.0%`). Không có ô kịch bản–mục tiêu nào thắng `10/10` seed (tỷ lệ dẫn đầu dao động từ `4/10` đến `8/10`).
2. **Mỗi chiến lược có vùng phù hợp riêng**:
   - `Least workload` mạnh khi kho thoáng (`Normal`, dẫn đầu 4/6 mục tiêu và đồng dẫn đầu `Load Balance`) hoặc khi cần giảm tỷ lệ trễ/tăng phục hồi trong kịch bản `Incidents`.
   - `Nearest` nổi bật trong kịch bản `Peak` (dẫn đầu 5/6 mục tiêu và chia đôi `Minimize Late Orders` `5/5` với `Multi-criteria`), còn `Least workload` gần như không cạnh tranh được ở `Peak` (chỉ thắng `1/60` lượt).
   - `Multi-criteria` phát huy ưu thế khi mục tiêu cần cân bằng nhiều tiêu chí xung đột hoặc giảm đơn trễ/tiết kiệm năng lượng có kiểm soát (`Normal` – `Minimize Late Orders`, `Congestion` – `Balanced` / `Load Balance`, `Incidents` – `Save Energy`, đồng dẫn đầu ở `Peak` – `Minimize Late Orders` và `Incidents` – `Fast Delivery`).
3. **Vai trò của đánh đổi và người quản lý**: Có `19/240` lượt (`7.9%`) rơi vào trạng thái sát điểm (`score-gap < 0.05`), cao nhất ở `Normal / Fast Delivery` (`3/10` lượt) và `Peak / Balanced` (`2/10` lượt). Ngoài ra, chiến lược hạng 1 thường phải đánh đổi 1–2 KPI phụ (chủ yếu `Energy`, `Speed` hoặc `On-time`). Vì vậy, kết quả từ Decision Engine chỉ đóng vai trò khuyến nghị tham khảo; người quản lý cần đọc bảng KPI chi tiết và cảnh báo đánh đổi để chốt phương án phù hợp với bối cảnh thực tế.

## 5. Giới hạn thực nghiệm & nhận định kỹ thuật

- **Hiệu ứng nhịp chu kỳ pin tại `sim-max-ticks = 300`**: Với lưới `33×33` và 8 robot pin 100%, mỗi robot hoàn thành trung bình đúng 2 đơn kèm 2 lượt sạc trong 300 tick ở `Normal` và `Peak` (`Completed ≈ 16`, `Charges = 16.00`, `Multi-criteria` đạt `Balance = 1.000` trên cả 10 seed). Kéo dài chân trời mô phỏng (`500–1000` ticks) sẽ phá vỡ sự đồng pha này và tách rõ hơn khác biệt về thông lượng dài hạn.
- **Chỉ số chờ tắc nghẽn (`kpi-avg-wait-time`, `kpi-congestion-events`) rất thấp**: Ngay cả ở kịch bản `Congestion`, `avg-wait` chỉ `0.00–0.02` ticks/robot vì `routing.nls` chủ động rẽ nhánh né patch đông/khóa thay vì đứng chờ tại chỗ. Tác động của tắc nghẽn do đó thể hiện chủ yếu qua đường đi vòng dài hơn (tăng `Energy/đơn` và làm dao động `Speed`) hơn là số tick đứng yên.
- **Độ nhạy theo hạt giống ngẫu nhiên ở `Incidents`**: Vì `sim-max-ticks = 300` với `incident-prob = 0.035` và `initial-battery = 60` tạo ra các đợt hỏng robot/khóa lối ngẫu nhiên ảnh hưởng lớn tới số đơn hoàn thành (`8–21` đơn), đánh giá trên 1 seed đơn lẻ dễ bị nhiễu. Dùng trung bình + độ lệch chuẩn trên ít nhất 10 seed (như quy chuẩn T11) là cần thiết trước khi đưa ra kết luận báo cáo.
- **Bản chất tương đối của chuẩn hóa Min-Max trên 3 phương án**: Trong `run-comparison`, điểm chuẩn hóa `[0, 1]` phản ánh vị trí tương đối giữa 3 chiến lược trên đúng seed đang chạy; vì vậy một chênh lệch KPI tuyệt đối nhỏ vẫn có thể tạo ra khoảng cách điểm chuẩn hóa đáng kể nếu 3 chiến lược nằm sát nhau (ví dụ ở `Peak` khi `Resilience` chỉ chênh `0.530` so với `0.533`).
