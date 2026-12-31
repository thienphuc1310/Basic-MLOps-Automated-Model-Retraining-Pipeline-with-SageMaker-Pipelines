# Rà soát kỹ thuật tuần 4 – Lưu Tuấn Thành (22110229)

Nguồn rà soát: [main tại a16c66c](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/tree/a16c66cbc13e8f7a80be3e659e543858cab3d8bc).

## 1. Đính chính MSE

Ảnh [model-comparison.png](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/model-comparison.png) có dòng MSE Difference **−6,818462**. Ảnh [evaluation-week3.png](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/blob/a16c66cbc13e8f7a80be3e659e543858cab3d8bc/week3/evaluation-week3.png) ghi MSE V2 = 561,6627967809211. MSE V1 theo báo cáo tuần 2 của Thành = 568,4812591417806.

MSE mới − MSE cũ = −6,8184623608595 USD². Tỉ lệ giảm = (568,4812591417806 − 561,6627967809211) / 568,4812591417806 × 100 = 1,199417%, làm tròn 1,20%. Cần thống nhất **−6,818462 và giảm 1,20%**. Không có căn cứ từ cặp kết quả này để dùng −6,02 hoặc 1,06%. Nếu thầy dùng bảng từ một lần chạy khác, nhóm cần đối chiếu ARN và tệp evaluation.json đúng lần chạy.

## 2. Đối chiếu số liệu trên tài khoản của Thành

| Chỉ số | V1 | V2 | V2 − V1 | Mức giảm |
|---|---:|---:|---:|---:|
| MSE (USD²) | 568,481259 | 561,662797 | −6,818462 | 1,20% |
| RMSE (USD) | 23,842845 | 23,699426 | −0,143419 | 0,6015% |
| MAE (USD) | 20,796407 | 20,737226 | −0,059181 | 0,28% |
| R² | −0,013174 | −0,001021 | +0,012152 | — |
| Baseline RMSE (USD) | 23,804752 | 23,766197 | −0,038555 | — |

Dữ liệu v1 có 2.320 bản ghi, v2 bổ sung 995, tổng 3.315 bản ghi duy nhất, tăng 42,89%. Train/validation lần lượt là 1.856/464 và 2.652/663. Test cố định 585 bản ghi. Không trùng Customer ID giữa dữ liệu huấn luyện và kiểm thử. RMSE V2 thấp hơn baseline dùng trung bình train 0,066770 USD, đạt ngưỡng RMSE ≤ 25; R² vẫn âm và gần 0 nên chất lượng dự đoán còn hạn chế. Registry V2 được ghi nhận Completed, PendingManualApproval. Kiểm thử của Thành ngày 24/12/2026 khởi chạy bằng AWS CLI. Phần tự động do Phúc triển khai ngày 25/12.

Repo có CSV và ảnh minh chứng, chưa có tệp evaluation.json của hai phiên bản. Các giá trị trên được đối chiếu từ đầu ra AWS tuần 2/3 đã cung cấp. Kiểm tra offline với phương sai biến mục tiêu test 561,0896515450 cho R² đúng với cả hai MSE. Để xác nhận độc lập toàn bộ các metric cần lấy lại JSON gốc theo ARN từng model package; để tính lại MAE/MSE từ dự đoán cần model hoặc prediction thực tế.

## 3. Rà soát và kiểm thử mã nguồn

- [preprocess.py – ba82621](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/ba826217f499af3497bf96bcfc46d27f8de9c081): dùng rglob, nối CSV, kiểm tra schema, giá trị thiếu, loại bỏ dòng trùng hoàn toàn và từ chối Customer ID xung đột/trùng tập test. Kiểm thử cục bộ dữ liệu thật cùng dữ liệu trùng thử nghiệm cho kết quả đúng.
- [pipeline.py – d627fe3](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/d627fe3068c9bbfd26c1258cd69fddbf7a8e362e): InputData là raw-data/, S3Prefix, 5 bước Processing, Training, Evaluation, Condition và RegisterModel (nhánh đúng). Condition đối chiếu RMSE ≤ 25; LabRole, ml.m5.large; --lab thanh/phuc tách cấu hình. Kiểm tra cấu trúc offline cho cả hai tài khoản thành công.
- [Lambda_Function.py – 6164659](https://github.com/thienphuc1310/Basic-MLOps-Automated-Model-Retraining-Pipeline-with-SageMaker-Pipelines/commit/61646595b9c47efa4ee14e2b097b1865b7e2a4dc): kiểm tra bucket theo biến BUCKET_NAME và key raw-data/data_v2.csv, gọi StartPipelineExecution với S3 prefix và ClientRequestToken là event ID, in execution ARN vào logs. Kiểm thử mô phỏng thành công: sai bucket/key bị bỏ qua, đúng sự kiện gọi pipeline với prefix. Chưa thử lại trực tiếp AWS trong tuần 4. Token xử lý việc gửi lại cùng ID; các lần upload khác ID vẫn có thể tạo nhiều execution. Event không đúng cấu trúc có thể gây KeyError; cân nhắc xử lý nếu cần.
- Chưa chạy nhánh Condition False trên AWS. Có thể kiểm tra nhánh này bằng threshold nhỏ hơn RMSE, nhưng chỉ thực hiện khi nhóm cần bằng chứng và còn ngân sách; không dùng kết quả đó thay cho V2.

## 4. Khai báo AI

Công cụ: ChatGPT (GPT-6.2, theo bản ghi của hệ thống). Hỗ trợ gợi ý/chỉnh sửa preprocess.py, pipeline.py và Lambda theo yêu cầu của nhóm, hướng dẫn AWS CLI, rà soát code, viết script kiểm thử và đối chiếu chỉ số, soạn thảo tài liệu. Sinh viên kiểm tra, triển khai và thu thập bằng chứng trên AWS Learner Lab, chịu trách nhiệm về mã nguồn và kết quả. Phân biệt kiểm thử cục bộ có AI hỗ trợ với lần chạy AWS thực tế. Phúc xác nhận riêng phần AI của mình, bao gồm quá trình viết Lambda và chỉnh sửa sau khi nhận gợi ý.

## 5. Hoàn thiện trước khi nộp

1. Tải JSON từ Model Registry V1/V2 của tài khoản Thành, chạy verify_week4.py kèm hai tệp để xác minh lại.
2. Phúc kiểm tra log và execution ARN, lưu ảnh thể hiện cùng lần chạy và múi giờ rõ ràng. Giờ chụp ảnh và timestamp sự kiện có thể khác nhau. Nếu ARN hoặc timestamp sự kiện không khớp, lấy log đúng execution.
3. Bổ sung link d627fe3 cạnh mục 2 của Phúc (mã nguồn mà Phúc triển khai). Nếu có ảnh/commit riêng minh chứng update AWS ở tài khoản Phúc thì bổ sung vì commit d627fe3 là của Thành.
4. Điền Worklog bằng số giờ cá nhân thực tế và commit mới, đánh số danh sách liên tục. Hoàn thiện báo cáo, kiểm tra chi phí và demo trước hạn. Lưu hình ảnh/JSON và push GitHub trước khi nộp.

Script verify_week4.py chạy cục bộ và không gọi AWS. verification_results.txt ghi kết quả lần rà soát với nguồn chỉ số chép lại từ đầu ra tuần trước; hai JSON chép lại không phải dữ liệu S3 gốc. Kiểm thử được thực hiện bằng môi trường Python cục bộ có ChatGPT hỗ trợ.
