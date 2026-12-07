T12 – MINH CHỨNG KIỂM THỬ TÍCH HỢP

Dự án: Warehouse Robot DSS
Người thực hiện: TV2 – Tuấn
Nhánh bàn giao: test/end-to-end
Ngày kiểm thử: 06–07/12/2026

## 1. Phiên bản kiểm thử

- Commit ban đầu: 51a7861
- Commit sửa lỗi: e1e3f25
- Commit sau merge: 7939373
- Pull Request sửa lỗi: #21 – Merged

## 2. Danh mục minh chứng

- CI/: 8 ảnh minh chứng Docker CI.
- Integration/: 27 ảnh kiểm thử tích hợp các module.
- End-to-End/: 8 ảnh minh chứng kiểm thử E2E ban đầu.
- Issues/: 5 ảnh quá trình báo lỗi, xác nhận retest, approve, merge và đóng issue.
- Logs/: 1 file log E2E ban đầu.
- Retest/: 2 ảnh giao diện và 2 file log kiểm thử lại.

Tổng cộng: 50 ảnh và 4 file TXT (bao gồm README này).

## 3. Kết quả kiểm thử

- E2E trước sửa lỗi: 50/56 PASS (89,29%).
- E2E sau sửa lỗi: 56/56 PASS (100%).
- Regression: 7/7 PASS.
- Kiểm tra bộ đếm đơn trễ: 1.200/1.200 tick không sai lệch.
- Kiểm tra Active Strategy và KPI: 3/3 PASS.
- Không thay đổi 60 giá trị KPI thô, 12 điểm tổng hợp, thứ tự xếp hạng và khuyến nghị trong phạm vi kiểm thử.

Phạm vi: 4 kịch bản Normal, Peak, Congestion, Incidents; mục tiêu Balanced; seed 10.

## 4. Issue và Pull Request

Issue #19 – Bộ đếm đơn hàng trễ:
https://github.com/lunatran141/warehouse-robot-dss/issues/19
Trạng thái: Closed.

Issue #20 – Active Strategy không đồng nhất với KPI:
https://github.com/lunatran141/warehouse-robot-dss/issues/20
Trạng thái: Closed.

PR #21 – Sửa hai lỗi T12:
https://github.com/lunatran141/warehouse-robot-dss/pull/21
Trạng thái: Approved và Merged.

## 5. Giới hạn kiểm thử

Docker CLI không khả dụng trên máy kiểm thử. Minh chứng Docker được thu thập từ GitHub CI; kiểm thử E2E và Regression được thực hiện trên NetLogo 7.0.4 tại Windows.

Chờ Leader xác nhận phạm vi nghiệm thu Docker.

Kết quả Regression được lưu trong Retest/04-regression-results.txt, không có ảnh chụp riêng.

## 6. Biên bản kiểm thử

Xem tài liệu tổng hợp tại:
../../T12_test_report.md