# T09 – Kiểm thử tự động phần giải thích khuyến nghị

## 1. Cách chạy

Chạy các lệnh từ thư mục gốc repository.

Yêu cầu:
- Python 3.11 trở lên.
- Docker Desktop/Engine đang hoạt động.
- Đã build image NetLogo của dự án.
- Không cần cài thêm thư viện Python.

```powershell
docker compose build
python scripts/run-t09-tests.py
$LASTEXITCODE
```

Kết quả mong đợi:
- 18/18 bài kiểm thử T09 đạt.
- Kiểm tra nội dung giải thích trên kịch bản Peak đạt.
- `decision-engine-smoke` đạt.
- Mã thoát cuối cùng bằng `0`.

CSV và log được lưu trong `experiments/results/t09/`.
Thư mục kết quả này đã được Git bỏ qua, không cần đưa vào commit.

## 2. Phạm vi kiểm thử

File `tests/t09/experiments.xml` chứa hai experiment.

### t09-unit

Có 18 lượt chạy tương ứng TC01–TC16 trong
`docs/T09_test_case.md`; riêng TC09 có ba trường hợp.

Các nội dung kiểm tra:
- Thiếu hoặc sai dữ liệu đầu vào.
- Tên chiến lược, bối cảnh, mục tiêu và hai lý do định lượng.
- Chiều bất lợi và đơn vị của các đánh đổi.
- Chênh lệch On-time được diễn giải bằng điểm phần trăm.
- Các trường hợp chênh lệch điểm bằng 0, 0.049 và 0.05.
- Đánh đổi định tính khi không thua KPI nào.
- Chỉ có một chiến lược để đánh giá.
- Danh sách đánh đổi sai cấu trúc hoặc tên KPI không hợp lệ.
- Đánh đổi có giá trị nhỏ.
- Không thay đổi dữ liệu nguồn, KPI, trọng số, xếp hạng
  hoặc chuỗi số ngẫu nhiên.
- Gọi lại không cộng dồn văn bản cũ.

### t09-content-smoke

Chạy luồng so sánh thực tế với:
- Kịch bản: Peak.
- Mục tiêu: Balanced.
- Seed: 1.

Kiểm tra:
- Chiến lược đề xuất xuất hiện trong lời giải thích.
- Có tên hai KPI đóng góp lớn nhất.
- Giữ chuỗi so sánh định lượng do T08 cung cấp.
- Có bối cảnh và mục tiêu.
- Có cảnh báo đánh đổi.
- Có cảnh báo sát điểm khi cần.
- Có câu nhắc người quản lý quyết định cuối cùng.

### decision-engine-smoke

Script Python còn chạy experiment có sẵn trong
`experiments/experiments.xml`.

Kiểm tra:
- Có ba kết quả so sánh.
- Có ba kết quả chuẩn hóa.
- Có ba dòng xếp hạng.
- Gói `decision-summary-data` có chín phần tử.
- Có chiến lược đề xuất.
- `model-status = "Done"`.
- `is-comparing? = false`.

## 3. Cách phát hiện test thất bại

Các điều kiện kiểm thử NetLogo dùng `error` khi sai,
thay vì chỉ in `show false`.

Do lỗi runtime trong BehaviorSpace không phải lúc nào cũng
làm tiến trình trả mã khác 0, script Python kiểm tra thêm:
- CSV có đúng 18 dòng kết quả của bộ test riêng.
- Có đủ 18 dấu hoàn thành riêng biệt.
- Nội dung giải thích và cảnh báo đáp ứng các điều kiện.
- Kết quả experiment có đúng cấu trúc và trạng thái kết thúc.

Lệnh trả mã lỗi `1` nếu:
- Assertion không đạt.
- CSV thiếu, rỗng hoặc chỉ có kết quả một phần.
- Thiếu dấu hoàn thành của bài test.
- Dữ liệu kết quả sai cấu trúc.
- Tiến trình NetLogo/Docker thất bại.
- Quá thời gian chờ.

Trước mỗi experiment, script xóa riêng CSV kết quả cũ
do chính nó tạo ra. Kết quả thành công cũ không được dùng
để làm một lượt chạy mới bị lỗi báo đạt.

## 4. Tích hợp GitHub Actions

File `.github/workflows/ci.yml` giữ smoke test Docker hiện có
và bổ sung:
- Thiết lập Python 3.11.
- Chạy `python scripts/run-t09-tests.py`.
- Lưu CSV/log trong `experiments/results/t09/`
  dưới dạng artifact, kể cả khi test thất bại.

CI sẽ báo lỗi nếu lệnh kiểm thử trả mã khác 0.

Kết quả GitHub Actions cần được xác nhận riêng sau khi
push nhánh và tạo PR; kết quả local không thay thế
kết quả CI trên GitHub.

## 5. Kết quả xác minh – 29/11/2026

### NetLogo headless trên máy

Đã chạy bằng NetLogo 7.0.4 và Java 17:
- 18/18 bài kiểm thử riêng đạt.
- Kiểm tra nội dung khuyến nghị thực tế đạt.
- `decision-engine-smoke` đạt.
- Mã thoát cuối bằng `0`.

### Kiểm tra khả năng phát hiện lỗi

Trên một bản sao tạm, cố ý xóa cụm `người quản lý`
khỏi module giải thích.

Kết quả:
- Bộ test phát hiện không đạt.
- Script trả mã lỗi `1`.
- Không báo thành công khi BehaviorSpace chỉ tạo
  kết quả chưa hoàn chỉnh.

Không sửa code sản phẩm để thực hiện phép thử lỗi này.

### Docker

Đã build image và chạy:

```powershell
python scripts/run-t09-tests.py
```

Kết quả thực tế:

```text
PASS T09 unit assertions: 18/18
PASS T09 real recommendation content (Peak, Balanced, seed 1)
PASS decision-engine-smoke: 3 strategies, 9 summary fields, Done
ALL T09 TESTS PASSED.
```

`$LASTEXITCODE = 0`.

### GitHub Actions

Chờ xác nhận sau khi push nhánh
`test/T09-recommendation-tests` và tạo PR.

## 6. Chạy không dùng Docker — tùy chọn

Máy cần có Java 17 và NetLogo 7.0.4.
Điều chỉnh đường dẫn nếu cài ở vị trí khác.

```powershell
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-17'
python scripts/run-t09-tests.py --engine native --netlogo-home 'C:\Program Files\NetLogo 7.0.4'
```

Lệnh này chạy cùng bộ test bằng NetLogo trên máy.
Kết quả chạy native được phân biệt với kiểm tra Docker
và CI GitHub.