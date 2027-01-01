# Worklog cá nhân – Phạm Thiên Phúc (21110075)

**Đề tài:** Basic MLOps – Automated Model Retraining Pipeline with SageMaker Pipelines

**Kho mã nguồn:** [Basic MLOps trên GitHub](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines)

> Tuần 3 giữ số giờ đã ghi nhận trong báo cáo tuần. Tuần 1, 2 và 4 là giờ phân bổ tham khảo. Ngày hoặc khoảng ngày dùng để đối chiếu theo giai đoạn và minh chứng, không xác nhận thời điểm của từng thao tác.

## Tuần 1 (10–17/12/2026) – Thiết kế và thiết lập AWS

| STT | Ngày/khoảng đối chiếu | Công việc thực hiện | Giờ | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | Tuần 1 | Tìm hiểu các dịch vụ AWS dùng trong dự án | 2,5 | S3, EventBridge, Lambda và SageMaker Pipelines. |
| 2 | Tuần 1 | Vẽ sơ đồ kiến trúc và lập kế hoạch thực hiện trong 4 tuần | 2 | [Sơ đồ kiến trúc](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/58116f9c2b0ce62f33966c870342b81d8dc84e3d) · [Kế hoạch 4 tuần](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/b88ecf62d9fe4b5a7ecbc488e393c76f84a68f01) |
| 3 | Tuần 1 | Khởi tạo S3 Bucket, gắn Tags và kiểm tra IAM LabRole | 1,5 | [Minh chứng S3, Tags và IAM](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/5e55d3a4e81f9971a66b7d3cb749e52ae562b1fd) |
| 4 | Tuần 1 | Tổng hợp minh chứng, commit và viết báo cáo | 1 | [Thư mục tuần 1](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week1) |
| | | **Tổng tuần** | **7** | |

## Tuần 2 (17–18/12/2026) – Triển khai pipeline Basic

| STT | Ngày/khoảng đối chiếu | Công việc thực hiện | Giờ | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 17–18/12/2026 | Tải dữ liệu huấn luyện, dữ liệu kiểm thử và script lên S3 | 1 | [Minh chứng tuần 2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week2) |
| 2 | 17–18/12/2026 | Cấu hình và kiểm thử Processing, Training và Evaluation | 3 | [Minh chứng các job tuần 2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week2) |
| 3 | 18/12/2026 | Thiết lập ngưỡng RMSE ≤ 25 USD, chạy pipeline V1 và xác nhận đăng ký mô hình | 1,5 | Execution `epfe3kss7neq`. [Minh chứng pipeline và Registry tuần 2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week2) |
| 4 | 18/12/2026 | Tổng hợp minh chứng, commit và viết báo cáo | 1,5 | [Thư mục tuần 2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week2) |
| | | **Tổng tuần** | **7** | |

## Tuần 3 (19–25/12/2026) – Tự động hóa huấn luyện lại

| STT | Ngày/khoảng đối chiếu | Công việc thực hiện | Giờ | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 19–25/12/2026 | Cập nhật mã nguồn và SageMaker Pipeline | 0,5 | [Cập nhật preprocess trên S3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a7096ab32d41f7c1e33e1467b3e6d42fefc85583) · [Định nghĩa pipeline của nhóm](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/d627fe3068c9bbfd26c1258cd69fddbf7a8e362e) |
| 2 | 19–25/12/2026 | Cấu hình Lambda, S3, EventBridge và xử lý lỗi quyền truy cập | 3 | [Lambda](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/cfe95edef2c9af93c5915ee36e5c022390ff48d1) · [S3 EventBridge](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/f6856187a28e6fae506d9cd61ed5cc77da46054e) · [Kiểm tra rule và quyền](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/fc1a33e9937789be9af7a15dddf933aabca658de) |
| 3 | 25/12/2026 | Kiểm thử tự động huấn luyện lại và giám sát bằng CloudWatch | 0,5 | Execution `xb9wsjji6jds`. [Lượt chạy tự động](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0c860bfb438d188ada8720094a48ffc0de17e5ad) · [Log CloudWatch](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/395dd7e6d823388c699c5f3101d31ce3efedd389) |
| 4 | 25/12/2026 | Tổng hợp minh chứng, commit và viết báo cáo | 2,5 | [Đăng ký Version 2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/934dd6d757a3081dea79b08f4a496b3e2ed225e9) · [Thư mục tuần 3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week3) |
| | | **Tổng tuần** | **6,5** | |

## Tuần 4 – Kiểm thử và hoàn thiện nhánh Basic

| STT | Ngày/khoảng đối chiếu | Công việc thực hiện | Giờ | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 31/12/2026–01/01/2027 | Cập nhật bộ lọc theo tiền tố, kiểm thử tự động với `data_v3.csv` và đối chiếu ARN trên CloudWatch | 1 | Execution `7iaqpdufs8ht`. Lambda và SageMaker ghi cùng ARN; năm bước hoàn tất. |
| 2 | 01/01/2027 | Kiểm thử Condition False và xử lý tệp `data_missing_age.csv` (thiếu cột `Age`) | 0,5 | Execution `e2zdiiyh89sg` bỏ qua RegisterModel. Execution `5h7pci578wz3` dừng tại Processing khi thiếu cột bắt buộc. |
| 3 | Tuần 4 | Kiểm tra Model Registry, thống kê thời gian thực thi, tài nguyên và chi phí | 1 | Ảnh Registry, bảng thời gian V1–V3, cấu hình job V3 và ảnh chi phí AWS. |
| 4 | Tuần 4 | Tổng hợp minh chứng và hoàn thiện báo cáo | 3 | Bộ ảnh kiểm thử và báo cáo tổng hợp Basic–Advanced. |
| 5 | Tuần 4 | Chuẩn bị kịch bản, dữ liệu và lệnh cho video demo | 1,5 | Kịch bản, CSV demo và lệnh CloudShell. Chưa tính thời gian quay. |
| 6 | Tuần 4 | Triển khai thêm nhánh Advanced và tách dữ liệu của Basic | 2 | Định tuyến theo tiền tố; Basic bỏ qua thư mục con `advanced/`. |
| | | **Tổng tuần** | **9** | |

## Tổng hợp thời gian cá nhân

| Tuần | Giờ | Ghi nhận |
|---|---:|---|
| Tuần 1 | 7 | Phân bổ tham khảo |
| Tuần 2 | 7 | Phân bổ tham khảo |
| Tuần 3 | 6,5 | Đã ghi trong báo cáo tuần |
| Tuần 4 | 9 | Phân bổ tham khảo |
| **Tổng cả 4 tuần** | **29,5** | **6,5 giờ đã ghi nhận và 23 giờ tham khảo** |


