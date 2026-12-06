# T12 – Biên bản kiểm thử tích hợp End-to-End

## 1. Thông tin nhiệm vụ

- Dự án: Warehouse Robot DSS
- Người thực hiện: TV2 – Tuấn
- Nhánh: `test/end-to-end`
- Commit kiểm thử ban đầu: `51a7861` (T11, PR #18)
- Commit retest: `e1e3f25` (nhánh `fix/T12-strategy-kpi-consistency`, kiểm thử trên `test/t12-retest`)
- Commit sau merge và đồng bộ nhánh bàn giao: `7939373` (PR #21)
- Ngày kiểm thử: 06–07/12/2026
- Hạn nhiệm vụ: 07/12/2026
- Trạng thái: Retest kỹ thuật PASS; PR #21 đã merge, hai issue đã đóng; chờ nghiệm thu Docker và PR bàn giao.

## 2. Mục tiêu và phạm vi

Clone sạch repository, kiểm tra Docker, kiểm thử tích hợp các module và luồng DSS từ khởi tạo, mô phỏng, thu thập KPI, chuẩn hóa, tính điểm, xếp hạng đến khuyến nghị và cảnh báo đánh đổi. Ghi nhận lỗi, chuyển đúng owner và kiểm thử lại trước khi đóng issue.

## 3. Môi trường và phiên bản

Windows, NetLogo 7.0.4; repository `lunatran141/warehouse-robot-dss`; thư mục `D:\DSS\T12-test`. HEAD ban đầu tại `51a7861`, trùng origin/main và origin/test/end-to-end tại thời điểm kiểm tra. Sau khi PR #21 được merge, nhánh `test/end-to-end` đã fast-forward đến `7939373`, trùng origin/main tại thời điểm xác minh. Không có thay đổi tracked; thư mục minh chứng chưa được Git theo dõi.

Docker được cấu hình với Java 17, NetLogo 7.0.4 và SHA256. Docker CLI không khả dụng trên máy kiểm thử. Minh chứng CI được lưu riêng; cần đối chiếu SHA của run CI #64 trước nghiệm thu. Không khẳng định toàn bộ E2E đã chạy trong Docker.

## 4. Kiểm tra CI và Docker

| Nội dung | Minh chứng |
|---|---|
| CI thành công | [01](evidence/T12/CI/01-ci-64-success.png) |
| Checkout | [02](evidence/T12/CI/02-checkout-repository.png) |
| Cấu trúc dự án | [03](evidence/T12/CI/03-validate-project-structure.png) |
| Docker Compose | [04](evidence/T12/CI/04-validate-docker-compose.png) |
| Build image | [05](evidence/T12/CI/05-build-docker-image.png) |
| Smoke artifact | [06](evidence/T12/CI/06-upload-smoke-test-result.png) |
| Smoke test và T09 | [07](evidence/T12/CI/07-smoke-test-and-t09-assertions.png) |
| T09 artifact | [08](evidence/T12/CI/08-upload-t09-test-results.png) |

Workflow hiện tại kiểm tra cấu trúc, validate Compose, build image, chạy smoke test, kiểm tra CSV không rỗng, chạy T09 assertions và upload artifact. Các CSV thực nghiệm T11 có sẵn trong repository nhưng không được coi là kết quả chạy mới của T12.

## 5. Kiểm thử tích hợp

| Nhóm | Quan sát | Minh chứng |
|---|---|---|
| Khởi tạo | Ready, 8 robot, pin 100, tick 0 | [09](evidence/T12/Integration/09-setup-ready.png), [11](evidence/T12/Integration/11-robot-initial-state.png) |
| Môi trường | 1089 patch, robot khởi tạo trên aisle | [10](evidence/T12/Integration/10-environment-layout.png) |
| Robot | Tick 10 có 5 đơn; tick 100 hoàn thành 7 đơn | [12](evidence/T12/Integration/12-robot-progress-tick-10.png), [13](evidence/T12/Integration/13-robot-progress-tick-100.png) |
| Pin và phục hồi | Có pin thấp, sạc, phục hồi và tái phân công; giới hạn pin hợp lệ trong các lần kiểm tra | [14](evidence/T12/Integration/14-battery-low-tick-100.png), [15](evidence/T12/Integration/15-battery-charging-tick-110.png), [16](evidence/T12/Integration/16-battery-recovery-tick-120.png), [17](evidence/T12/Integration/17-battery-progress-tick-140.png) |
| Đơn hàng | Trạng thái và ưu tiên hợp lệ trong mẫu kiểm tra; bộ đếm trễ sai tại tick 140 (33 thay vì 34) | [17a](evidence/T12/Integration/17a-orders-counters-tick-140.png), [17b](evidence/T12/Integration/17b-orders-status-and-priority.png), [17c](evidence/T12/Integration/17c-late-counter-mismatch.png) |
| Pickup/delivery | Quan hệ robot–đơn hàng nhất quán tại các mốc kiểm tra; tick 200 hoàn thành 13 đơn | [18](evidence/T12/Integration/18-pickup-delivery-consistency-tick-140.png), [19](evidence/T12/Integration/19-pickup-delivery-progress-tick-160.png), [20](evidence/T12/Integration/20-pickup-delivery-progress-tick-200.png) |
| Routing | Bước đi hợp lệ trong mẫu kiểm tra; tránh patch bị chặn, trả nobody khi bị bao vây | [21](evidence/T12/Integration/21-routing-consistency-tick-200.png), [22](evidence/T12/Integration/22-routing-progress-tick-230.png), [23](evidence/T12/Integration/23-routing-next-step-tick-230.png), [24](evidence/T12/Integration/24-routing-blocked-path-and-trapped.png) |
| Congestion | Công thức congestion và path reporter phù hợp mẫu kiểm tra; robot chờ và tiếp tục di chuyển sau khi bỏ chặn | [25](evidence/T12/Integration/25-congestion-initial-state.png), [26](evidence/T12/Integration/26-congestion-formula-validation.png), [27](evidence/T12/Integration/27-congestion-path-reporter.png), [28](evidence/T12/Integration/28-congestion-robot-baseline.png), [29](evidence/T12/Integration/29-congestion-forced-waiting.png), [30](evidence/T12/Integration/30-congestion-waiting-recovery.png), [31](evidence/T12/Integration/31-congestion-yield-precheck.png), [32](evidence/T12/Integration/32-congestion-yield-pass.png) |

Các kiểm tra có can thiệp trạng thái được thực hiện riêng; batch E2E khởi tạo lại mô hình.

## 6. Kiểm thử End-to-End ban đầu

Mỗi kịch bản chạy Nearest, Least workload, Multi-criteria; Balanced, seed 10, 300 tick mỗi chiến lược. Tổng cộng 12 lượt, 3600 tick. Trọng số Speed/On-time/Energy/Load balance/Resilience: 20/25/20/15/20.

| Kịch bản | Robot | Spawn | Priority | Pin | Congestion | Incident |
|---|---:|---:|---:|---:|---:|---:|
| Normal | 8 | .20 | .15 | 100 | .1 | 0 |
| Peak | 8 | .55 | .35 | 100 | .3 | .005 |
| Congestion | 12 | .40 | .25 | 100 | .8 | .015 |
| Incidents | 8 | .35 | .30 | 60 | .4 | .035 |

Log gốc: [e2e-batch-results.txt](evidence/T12/Logs/e2e-batch-results.txt).

| Điều kiện | Normal | Peak | Congestion | Incidents |
|---|---|---|---|---|
| Kết thúc đúng tick | PASS | PASS | PASS | PASS |
| Đủ ba chiến lược | PASS | PASS | PASS | PASS |
| Phạm vi KPI | PASS | PASS | PASS | PASS |
| Phạm vi chuẩn hóa | PASS | PASS | PASS | PASS |
| Tổng điểm thành phần | PASS | PASS | PASS | PASS |
| Thứ tự xếp hạng | PASS | PASS | PASS | PASS |
| Khuyến nghị khớp hạng 1 | PASS | PASS | PASS | PASS |
| Giải thích không rỗng | PASS | PASS | PASS | PASS |
| Cảnh báo không rỗng | PASS | PASS | PASS | PASS |
| Interface–KPI | FAIL | FAIL | FAIL | FAIL |
| Giới hạn pin | PASS | PASS | PASS | PASS |
| Bộ đếm năng lượng | PASS | PASS | PASS | PASS |
| Bộ đếm hoàn thành | PASS | PASS | PASS | PASS |
| Bộ đếm trễ | PASS | PASS | FAIL | FAIL |
| Tổng | 13/14 | 13/14 | 12/14 | 12/14 |

Tổng 50/56 PASS (89,29%), 6/56 FAIL (10,71%), thuộc hai nhóm lỗi. Không có runtime error làm gián đoạn batch.

## 7. Kết quả DSS ban đầu

| Kịch bản | Nearest | Least workload | Multi-criteria | Khuyến nghị | Chênh hạng 2 |
|---|---:|---:|---:|---|---:|
| Normal | .221468 | .390552 | .833420 | Multi-criteria | .443 |
| Peak | .741639 | .021333 | .786778 | Multi-criteria | .045 |
| Congestion | .586975 | .280668 | .677540 | Multi-criteria | .091 |
| Incidents | .615525 | .450000 | .239979 | Nearest | .166 |

Peak xuất cảnh báo sát điểm (chênh lệch dưới .05). Incidents khuyến nghị Nearest thay vì mặc định Multi-criteria. Các khuyến nghị mang tính tham khảo.

Minh chứng: [Interface Peak](evidence/T12/End-to-End/33-e2e-peak-balanced-interface.png), [Ranking](evidence/T12/End-to-End/34-e2e-peak-balanced-ranking.png), [Interface mismatch](evidence/T12/End-to-End/35-e2e-interface-consistency.png), [Configuration](evidence/T12/End-to-End/35a-e2e-configuration.png).

Giới hạn: batch kiểm tra phạm vi Min-Max và tổng điểm, chưa xác minh độc lập mọi công thức và mọi mục tiêu quản lý. Kiểm tra trạng thái cuối mô phỏng phản ánh lượt cuối của Run Comparison. Cùng seed không bảo đảm luồng sự kiện giống hệt giữa các chiến lược. Không suy rộng kết quả một seed cho mọi điều kiện vận hành.

## 8. Danh sách lỗi

| Mã nội bộ | Mô tả | Owner đề xuất | Trạng thái |
|---|---|---|---|
| T12-B01 | total-orders-late lệch tại một số tick; update-orders trước tick là nguyên nhân đã nhận diện | TV1 phối hợp TV3 | [#19](https://github.com/lunatran141/warehouse-robot-dss/issues/19) – Retest PASS; Closed |
| T12-B02 | Active Strategy được khôi phục thành Nearest nhưng KPI hiện tại thuộc Multi-criteria sau Run Comparison | TV5 phối hợp owner Interface | [#20](https://github.com/lunatran141/warehouse-robot-dss/issues/20) – Retest PASS; Closed |

B01 tái hiện ở Congestion và Incidents trong batch; B02 tái hiện cả 4 kịch bản. Owner trong bảng là đề xuất; chưa xác minh assignee chính thức. Cả hai issue đã đóng theo ảnh danh sách Issues ngày 07/12/2026.

## 9. Retest sau sửa lỗi (07/12/2026)

Commit `e1e3f2533f16c59735b2044385de64bd7cdcf676` sửa `model/src/core.nls` (chuyển update-orders sau tick) và `model/src/decision-engine.nls` (chạy chiến lược đang chọn ở lượt cuối), bổ sung `experiments/t12-regression.xml`. TV2 kiểm thử trên nhánh local `test/t12-retest`, không sửa source. Regression được chạy bằng Observer, không phải thực thi XML BehaviorSpace.

### 9.1. E2E trước và sau sửa

Cùng cấu hình mục 6: Balanced, seed 10, 300 tick, 4 kịch bản × 3 chiến lược; Active Strategy ban đầu là Nearest.

| Kịch bản | Trước sửa | Sau sửa | Interface–KPI | Late Counter |
|---|---:|---:|---|---|
| Normal | 13/14 | 14/14 | PASS | PASS |
| Peak | 13/14 | 14/14 | PASS | PASS |
| Congestion | 12/14 | 14/14 | PASS | PASS |
| Incidents | 12/14 | 14/14 | PASS | PASS |
| Tổng | 50/56 | 56/56 | 4/4 PASS | 4/4 PASS |

Tỷ lệ PASS tăng từ 89,29% lên 100%; 6 điều kiện FAIL ban đầu đều PASS. Tất cả 14 điều kiện ở mục 6 đều PASS trên cả bốn kịch bản. Không có runtime error làm gián đoạn batch.

### 9.2. Đối chiếu kết quả DSS

60 giá trị KPI thô và 12 điểm tổng hợp giữ nguyên theo từng cặp kịch bản–chiến lược; thứ tự chạy thay đổi nhưng thứ hạng và khuyến nghị không đổi.

| Kịch bản | Khuyến nghị | Điểm trước | Điểm sau |
|---|---|---:|---:|
| Normal | Multi-criteria | 0.833420 | 0.833420 |
| Peak | Multi-criteria | 0.786778 | 0.786778 |
| Congestion | Multi-criteria | 0.677540 | 0.677540 |
| Incidents | Nearest | 0.615525 | 0.615525 |

Cảnh báo sát điểm của Peak vẫn xuất hiện (0.045 < 0.05).

### 9.3. Regression bổ sung

Balanced, seed 10; kiểm tra Late Counter với Nearest ở bốn kịch bản và kiểm tra Active Strategy ở Peak.

| Test | Sai lệch | Kết quả |
|---|---:|---|
| Late – Normal | 0/300 | PASS |
| Late – Peak | 0/300 | PASS |
| Late – Congestion | 0/300 | PASS |
| Late – Incidents | 0/300 | PASS |
| Strategy – Nearest | 0 | PASS |
| Strategy – Least workload | 0 | PASS |
| Strategy – Multi-criteria | 0 | PASS |

Regression 7/7 PASS; 1.200/1.200 lần kiểm tra bộ đếm theo tick đạt; TOTAL-FAILURES = 0. Hai lỗi đạt retest kỹ thuật trong phạm vi đã kiểm tra.

### 9.4. Minh chứng retest

- [Log E2E](evidence/T12/Retest/01-e2e-retest-results.txt)
- [Interface trên](evidence/T12/Retest/02-e2e-retest-interface-upper.png)
- [Interface dưới](evidence/T12/Retest/03-e2e-retest-interface-lower.png)
- [Kết quả regression trích từ Command Center](evidence/T12/Retest/04-regression-results.txt)
- Không có ảnh regression riêng; sử dụng log kết quả regression làm minh chứng.

## 10. Tích hợp bản fix và đóng issue

[PR #21](https://github.com/lunatran141/warehouse-robot-dss/pull/21) đã được TV2 xác nhận retest, Approve và merge vào main ngày 07/12/2026; giao diện PR ghi nhận 2 checks passed. Commit sau merge: `7939373`. Hai issue #19 và #20 đã đóng; danh sách Issues hiển thị 0 Open, 2 Closed.

Sau `git fetch origin --prune`, lệnh `git diff e1e3f25 origin/main -- model/src/core.nls model/src/decision-engine.nls experiments/t12-regression.xml` không trả về khác biệt. Nhánh `test/end-to-end` đã được cập nhật bằng `git merge --ff-only origin/main`. Kết quả `git status --short` chỉ có biên bản và thư mục minh chứng chưa được theo dõi. Không thực hiện lại E2E trên commit squash; xác minh nội dung ba file fix bằng Git diff.

| Minh chứng | Đường dẫn |
|---|---|
| Hai issue trước khi đóng | [Ảnh](evidence/T12/Issues/01-issues-before-close.webp) |
| PR #21 đang mở | [Ảnh](evidence/T12/Issues/02-fix-pr-21-open.webp) |
| Comment xác nhận retest | [Ảnh](evidence/T12/Issues/03a-fix-pr-21-retest-comment.webp) |
| Approve và merge PR #21 | [Ảnh](evidence/T12/Issues/04-fix-pr-21-merged.webp) |
| Hai issue đã đóng | [Ảnh](evidence/T12/Issues/05-issues-closed.webp) |

### 10.1. Danh mục minh chứng bàn giao

| Thư mục | Ảnh | TXT |
|---|---:|---:|
| CI | 8 | 0 |
| Integration | 27 | 0 |
| End-to-End | 8 | 0 |
| Issues | 5 | 0 |
| Logs | 0 | 1 |
| Retest | 2 | 2 |
| README | 0 | 1 |
| Tổng | 50 | 4 |

Tổng 54 file minh chứng theo cây thư mục do TV2 cung cấp, chưa bao gồm biên bản này. Xem [README](evidence/T12/README.txt).

## 11. Nghiệm thu và kết luận

| Hạng mục | Trạng thái |
|---|---|
| B01 – Late Counter | Retest PASS |
| B02 – Interface KPI | Retest PASS |
| E2E sau sửa | 56/56 PASS |
| Regression | 7/7 PASS |
| Docker | Chờ đối chiếu SHA CI #64 và xác nhận phạm vi với Leader; chưa chạy Docker local |
| Tích hợp bản fix | PASS – PR #21 đã merge; ba file fix khớp bản retest; nhánh bàn giao tại 7939373 |
| Issues | Hai issue #19 và #20 đã đóng; URL và minh chứng đã bổ sung; assignee chính thức chưa xác minh |
| Bàn giao | Chờ commit, push và PR trên test/end-to-end |

Kết luận: bản fix e1e3f25 đạt kiểm thử kỹ thuật T12 trong phạm vi thực hiện; không còn lỗi đã biết tái hiện trong batch và regression. Không suy rộng sang mọi seed, mục tiêu quản lý hoặc mọi trạng thái robot. Đã hoàn tất kiểm thử kỹ thuật, tích hợp bản fix và đóng hai issue. Còn chờ xác nhận Docker, assignee và commit/push/PR bàn giao trước khi xác nhận hoàn thành toàn bộ nhiệm vụ. Không cần workflow riêng nếu Leader chấp nhận Docker CI kết hợp E2E NetLogo local; nếu yêu cầu E2E hoàn toàn trong Docker thì cần bổ sung minh chứng tương ứng.
