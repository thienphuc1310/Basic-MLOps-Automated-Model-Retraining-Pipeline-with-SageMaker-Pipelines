# 6. Bổ sung đặc trưng Product Tier và kiểm thử pipeline Advanced

**Tổng hợp:** Lưu Tuấn Thành – 22110229. **Triển khai AWS và cung cấp minh chứng:** Phạm Thiên Phúc – 21110075 (tài khoản AWS 177641718542, us-east-1), ngày 01/01/2027. Thành kiểm tra, sắp xếp mã nguồn/dữ liệu và minh chứng do Phúc cung cấp, ghi nhận từng bước trên GitHub; không tuyên bố đã chạy độc lập Advanced trên tài khoản Thành. ChatGPT hỗ trợ đối chiếu file, soạn nội dung và thao tác GitHub.

## Bước 1. Tải tập test Advanced lên S3

Theo minh chứng Phúc cung cấp, tập dữ liệu giả lập gồm 800 giao dịch dùng cho train/validation và 200 giao dịch test riêng, cùng có cột `Product Tier` (Standard hoặc Premium). Tập test đã được tải lên `evaluation/advanced/test.csv`. Kiểm tra CSV cung cấp xác nhận 800/200 ID riêng, không giao nhau.

**Commit minh chứng:** [c954e46](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/c954e46b9ab527256d6b9997887157c4e7f97d5a)

**File bổ sung:** [`evaluation/advanced/test.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/c954e46b9ab527256d6b9997887157c4e7f97d5a/evaluation/advanced/test.csv).

![Tải tập test Advanced lên S3](week4_01_s3_upload_advanced_test.png)

## Bước 2. Tải script tiền xử lý Advanced

Script `preprocess_advanced.py` thêm `Product Tier` vào `CATEGORICAL` để OneHotEncoder mã hóa phân khúc cùng các đặc trưng phân loại khác. Script đã được tải lên `scripts/advanced/`.

**Commit minh chứng:** [8d4f0e0](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/8d4f0e024a8249aab7153d70be44347aa030b1d3)

**File bổ sung:** [`scripts/advanced/preprocess_advanced.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/8d4f0e024a8249aab7153d70be44347aa030b1d3/scripts/advanced/preprocess_advanced.py).

![Tải script tiền xử lý Advanced](week4_02_s3_upload_advanced_preprocess.png)

## Bước 3. Kiểm tra các script Advanced trên S3

Ảnh S3 xác nhận `scripts/advanced/` có `preprocess_advanced.py` và `evaluate.py`. Hai script tương ứng chuẩn bị dữ liệu và tính các chỉ số trên tập test.

**Commit minh chứng:** [0233cba](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0233cbafabe604aff84880fe1fc03dfb97e27fba)

**File bổ sung:** [`scripts/advanced/evaluate.py`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/0233cbafabe604aff84880fe1fc03dfb97e27fba/scripts/advanced/evaluate.py).

![Kiểm tra các script Advanced trên S3](week4_03_s3_advanced_scripts.png)

## Bước 4. Tạo pipeline Advanced

Pipeline `AdvancedMLOpsPipeline` có trạng thái Active, đầu vào mặc định `s3://basic-mlops/raw-data/advanced/`. Định nghĩa JSON sử dụng `AdvancedMLOpsModelGroup` riêng và ngưỡng đăng ký RMSE ≤ 25 USD.

**Commit minh chứng:** [5a9b86d](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/5a9b86d2b4d85d3de281a131717b6c15b4e76d3e)

**File bổ sung:** [`pipeline/pipeline-definition-advanced.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/5a9b86d2b4d85d3de281a131717b6c15b4e76d3e/pipeline/pipeline-definition-advanced.json).

![Tạo pipeline Advanced](week4_04_create_advanced_pipeline.png)

## Bước 5. Cập nhật Event Pattern

Rule `BasicMLOpsDataUploadRule` nhận sự kiện `Object Created` từ bucket `basic-mlops` với tiền tố `raw-data/` và `raw-data/advanced/`. Tiền tố thứ hai nằm trong tiền tố thứ nhất. File `eventbridge/event-pattern.json` được đối chiếu và chỉnh lại từ ZIP cho đúng cấu hình hiển thị trên ảnh, thay cho prefix cũ `dataset_advanced/raw/`.

**Commit minh chứng:** [ce419f7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ce419f73f01a6918ae59aa302ead4968893a0add)

**File bổ sung:** [`eventbridge/event-pattern.json`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/ce419f73f01a6918ae59aa302ead4968893a0add/eventbridge/event-pattern.json).

![Cập nhật Event Pattern](week4_05_update_eventbridge_pattern.png)

## Bước 6. Cập nhật Lambda định tuyến theo thư mục

Theo mã đã triển khai, Lambda kiểm tra `raw-data/advanced/` trước và gọi AdvancedMLOpsPipeline; các CSV còn lại trong `raw-data/` gọi BasicMLOpsPipeline. Giữ nguyên mã mới trên repo, không ghi đè bằng Lambda cũ trong ZIP. [Commit mã Lambda của Phúc](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/05781c60211bfcc4c137ae77a8101433aef32fc7).

**Commit minh chứng:** [d173bad](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/d173bad126ee2cd5275b7cd942bf67896dbdfe2d)

![Cập nhật Lambda định tuyến theo thư mục](week4_06_deploy_lambda_pipeline_routing.png)

## Bước 7. Tách dữ liệu Basic và Advanced

Script Basic loại trừ thư mục con `advanced/` trước khi đọc CSV để không gộp V4 (20 cột) với V1–V3 (19 cột). Ảnh xác nhận đã tải `preprocess.py` lên `scripts/week3/` trên S3; trong repo mã tương ứng ở `scripts/preprocess.py`. Giữ bản hiện hành có cùng hành vi lọc. [Commit mã preprocess của Phúc](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/4361bca87182f9051c50bc6e01e3a779e66a8150).

**Commit minh chứng:** [cedb5e6](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/cedb5e698a5f0d6671ba07eafd90be090d387206)

![Tách dữ liệu Basic và Advanced](week4_07_upload_basic_preprocess_update.png)

## Bước 8. Tải V4 để kiểm thử kích hoạt tự động

Sau khi pipeline, Lambda và EventBridge đã sẵn sàng, Phúc tải `data_v4.csv` gồm 800 giao dịch giả lập vào `raw-data/advanced/`. File được lưu đúng thư mục tương ứng trên GitHub.

**Commit minh chứng:** [33a78cb](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/33a78cb6d377e823e857ec90b0985cb6b4743ef1)

**File bổ sung:** [`raw-data/advanced/data_v4.csv`](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/33a78cb6d377e823e857ec90b0985cb6b4743ef1/raw-data/advanced/data_v4.csv).

![Tải V4 để kiểm thử kích hoạt tự động](week4_08_s3_upload_advanced_v4.png)

## Bước 9. Xác nhận Lambda gọi đúng pipeline

Log CloudWatch sau khi tải V4 ghi ARN của AdvancedMLOpsPipeline, execution ID `fviys1l41oh1`. Đây là bằng chứng Lambda định tuyến đúng pipeline.

**Commit minh chứng:** [dcb2cfa](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/dcb2cfae935a3662933df4fe76f6443401842bd2)

![Xác nhận Lambda gọi đúng pipeline](week4_09_cloudwatch_advanced_trigger.png)

## Bước 10. Kiểm tra kết quả lượt chạy Advanced

SageMaker CLI cho thấy cả Processing, Training, Evaluation, Condition và RegisterModel đều Succeeded. Condition có Outcome=True. Kết quả minh chứng bước đăng ký hoàn tất; ảnh này không xác nhận số version cụ thể trong registry.

**Commit minh chứng:** [09c9f7b](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/09c9f7b5adff13822809d555235cf6a06982398f)

![Kiểm tra kết quả lượt chạy Advanced](week4_10_advanced_pipeline_succeeded.png)

## Bước 11. Đọc chỉ số đánh giá và đối chiếu baseline

Theo ảnh `evaluation.json`, trên 200 giao dịch giả lập, Advanced đạt RMSE 14,790388 USD, MAE 11,956564 USD, MSE 218,755583 USD², R² 0,526034. Baseline RMSE là 21,570504 USD; mức giảm RMSE khoảng 31,4%. V3 có RMSE 23,795416 USD trên 585 giao dịch gốc, chỉ dùng làm tham khảo do khác tập test.

**Commit minh chứng:** [25bd9e9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/25bd9e9ebecdf33cc15e35c04f5b8623c9c6ce51)

![Đọc chỉ số đánh giá và đối chiếu baseline](week4_11_v3_advanced_metrics_reference.png)

## Kết luận

Product Tier bổ sung thông tin phân khúc cho mô hình. Trong V4 giả lập, áo thun Standard có số tiền mua 12–67 USD, còn Premium 25–94 USD; hai khoảng vẫn chồng lấn. Advanced dự đoán tốt hơn baseline trên cùng tập test giả lập. Không dùng V3 để tính mức cải thiện trực tiếp vì hai lượt dùng tập test khác nhau. Muốn đo đóng góp riêng của Product Tier, cần so hai mô hình chỉ khác việc sử dụng cột này trên cùng dữ liệu train/validation/test.

**Lưu ý:** Không cộng giờ thực hiện AWS của Phúc vào Worklog của Thành. Thời gian cá nhân cho phần tổng hợp bổ sung này cần được Thành tự ghi theo thời gian thực tế.
