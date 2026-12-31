# Worklog tuần 4 – Lưu Tuấn Thành (22110229)

Đề tài: Basic MLOps – Automated Model Retraining Pipeline with SageMaker Pipelines.

Kho mã nguồn: https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines

## Tuần 4 – Nhật ký công việc

Thời gian do sinh viên tự khai; ngày 31/12/2026 là ngày có minh chứng kiểm tra và commit tuần 4. Mốc commit không xác nhận số giờ làm việc.

| STT | Ngày thực hiện / đối chiếu | Công việc | Số giờ thực tế | Kết quả / minh chứng | Commit tuần 4 |
|---:|---|---|---:|---|---|
| 1 | 31/12/2026 | Rà soát preprocess.py, pipeline.py, kiểm tra nhiều CSV và trùng lặp | 1 | 3.315 bản ghi riêng biệt, tăng 42,8879%; tập test độc lập | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 2 | 31/12/2026 | Rà soát Lambda, điều kiện lọc và khai báo AI | 1 | Tài liệu rà soát kỹ thuật và mã kiểm tra cục bộ; không khẳng định đã triển khai lại Lambda | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1) |
| 3 | 31/12/2026 | Kiểm tra Version 1/2 từ CSV và evaluation.json của Model Registry | 0,5 | Hai model package Completed, PendingManualApproval; kiểm tra JSON từ S3 và 585 bản ghi test | [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 4 | 31/12/2026 | Đối chiếu MSE, RMSE, MAE, R² và thống nhất số liệu báo cáo | 1 | MSE giảm 6,818462 (1,1994%); RMSE giảm 0,6015%; MAE giảm 0,2846%; R² vẫn âm | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 5 | 31/12/2026 | Tổng hợp tài liệu kỹ thuật, minh chứng, cập nhật Worklog và chuẩn bị giải thích | 1 | Tài liệu và ảnh đã commit; Worklog đã commit, chưa xác nhận hoàn tất demo | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a), [e9003c4](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/e9003c48963ed1c72e283f08ced53e3143000f1e) |
| | | **Tổng giờ thực tế tuần 4** | **4,5** | | |

### Kết quả đối chiếu trên AWS

Kiểm tra ngày 31/12/2026, lúc 15:13:23 UTC (22:13:23 giờ Việt Nam), Region us-east-1. Các kiểm tra dữ liệu và tính nhất quán của chỉ số đều PASS. Condition: PASSED. Không tạo thêm AWS jobs hoặc thay đổi tài nguyên trong lần kiểm tra này.

MSE từ 568,481259 xuống 561,662797, giảm 1,20% khi làm tròn. Version 2 có RMSE 23,699426 và MAE 20,737226. R² là -0,001021, cho thấy chất lượng dự đoán vẫn hạn chế dù có cải thiện so với Version 1.

### Khai báo sử dụng AI

Sử dụng ChatGPT hỗ trợ rà soát mã nguồn, chuẩn bị script kiểm tra, giải thích chỉ số đánh giá, xây dựng hàm Lambda và soạn tài liệu, Worklog. Sinh viên thực hiện các lệnh kiểm tra trên AWS Learner Lab, đối chiếu kết quả và commit minh chứng. Phần kiểm tra cục bộ không thay thế kiểm thử tích hợp thực tế.

## Kế hoạch hoàn thiện tuần 4

- Đã tải evaluation.json của hai model package và đối chiếu chỉ số.
- Đối chiếu log CloudWatch của Phúc với execution ARN và thời gian UTC; phân biệt thời điểm sự kiện với thời điểm chụp ảnh.
- Kiểm tra trường hợp lỗi và Condition False; kiểm tra chi phí, Registry, sơ đồ và demo tối đa 10 phút.
- Đã commit Worklog và minh chứng kiểm tra AWS.
- Bổ sung các minh chứng còn lại trước giờ nộp; khai báo ChatGPT trong hệ thống nộp bài và kho mã nguồn.
