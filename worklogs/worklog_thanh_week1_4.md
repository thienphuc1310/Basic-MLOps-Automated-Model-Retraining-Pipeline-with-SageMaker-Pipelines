# Worklog cá nhân – Lưu Tuấn Thành (22110229)

Đề tài: Basic MLOps – Automated Model Retraining Pipeline with SageMaker Pipelines.


## Tuần 1 (10–17/12/2026) – Nghiên cứu và thiết lập nền tảng

| STT | Ngày/khoảng thực hiện | Công việc thực hiện | Giờ phân bổ tham khảo | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 10–17/12/2026 | Nghiên cứu SageMaker Pipelines, S3, EventBridge, Lambda; xác định yêu cầu và lập kế hoạch | 1,5 | README tuần 1: [546ef8fd](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/546ef8fdcf56f36cd268e8e029860508e1e83a5b) |
| 2 | 10–17/12/2026 | Thiết kế sơ đồ kiến trúc MLOps, xác định luồng xử lý và huấn luyện lại | 1,5 | Sơ đồ Draw.io và PNG: [7e164281](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/7e16428167b2f7057e0002a6b302d33e9e492492) (commit minh chứng ngày 17/12) |
| 3 | 10–17/12/2026 | Khảo sát IAM LabRole, VPC, SageMaker, Lambda và EventBridge; tạo S3, thư mục và gắn tags | 2,5 | Báo cáo tuần 1; [thư mục ảnh tuần 1 của nhóm](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/main/week1) (minh chứng nhóm: [5e55d3a](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/5e55d3a4e81f9971a66b7d3cb749e52ae562b1fd), upload 18/12) |
| 4 | 10–17/12/2026 | Chuẩn bị dữ liệu, xác định train/validation/test và các chỉ số đánh giá | 1 | Báo cáo tuần 1; dữ liệu được lưu vào repo trong tuần 2: [5277bee3](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/5277bee3b590367b48b89e50f4fb5ea882c740fb) |
| 5 | 17/12/2026 | Tạo repo, README, cấu trúc thư mục; kiểm tra chi phí, tổng hợp minh chứng và báo cáo tuần 1 | 1,5 | [39bedf8e](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/39bedf8e67867636d0acfa5111a1ca535c1a2311), [546ef8fd](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/546ef8fdcf56f36cd268e8e029860508e1e83a5b), [c8681486](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/c868148630f5947a61e20e102a6f57ce8cba8966), [4cc529d1](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/4cc529d1fa89cd49b141ada56a94ae116515f60d) |
| | | **Tổng tuần 1** | **8** |  |

## Tuần 2 (17–18/12/2026) – Xây dựng SageMaker Pipeline

| STT | Ngày thực hiện/đối chiếu | Công việc thực hiện | Số giờ thực tế | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 17/12/2026 | Kiểm tra môi trường AWS, S3, LabRole và chuẩn bị dữ liệu | 1 | [c1f8004a](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/c1f8004a740ce819d019c77b67e5603cec635390), [5277bee3](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/5277bee3b590367b48b89e50f4fb5ea882c740fb) |
| 2 | 17/12/2026 | Viết mã tiền xử lý và triển khai Processing Job | 2 | [621fd96c](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/621fd96cfc10f3e4251121f52d990bcab1108a0f), [cf781b7f](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/cf781b7f43e6a50d165bdf4f18cd89d061689a87) |
| 3 | 18/12/2026 | Triển khai Training Job XGBoost trên ml.m5.large | 1,5 | [67dbd81a](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/67dbd81aeef014b5533ba1f870d77d42389d4fab), [cf781b7f](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/cf781b7f43e6a50d165bdf4f18cd89d061689a87) |
| 4 | 18/12/2026 | Triển khai Evaluation và kiểm tra các chỉ số đánh giá | 1,5 | [9d38d8e9](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/9d38d8e915ffe393e0002c53de1ca723473f1e1b), [cf781b7f](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/cf781b7f43e6a50d165bdf4f18cd89d061689a87) |
| 5 | 18/12/2026 | Xây dựng Condition, RegisterModel và tích hợp Pipeline 5 bước | 2 | [d0e92483](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/d0e924839c96c3588c46b6404a243fae4b4431f7), [36a4299c](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/36a4299c15de9bdf6ccb2ca1cd6cdb5ebf198fec) |
| 6 | 18/12/2026 | Kiểm tra Model Registry Version 1, chi phí và tài nguyên | 1 | [36a4299c](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/36a4299c15de9bdf6ccb2ca1cd6cdb5ebf198fec), [ff3a8616](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/ff3a8616f46baa380a72b518b124836eb5042384) |
| 7 | 18/12/2026 | Cập nhật GitHub, tổng hợp minh chứng và hoàn thiện báo cáo tuần 2 | 1 | [5277bee3](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/commit/5277bee3b590367b48b89e50f4fb5ea882c740fb), [ảnh tuần 2 trong repo cá nhân](https://github.com/Thanh-ltt/basic-mlops-sagemaker-pipeline/tree/main/screenshots/week2) |
| | | **Tổng tuần 2** | **10** | |

## Tuần 3 (19–25/12/2026) – Huấn luyện lại với dữ liệu tích lũy

| STT | Ngày/khoảng thực hiện | Công việc thực hiện | Số giờ thực tế | Kết quả / minh chứng và commit |
|---:|---|---|---:|---|
| 1 | 19–24/12/2026 | Nghiên cứu phương pháp huấn luyện lại với dữ liệu tích lũy | 1 | [ba82621](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ba826217f499af3497bf96bcfc46d27f8de9c081) |
| 2 | 24/12/2026 | Cập nhật preprocess.py, kết hợp CSV và kiểm tra trùng lặp | 1 | [ba82621](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ba826217f499af3497bf96bcfc46d27f8de9c081) |
| 3 | 24/12/2026 | Cập nhật pipeline.py, hỗ trợ thư mục S3 và hai tài khoản AWS | 0,5 | [d627fe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/d627fe3068c9bbfd26c1258cd69fddbf7a8e362e) |
| 4 | 24–25/12/2026 | Tham gia xây dựng hàm Lambda hỗ trợ kích hoạt Pipeline | 0,5 | [6164659](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/61646595b9c47efa4ee14e2b097b1865b7e2a4dc) (Phúc commit mã nguồn nhóm) |
| 5 | 24/12/2026 | Triển khai và kiểm thử độc lập SageMaker Pipeline trên Learner Lab của Thành | 1 | [Minh chứng kết quả](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/model-comparison.png) |
| 6 | 24/12/2026 | Kiểm tra Evaluation, Condition và Model Registry Version 2 | 1 | [Ảnh evaluation.json](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/evaluation-week3.png) |
| 7 | 24–25/12/2026 | So sánh hai mô hình, tổng hợp minh chứng, commit và viết báo cáo | 1,5 | [a16c66c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a16c66cbc13e8f7a80be3e659e543858cab3d8bc) (Phúc commit minh chứng nhóm) |
| | | **Tổng tuần 3** | **6,5** | |


## Tuần 4 (26–31/12/2026; bổ sung ngày 01/01/2027) – Rà soát, xác minh và hoàn thiện tài liệu


| STT | Ngày thực hiện / đối chiếu | Công việc | Số giờ thực tế | Kết quả / minh chứng | Commit tuần 4 |
|---:|---|---|---:|---|---|
| 1 | 31/12/2026 | Rà soát preprocess.py, pipeline.py, kiểm tra nhiều CSV và trùng lặp | 1 | 3.315 bản ghi riêng biệt, tăng 42,8879%; tập test độc lập | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 2 | 31/12/2026 | Rà soát Lambda, điều kiện lọc và khai báo AI | 1 | Tài liệu rà soát kỹ thuật và mã kiểm tra cục bộ; không khẳng định đã triển khai lại Lambda | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1) |
| 3 | 31/12/2026 | Kiểm tra Version 1/2 từ CSV và evaluation.json của Model Registry | 0,5 | Hai model package Completed, PendingManualApproval; kiểm tra JSON từ S3 và 585 bản ghi test | [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 4 | 31/12/2026 | Đối chiếu MSE, RMSE, MAE, R² và thống nhất số liệu báo cáo | 1 | MSE giảm 6,818462 (1,1994%); RMSE giảm 0,6015%; MAE giảm 0,2846%; R² vẫn âm | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a) |
| 5 | 31/12/2026 | Tổng hợp tài liệu kỹ thuật, minh chứng, cập nhật Worklog và chuẩn bị giải thích | 1 | Tài liệu và ảnh đã commit; Worklog đã commit, chưa xác nhận hoàn tất demo | [08256c9](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/08256c9580d313b2202c3c83c88263594de4f7f1), [210c56c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/210c56cfc81c4e0ace811996ad4a1d4ef73c712a), [e9003c4](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/e9003c48963ed1c72e283f08ced53e3143000f1e), [1f309f4](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/1f309f4e7ade8e8201e5b5c7019c15d2d3b3fa64) |
| | | **Tổng giờ thực tế phần rà soát ban đầu** | **4,5** | | |

### Kết quả đối chiếu trên AWS

Kiểm tra ngày 31/12/2026, lúc 15:13:23 UTC (22:13:23 giờ Việt Nam), Region us-east-1. Các kiểm tra dữ liệu và tính nhất quán của chỉ số đều PASS. Condition: PASSED. Không tạo thêm AWS jobs hoặc thay đổi tài nguyên trong lần kiểm tra này.

MSE từ 568,481259 xuống 561,662797, giảm 1,20% khi làm tròn. Version 2 có RMSE 23,699426 và MAE 20,737226. R² là -0,001021, cho thấy chất lượng dự đoán vẫn hạn chế dù có cải thiện so với Version 1.

### Bổ sung Advanced – ngày 01/01/2027 (sau khoảng tuần 4 ban đầu)

Phần triển khai và kiểm thử AWS Advanced do Phạm Thiên Phúc thực hiện trên tài khoản 177641718542. Lưu Tuấn Thành rà soát, đối chiếu mã nguồn/dữ liệu và minh chứng nhóm, tổng hợp báo cáo và liên kết repo với hỗ trợ ChatGPT. Không tính thời gian Phúc chạy AWS hoặc thời gian AI tự động thao tác vào số giờ cá nhân. Các giờ dự kiến dưới đây khớp với báo cáo Thành đã gửi Phúc; chưa được xác nhận là số giờ thực tế.

| STT | Ngày thực hiện / đối chiếu | Công việc | Giờ dự kiến theo báo cáo | Số giờ thực tế | Kết quả / minh chứng | Commit |
|---:|---|---|---:|---|---|---|
| 6 | 01/01/2027 | Nghiên cứu và rà soát phương pháp bổ sung Product Tier | 1 | Chưa xác nhận | Đối chiếu đặc trưng Standard/Premium, mục đích sử dụng trong bộ dữ liệu giả lập (mục 1–2 báo cáo Advanced). | [aae63d7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/aae63d79604b8eda6ee0cfe13c3ff753d40e805d), [3069c63](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/3069c63cfcc567c5c211653be1680ffef5d39ce3) |
| 7 | 01/01/2027 | Kiểm tra mã nguồn tiền xử lý, đánh giá và định nghĩa Pipeline Advanced | 1 | Chưa xác nhận | Rà soát preprocess_advanced.py, evaluate.py và JSON; nhóm mô hình riêng, RMSE ≤ 25 USD (mục 2–4). | [3069c63](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/3069c63cfcc567c5c211653be1680ffef5d39ce3), [a8f3050](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/a8f30500b2863274d2f2d4f8ac11269721739eb9), [0bf13d2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/0bf13d20b49e7744e11f6248fa791c2fb92f19a2) |
| 8 | 01/01/2027 | Rà soát EventBridge, Lambda và phân tách dữ liệu Basic–Advanced | 0,5 | Chưa xác nhận | Đối chiếu prefix raw-data/advanced/ và kiểm tra loại trừ Advanced trong Basic; mã Lambda và preprocess Basic do Phúc commit, Thành tổng hợp minh chứng (mục 5–7). | [9490a4b](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/9490a4b18e201bd2cad8540a13e24d47bd7dcda0), [05781c6](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/05781c60211bfcc4c137ae77a8101433aef32fc7), [23c49c1](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/23c49c1e38ea006a0c0716d8e75f7567564d81bc), [4361bca](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/4361bca87182f9051c50bc6e01e3a779e66a8150), [1ba0a92](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/1ba0a922ad462e6b5494e3e64c27b6403c3b9d48) |
| 9 | 01/01/2027 | Kiểm tra bộ dữ liệu V4 và tập test Advanced | 0,5 | Chưa xác nhận | 800 bản ghi huấn luyện/kiểm định, 200 test; cùng schema 20 cột, không trùng ID giữa hai tập (mục 1, 8). | [aae63d7](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/aae63d79604b8eda6ee0cfe13c3ff753d40e805d), [930fbe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5) |
| 10 | 01/01/2027 | Tổng hợp mã nguồn, dữ liệu, ảnh minh chứng và liên kết GitHub | 0,5 | Chưa xác nhận | Đối chiếu log CloudWatch execution fviys1l41oh1; năm bước Succeeded, Condition True theo ảnh của Phúc (mục 1–10); tổng hợp với hỗ trợ AI. | [Báo cáo và danh sách 13 link commit](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/main/week4/advanced_pipeline_report.md); [930fbe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/930fbe34a133291ebef7c0bbd4f8ab9d34baafd5), [5b4618d](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/5b4618d39261e723b8bd598f5b3f11daf480feaa), [18eae0a](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/18eae0aa21c57bfd1bc00c2070ce911dbb71ab35) |
| 11 | 01/01/2027 | Phân tích kết quả Advanced, tham chiếu V3 và hoàn thiện báo cáo | 1 | Chưa xác nhận | RMSE 14,790388 so với baseline 21,570504, giảm khoảng 31,4%; hai tập test Advanced và V3 khác nhau, không kết luận cải thiện trực tiếp (mục 11). | [76c69e2](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/76c69e28dfe699897d6990416487c0d094e10d1a), [8c0a146](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/8c0a1465e399d90ba1a321d18d5fed829ad86a64) |
| | | **Tổng phần Advanced** | **4,5** | **Chưa xác nhận** | | |

### Khai báo sử dụng AI

Sử dụng ChatGPT hỗ trợ rà soát mã nguồn, chuẩn bị script kiểm tra, giải thích chỉ số đánh giá, xây dựng hàm Lambda và soạn tài liệu, Worklog. Sinh viên thực hiện các lệnh kiểm tra trên AWS Learner Lab, đối chiếu kết quả và commit minh chứng. Phần kiểm tra cục bộ không thay thế kiểm thử tích hợp thực tế. Đối với Advanced, AI hỗ trợ đối chiếu các file, tổng hợp báo cáo và thao tác commit GitHub; minh chứng AWS do Phúc cung cấp.



## Tổng hợp thời gian cá nhân

| Tuần | Số giờ thực tế đã xác nhận |
|---|---:|
| Tuần 1 | 8 |
| Tuần 2 | 10 |
| Tuần 3 | 6,5 |
| Tuần 4 – rà soát ban đầu | 4,5 |
| Tuần 4 – bổ sung Advanced ngày 01/01 | Chưa xác nhận (dự kiến 4,5) |
| **Tổng số giờ đã xác nhận** | **29** |

Tổng theo báo cáo đã gửi Phúc (gồm 4,5 giờ dự kiến Advanced): tuần 4 là 9 giờ và tổng cộng 33,5 giờ. Không cộng phần chưa xác nhận vào tổng thực tế.

