# 6. Bổ sung đặc trưng Product Tier và kiểm thử pipeline Advanced

**Tổng hợp:** Lưu Tuấn Thành – 22110229. **Triển khai AWS và cung cấp minh chứng:** Phạm Thiên Phúc – 21110075 (tài khoản AWS 177641718542, us-east-1), ngày 01/01/2027. Thành kiểm tra, sắp xếp mã nguồn/dữ liệu và minh chứng do Phúc cung cấp, ghi nhận từng bước trên GitHub; không tuyên bố đã chạy độc lập Advanced trên tài khoản Thành. ChatGPT hỗ trợ đối chiếu file, soạn nội dung và thao tác GitHub.

## Link commit mã nguồn, cấu hình và dữ liệu

| Bước | File | Commit chứa file | Nội dung |
|---|---|---|---|
| 1 | [`evaluation/advanced/test.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/aae63d79604b8eda6ee0cfe13c3ff753d40e805d/evaluation/advanced/test.csv) | [aae63d7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/aae63d79604b8eda6ee0cfe13c3ff753d40e805d) | Tập test Advanced (200 dòng) |
| 2 | [`scripts/advanced/preprocess_advanced.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/3069c63cfcc567c5c211653be1680ffef5d39ce3/scripts/advanced/preprocess_advanced.py) | [3069c63](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/3069c63cfcc567c5c211653be1680ffef5d39ce3) | Mã tiền xử lý Advanced |
| 3 | [`scripts/advanced/evaluate.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a8f30500b2863274d2f2d4f8ac11269721739eb9/scripts/advanced/evaluate.py) | [a8f3050](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a8f30500b2863274d2f2d4f8ac11269721739eb9) | Mã đánh giá Advanced |
| 4 | [`pipeline/pipeline-definition-advanced.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/0bf13d20b49e7744e11f6248fa791c2fb92f19a2/pipeline/pipeline-definition-advanced.json) | [0bf13d2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0bf13d20b49e7744e11f6248fa791c2fb92f19a2) | Định nghĩa pipeline |
| 5 | [`eventbridge/event-pattern.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/9490a4b18e201bd2cad8540a13e24d47bd7dcda0/eventbridge/event-pattern.json) | [9490a4b](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/9490a4b18e201bd2cad8540a13e24d47bd7dcda0) | Event Pattern theo cấu hình đã triển khai |
| 6 | [`lambda_function/Lambda_Function.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/05781c60211bfcc4c137ae77a8101433aef32fc7/lambda_function/Lambda_Function.py) | [05781c6](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/05781c60211bfcc4c137ae77a8101433aef32fc7) | Mã Lambda hiện hành (commit gốc của Phúc) |
| 7 | [`scripts/preprocess.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/4361bca87182f9051c50bc6e01e3a779e66a8150/scripts/preprocess.py) | [4361bca](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/4361bca87182f9051c50bc6e01e3a779e66a8150) | Mã Basic loại trừ Advanced (commit gốc của Phúc) |
| 8 | [`raw-data/advanced/data_v4.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5/raw-data/advanced/data_v4.csv) | [930fbe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5) | Dữ liệu V4 (800 dòng) |

Các commit của bước 1–5 và 8 chứa cả file mã nguồn/cấu hình/dữ liệu tương ứng và ảnh minh chứng. Riêng bước 6 và 7 dẫn commit mã nguồn gốc của Phúc, tách biệt với commit bổ sung ảnh của Thành. File Basic preprocess do Phúc cung cấp có cùng mã thực thi với phiên bản đang lưu trên repo (chỉ khác một dòng chú thích); không tạo thay đổi trùng lặp. Lambda và Event Pattern phiên bản cũ trong ZIP không được dùng để ghi đè cấu hình đã triển khai.

## Bước 1. Tải tập test Advanced lên S3

Theo minh chứng Phúc cung cấp, tập dữ liệu giả lập gồm 800 giao dịch dùng cho train/validation và 200 giao dịch test riêng, cùng có cột `Product Tier` (Standard hoặc Premium). Tập test đã được tải lên `evaluation/advanced/test.csv`. Kiểm tra CSV cung cấp xác nhận 800/200 ID riêng, không giao nhau.

**Commit mã nguồn/dữ liệu:** [aae63d7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/aae63d79604b8eda6ee0cfe13c3ff753d40e805d) – [`evaluation/advanced/test.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/aae63d79604b8eda6ee0cfe13c3ff753d40e805d/evaluation/advanced/test.csv).

**Commit minh chứng:** [aae63d7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/aae63d79604b8eda6ee0cfe13c3ff753d40e805d)

**File bổ sung:** [`evaluation/advanced/test.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/aae63d79604b8eda6ee0cfe13c3ff753d40e805d/evaluation/advanced/test.csv).

![Tải tập test Advanced lên S3](week4_01_s3_upload_advanced_test.png)

## Bước 2. Tải script tiền xử lý Advanced

Script `preprocess_advanced.py` thêm `Product Tier` vào `CATEGORICAL` để OneHotEncoder mã hóa phân khúc cùng các đặc trưng phân loại khác. Script đã được tải lên `scripts/advanced/`.

**Commit mã nguồn/dữ liệu:** [3069c63](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/3069c63cfcc567c5c211653be1680ffef5d39ce3) – [`scripts/advanced/preprocess_advanced.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/3069c63cfcc567c5c211653be1680ffef5d39ce3/scripts/advanced/preprocess_advanced.py).

**Commit minh chứng:** [3069c63](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/3069c63cfcc567c5c211653be1680ffef5d39ce3)

**File bổ sung:** [`scripts/advanced/preprocess_advanced.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/3069c63cfcc567c5c211653be1680ffef5d39ce3/scripts/advanced/preprocess_advanced.py).

![Tải script tiền xử lý Advanced](week4_02_s3_upload_advanced_preprocess.png)

## Bước 3. Kiểm tra các script Advanced trên S3

Ảnh S3 xác nhận `scripts/advanced/` có `preprocess_advanced.py` và `evaluate.py`. Hai script tương ứng chuẩn bị dữ liệu và tính các chỉ số trên tập test.

**Commit mã nguồn/dữ liệu:** [a8f3050](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a8f30500b2863274d2f2d4f8ac11269721739eb9) – [`scripts/advanced/evaluate.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a8f30500b2863274d2f2d4f8ac11269721739eb9/scripts/advanced/evaluate.py).

**Commit minh chứng:** [a8f3050](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a8f30500b2863274d2f2d4f8ac11269721739eb9)

**File bổ sung:** [`scripts/advanced/evaluate.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a8f30500b2863274d2f2d4f8ac11269721739eb9/scripts/advanced/evaluate.py).

![Kiểm tra các script Advanced trên S3](week4_03_s3_advanced_scripts.png)

## Bước 4. Tạo pipeline Advanced

Pipeline `AdvancedMLOpsPipeline` có trạng thái Active, đầu vào mặc định `s3://basic-mlops/raw-data/advanced/`. Định nghĩa JSON sử dụng `AdvancedMLOpsModelGroup` riêng và ngưỡng đăng ký RMSE ≤ 25 USD.

**Commit mã nguồn/dữ liệu:** [0bf13d2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0bf13d20b49e7744e11f6248fa791c2fb92f19a2) – [`pipeline/pipeline-definition-advanced.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/0bf13d20b49e7744e11f6248fa791c2fb92f19a2/pipeline/pipeline-definition-advanced.json).

**Commit minh chứng:** [0bf13d2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0bf13d20b49e7744e11f6248fa791c2fb92f19a2)

**File bổ sung:** [`pipeline/pipeline-definition-advanced.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/0bf13d20b49e7744e11f6248fa791c2fb92f19a2/pipeline/pipeline-definition-advanced.json).

![Tạo pipeline Advanced](week4_04_create_advanced_pipeline.png)

## Bước 5. Cập nhật Event Pattern

Rule `BasicMLOpsDataUploadRule` nhận sự kiện `Object Created` từ bucket `basic-mlops` với tiền tố `raw-data/` và `raw-data/advanced/`. Tiền tố thứ hai nằm trong tiền tố thứ nhất. File `eventbridge/event-pattern.json` được đối chiếu và chỉnh lại từ ZIP cho đúng cấu hình hiển thị trên ảnh, thay cho prefix cũ `dataset_advanced/raw/`.

**Commit mã nguồn/dữ liệu:** [9490a4b](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/9490a4b18e201bd2cad8540a13e24d47bd7dcda0) – [`eventbridge/event-pattern.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/9490a4b18e201bd2cad8540a13e24d47bd7dcda0/eventbridge/event-pattern.json).

**Commit minh chứng:** [9490a4b](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/9490a4b18e201bd2cad8540a13e24d47bd7dcda0)

**File bổ sung:** [`eventbridge/event-pattern.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/9490a4b18e201bd2cad8540a13e24d47bd7dcda0/eventbridge/event-pattern.json).

![Cập nhật Event Pattern](week4_05_update_eventbridge_pattern.png)

## Bước 6. Cập nhật Lambda định tuyến theo thư mục

Theo mã đã triển khai, Lambda kiểm tra `raw-data/advanced/` trước và gọi AdvancedMLOpsPipeline; các CSV còn lại trong `raw-data/` gọi BasicMLOpsPipeline. Giữ nguyên mã mới trên repo, không ghi đè bằng Lambda cũ trong ZIP. [Commit mã Lambda của Phúc](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/05781c60211bfcc4c137ae77a8101433aef32fc7).

**Commit mã nguồn/dữ liệu:** [05781c6](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/05781c60211bfcc4c137ae77a8101433aef32fc7) – [`lambda_function/Lambda_Function.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/05781c60211bfcc4c137ae77a8101433aef32fc7/lambda_function/Lambda_Function.py).

**Commit minh chứng:** [23c49c1](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/23c49c1e38ea006a0c0716d8e75f7567564d81bc)

![Cập nhật Lambda định tuyến theo thư mục](week4_06_deploy_lambda_pipeline_routing.png)

## Bước 7. Tách dữ liệu Basic và Advanced

Script Basic loại trừ thư mục con `advanced/` trước khi đọc CSV để không gộp V4 (20 cột) với V1–V3 (19 cột). Ảnh xác nhận đã tải `preprocess.py` lên `scripts/week3/` trên S3; trong repo mã tương ứng ở `scripts/preprocess.py`. Giữ bản hiện hành có cùng hành vi lọc. [Commit mã preprocess của Phúc](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/4361bca87182f9051c50bc6e01e3a779e66a8150).

**Commit mã nguồn/dữ liệu:** [4361bca](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/4361bca87182f9051c50bc6e01e3a779e66a8150) – [`scripts/preprocess.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/4361bca87182f9051c50bc6e01e3a779e66a8150/scripts/preprocess.py).

**Commit minh chứng:** [1ba0a92](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/1ba0a922ad462e6b5494e3e64c27b6403c3b9d48)

![Tách dữ liệu Basic và Advanced](week4_07_upload_basic_preprocess_update.png)

## Bước 8. Tải V4 để kiểm thử kích hoạt tự động

Sau khi pipeline, Lambda và EventBridge đã sẵn sàng, Phúc tải `data_v4.csv` gồm 800 giao dịch giả lập vào `raw-data/advanced/`. File được lưu đúng thư mục tương ứng trên GitHub.

**Commit mã nguồn/dữ liệu:** [930fbe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5) – [`raw-data/advanced/data_v4.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5/raw-data/advanced/data_v4.csv).

**Commit minh chứng:** [930fbe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5)

**File bổ sung:** [`raw-data/advanced/data_v4.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5/raw-data/advanced/data_v4.csv).

![Tải V4 để kiểm thử kích hoạt tự động](week4_08_s3_upload_advanced_v4.png)

## Bước 9. Xác nhận Lambda gọi đúng pipeline

Log CloudWatch sau khi tải V4 ghi ARN của AdvancedMLOpsPipeline, execution ID `fviys1l41oh1`. Đây là bằng chứng Lambda định tuyến đúng pipeline.

**Commit minh chứng:** [5b4618d](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/5b4618d39261e723b8bd598f5b3f11daf480feaa)

![Xác nhận Lambda gọi đúng pipeline](week4_09_cloudwatch_advanced_trigger.png)

## Bước 10. Kiểm tra kết quả lượt chạy Advanced

SageMaker CLI cho thấy cả Processing, Training, Evaluation, Condition và RegisterModel đều Succeeded. Condition có Outcome=True. Kết quả minh chứng bước đăng ký hoàn tất; ảnh này không xác nhận số version cụ thể trong registry.

**Commit minh chứng:** [18eae0a](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/18eae0aa21c57bfd1bc00c2070ce911dbb71ab35)

![Kiểm tra kết quả lượt chạy Advanced](week4_10_advanced_pipeline_succeeded.png)

## Bước 11. Đọc chỉ số đánh giá và đối chiếu baseline

Theo ảnh `evaluation.json`, trên 200 giao dịch giả lập, Advanced đạt RMSE 14,790388 USD, MAE 11,956564 USD, MSE 218,755583 USD², R² 0,526034. Baseline RMSE là 21,570504 USD; mức giảm RMSE khoảng 31,4%. V3 có RMSE 23,795416 USD trên 585 giao dịch gốc, chỉ dùng làm tham khảo do khác tập test.

**Commit minh chứng:** [76c69e2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/76c69e28dfe699897d6990416487c0d094e10d1a)

![Đọc chỉ số đánh giá và đối chiếu baseline](week4_11_v3_advanced_metrics_reference.png)

## Kết luận

Product Tier bổ sung thông tin phân khúc cho mô hình. Trong V4 giả lập, áo thun Standard có số tiền mua 12–67 USD, còn Premium 25–94 USD; hai khoảng vẫn chồng lấn. Advanced dự đoán tốt hơn baseline trên cùng tập test giả lập. Không dùng V3 để tính mức cải thiện trực tiếp vì hai lượt dùng tập test khác nhau. Muốn đo đóng góp riêng của Product Tier, cần so hai mô hình chỉ khác việc sử dụng cột này trên cùng dữ liệu train/validation/test.

**Lưu ý:** Không cộng giờ thực hiện AWS của Phúc vào Worklog của Thành. Thời gian cá nhân cho phần tổng hợp bổ sung này cần được Thành tự ghi theo thời gian thực tế.
