# Worklog – Lưu Tuấn Thành (22110229)

Đề tài: Basic MLOps – Automated Model Retraining Pipeline with SageMaker Pipelines.

Kho mã nguồn: https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines

## Tuần 3 (đối chiếu, theo số giờ sinh viên đã cung cấp)

| STT | Công việc | Số giờ thực tế đã khai | Minh chứng |
|---:|---|---:|---|
| 1 | Nghiên cứu phương pháp huấn luyện lại với dữ liệu tích lũy | 1 | [preprocess.py – ba82621](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ba826217f499af3497bf96bcfc46d27f8de9c081) |
| 2 | Cập nhật preprocess.py, kết hợp CSV và kiểm tra trùng lặp | 1 | [ba82621](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ba826217f499af3497bf96bcfc46d27f8de9c081) |
| 3 | Cập nhật pipeline.py, hỗ trợ S3 prefix và hai tài khoản AWS | 0,5 | [d627fe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/d627fe3068c9bbfd26c1258cd69fddbf7a8e362e) |
| 4 | Tham gia xây dựng hàm Lambda | 0,5 | [6164659 – Phúc đưa mã lên GitHub](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/61646595b9c47efa4ee14e2b097b1865b7e2a4dc) |
| 5 | Triển khai, kiểm thử pipeline độc lập trên Learner Lab của Thành | 1 | [Ảnh so sánh và Registry](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/model-comparison.png) |
| 6 | Kiểm tra Evaluation, Condition và Registry Version 2 | 1 | [Ảnh evaluation.json](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/evaluation-week3.png) |
| 7 | So sánh hai mô hình, tổng hợp minh chứng, commit và báo cáo | 1,5 | [a16c66c – Phúc đưa minh chứng so sánh lên GitHub](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a16c66cbc13e8f7a80be3e659e543858cab3d8bc) |
| | **Tổng** | **6,5** | |

Giờ tuần 3 là số giờ Thành đã tự khai. Mốc commit không xác nhận thời lượng. Thành kiểm tra lại mục Lambda để bảo đảm đúng phần thực sự tham gia.

## Tuần 4 – Nhật ký công việc

Thời gian do sinh viên tự khai; ngày 31/12/2026 là ngày có minh chứng kiểm tra và commit tuần 4. Mốc commit không xác nhận số giờ làm việc.

| STT | Ngày thực hiện / đối chiếu | Công việc | Số giờ thực tế | Kết quả / minh chứng | Commit tuần 4 |
|---:|---|---|---:|---|---|
| 1 | 31/12/2026 | Rà soát preprocess.py, pipeline.py, kiểm tra nhiều CSV và trùng lặp | 1 | 3.315 bản ghi riêng biệt, tăng 42,8879%; tập test độc lập | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 2 | 31/12/2026 | Rà soát Lambda, điều kiện lọc và khai báo AI | 1 | Tài liệu rà soát kỹ thuật và mã kiểm tra cục bộ; không khẳng định đã triển khai lại Lambda | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1) |
| 3 | 31/12/2026 | Kiểm tra Version 1/2 từ CSV và evaluation.json của Model Registry | 0,5 | Hai model package Completed, PendingManualApproval; kiểm tra JSON từ S3 và 585 bản ghi test | [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 4 | 31/12/2026 | Đối chiếu MSE, RMSE, MAE, R² và thống nhất số liệu báo cáo | 1 | MSE giảm 6,818462 (1,1994%); RMSE giảm 0,6015%; MAE giảm 0,2846%; R² vẫn âm | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 5 | 31/12/2026 | Tổng hợp tài liệu kỹ thuật, minh chứng, cập nhật Worklog và chuẩn bị giải thích | 1 | Tài liệu và ảnh đã commit; Worklog đang hoàn thiện, chưa xác nhận hoàn tất demo | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| | | **Tổng giờ thực tế tuần 4** | **4,5** | | |

### Kết quả đối chiếu trên AWS

Kiểm tra ngày 31/12/2026, lúc 15:13:23 UTC (22:13:23 giờ Việt Nam), Region us-east-1. Các kiểm tra dữ liệu và tính nhất quán của chỉ số đều PASS. Condition: PASSED. Không tạo thêm AWS jobs hoặc thay đổi tài nguyên trong lần kiểm tra này.

MSE từ 568,481259 xuống 561,662797, giảm 1,20% khi làm tròn. Version 2 có RMSE 23,699426 và MAE 20,737226. R² là -0,001021, cho thấy chất lượng dự đoán vẫn hạn chế dù có cải thiện so với Version 1.

### Khai báo sử dụng AI

Sử dụng ChatGPT hỗ trợ rà soát mã nguồn, chuẩn bị script kiểm tra, giải thích chỉ số đánh giá, xây dựng hàm Lambda và soạn tài liệu, Worklog.

## Kế hoạch hoàn thiện tuần 4

- Đã tải evaluation.json của hai model package và đối chiếu chỉ số.
- Đối chiếu log CloudWatch của Phúc với execution ARN và thời gian UTC; phân biệt thời điểm sự kiện với thời điểm chụp ảnh.
- Kiểm tra trường hợp lỗi và Condition False; kiểm tra chi phí, Registry, sơ đồ và demo tối đa 10 phút.
- Commit Worklog và các minh chứng còn lại trước giờ nộp; khai báo ChatGPT trong hệ thống nộp bài và kho mã nguồn.
