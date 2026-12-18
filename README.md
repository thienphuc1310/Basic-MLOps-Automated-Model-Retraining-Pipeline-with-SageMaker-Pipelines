# Basic MLOps: Automated Model Retraining Pipeline with SageMaker Pipelines
Project môn **Cloud Computing** – HK1 2026–2027
Giảng viên hướng dẫn: Huỳnh Xuân Phụng

## 1. Giới thiệu
Xây dựng hệ thống tự động huấn luyện lại mô hình dự đoán giá trị mua hàng của khách hàng khi có dữ liệu Shopping Trends mới được cập nhật lên Amazon S3.
Hệ thống sử dụng SageMaker Pipelines để tiền xử lý, huấn luyện, đánh giá, kiểm tra điều kiện chất lượng và đăng ký phiên bản mô hình.

| Thành phần | Lựa chọn |
| --- | --- |
| Bộ dữ liệu | Shopping Trends Dataset |
| Số bản ghi | 3.900 |
| Bài toán | Customer Purchase Amount Prediction |
| Loại bài toán | Regression |
| Thuật toán | XGBoost Regression |
| Biến mục tiêu | Purchase Amount (USD) |
| Chỉ số đánh giá | RMSE, MAE, R² |
| Môi trường triển khai | AWS Learner Lab |
| Loại instance | ml.m5.large |

### 1.1. Phân chia dữ liệu dự kiến

| Dataset | Số bản ghi | Mục đích |
| --- | ---: | --- |
| data_v1.csv | 2.320 | Huấn luyện ban đầu |
| data_v2.csv | 995 | Dữ liệu mới bổ sung để huấn luyện lại |
| test.csv | 585 | Tập đánh giá cố định |
| Tổng cộng | 3.900 | |

Lần huấn luyện lại sử dụng dữ liệu tích lũy từ data_v1.csv và data_v2.csv (3.315 bản ghi trước tiền xử lý). Tập đánh giá không được đưa vào dữ liệu huấn luyện.

## 2. Kiến trúc hệ thống

### 2.1. Các dịch vụ AWS sử dụng
| Dịch vụ | Vai trò trong project |
| --- | --- |
| Amazon S3 | Lưu dataset, dữ liệu đã xử lý, mô hình và báo cáo đánh giá. |
| Amazon EventBridge | Phát hiện và lọc sự kiện khi có dữ liệu mới trên S3. |
| AWS Lambda | Kiểm tra sự kiện và kích hoạt SageMaker Pipeline. |
| Amazon SageMaker AI | Tiền xử lý, huấn luyện, đánh giá, kiểm tra điều kiện và đăng ký mô hình. |
| AWS IAM (LabRole) | Cấp quyền thực thi giữa các dịch vụ trong phạm vi Learner Lab. |
| Amazon CloudWatch | Giám sát, ghi log và theo dõi lỗi. |

## 3. Kế hoạch thực hiện trong 4 tuần
### Tuần 1 – Nghiên cứu, thiết kế kiến trúc và thiết lập nền tảng
- Xác định bài toán, mục tiêu, phạm vi và yêu cầu hệ thống.
- Phân tích dataset và kiểm tra tính phù hợp của XGBoost Regression.
- Nghiên cứu các thành phần cần sử dụng của SageMaker, S3, EventBridge và Lambda.
- Thực hành thử nghiệm các thành phần dịch vụ để hiểu cơ chế hoạt động.
- Thiết kế kiến trúc, luồng dữ liệu và vẽ sơ đồ hệ thống (bản đề xuất).
- Kiểm tra quyền truy cập, ngân sách và Service Quotas trên AWS Learner Lab.
- Thiết lập nền tảng AWS: Region, VPC, IAM LabRole, S3 Bucket và Project/Owner Tags.
- Khởi tạo Git Repository, tổng hợp báo cáo, bằng chứng và Worklog tuần 1.

**Kết quả cần đạt:**
- Hiểu cơ chế hoạt động của các dịch vụ và thành phần được sử dụng.
- Hoàn thành bản thiết kế và sơ đồ kiến trúc.
- Xác minh môi trường AWS có đủ quyền và quota cho phương án triển khai.
- Chuẩn bị nền tảng AWS sẵn sàng cho các chức năng cốt lõi.

### Tuần 2 – Triển khai và kiểm thử các chức năng cốt lõi
- Phân chia dataset thành dữ liệu ban đầu, dữ liệu bổ sung và dữ liệu đánh giá.
- Xây dựng, triển khai và kiểm thử Processing Step.
- Xây dựng, triển khai và kiểm thử Training Step với XGBoost.
- Xây dựng và kiểm thử Evaluation Step với RMSE, MAE và R².
- Xác định ngưỡng chất lượng từ thực nghiệm và triển khai Condition Step.
- Thiết lập Model Registry và RegisterModel Step.
- Kết nối 5 Step thành SageMaker Pipeline, kiểm thử bằng cách kích hoạt thủ công.
- Tổng hợp kết quả, source code, bằng chứng và Worklog tuần 2.

**Kết quả cần đạt:**
- Kiểm thử thành công từng Step.
- Pipeline có thể chạy từ Processing đến RegisterModel khi được kích hoạt thủ công với data_v1.csv.
- Đăng ký Model Version 1 nếu mô hình đạt điều kiện.

### Tuần 3 – Tích hợp, tự động hóa, bảo mật và giám sát
- Cấu hình S3 gửi sự kiện khi có dữ liệu mới.
- Cấu hình và kiểm thử EventBridge Rule.
- Xây dựng và kiểm thử Lambda Function kích hoạt Pipeline.
- Xây dựng cơ chế kết hợp dữ liệu cũ và dữ liệu mới để huấn luyện lại.
- Tích hợp toàn bộ dịch vụ và kiểm thử Automated Retraining.
- Kiểm tra quyền truy cập, bảo mật và hạn chế kích hoạt trùng lặp.
- Thiết lập CloudWatch Monitoring và Logging.
- Triển khai Infrastructure as Code (IaC) nếu khả thi.
- Tổng hợp báo cáo, bằng chứng và Worklog tuần 3.

**Kết quả cần đạt:**
- Upload data_v2.csv lên S3 tự động kích hoạt Pipeline thông qua EventBridge và Lambda.
- Pipeline huấn luyện lại bằng dữ liệu tích lũy.
- Đăng ký Model Version 2 nếu mô hình đạt điều kiện.
- Có cấu hình bảo mật và giám sát bằng CloudWatch.

### Tuần 4 – Kiểm thử tổng thể, tối ưu và hoàn thiện
- Kiểm thử toàn bộ hệ thống từ đầu đến cuối.
- Kiểm thử Condition True/False, dữ liệu không hợp lệ và các trường hợp lỗi.
- Kiểm tra Model Registry có ít nhất 2 phiên bản; so sánh RMSE, MAE và R².
- Tối ưu tài nguyên, thời gian thực thi và chi phí.
- Hoàn thiện source code, Git Repository và sơ đồ kiến trúc thực tế.
- Hoàn thiện báo cáo, chi phí, hạn chế Learner Lab (bao gồm JumpStart nếu không khả dụng) và phần AI hỗ trợ.
- Quay video demo tối đa 10 phút.
- Dọn dẹp tài nguyên và hoàn thiện Worklog.

**Kết quả cần đạt:**
- Hệ thống MLOps hoạt động tự động, được kiểm thử và có tối thiểu 2 phiên bản mô hình đạt điều kiện.
- Hoàn thành đầy đủ sản phẩm và bằng chứng theo yêu cầu giảng viên.
- Kiểm soát chi phí và dọn dẹp tài nguyên do project tạo.
