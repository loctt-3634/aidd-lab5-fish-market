# Báo cáo tiến độ — Sprint 1 (giả lập)

| | |
|---|---|
| **Iteration trên Project** | `Sprint 1`. Trường Iteration của [Project #2](https://github.com/users/loctt-3634/projects/2) |
| **Thời gian giả lập** | 2026-12-07 (thứ Hai) → 2026-12-18 (thứ Sáu): 10 ngày làm việc. Iteration trên Project kéo dài 14 ngày, đến 12/20 |
| **Đội (giả định)** | PL, BE-1, BE-2, FE-1, QA-1. Mỗi người 6 giờ tập trung mỗi ngày, quỹ khoảng 20 SWP/người/sprint (PREMISE G6) |
| **Mục tiêu sprint** | Xong phần nền dùng chung (E1), hàm tạo giao dịch nguyên tử cho luồng 相対 (E3), các biến tính 完納奨励金 thuần (E7-1…5), và gửi 3 câu hỏi làm rõ cho khách |

> Đây là số liệu **giả lập** cho bài tập. Ngày xong của từng issue nằm ở `tools/simulate_sprint1.py`. Trạng thái trên Project khớp với bảng dưới; các issue Done đã được đóng trên GitHub.

## 1. Trạng thái

**Phạm vi Sprint 1:** cam kết 22 issue, **68 SWP**.

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 17 | 54 | Toàn bộ E1 đã xếp vào Sprint 1 (#3–#9). #13 ràng buộc kind/basis. Hàm `create_trade` (#20). 5 biến tính 完納奨励金 (#47–#51). Ngày hiệu lực ngày 1 (#60). Chốt giả định Q-COM-04 (#65) |
| In Review | 1 | 3 | #21 API + Idempotency-Key: đang review PR, còn sửa theo PREMISE S2 |
| In Progress | 2 | 9 | #22 test tranh chấp tạo giao dịch và chốt ngày: tìm ra một lỗi thứ tự khóa trong `create_trade`, đang sửa. #24 cảnh báo sớm trên màn nhập: FE bắt đầu muộn vì chờ #20 |
| Blocked | 2 | 2 | #17 Q-COM-03 và #58 Q-COM-05 / RFP-Q3: đã gửi khách qua BrSE ngày 12/09, chưa có trả lời |
| **Tổng Sprint 1** | **22** | **68** | Hoàn thành **79%** (54/68). Velocity Sprint 1: **54 SWP** |
| Todo (Sprint 2, chưa bắt đầu) | 31 | 135 | Đã xếp Iteration Sprint 2 (12/21–01/03) |

**Theo người (Done, SWP):**

| Người | SWP Done | Ghi chú |
|---|---|---|
| BE-1 | 30 | Quy ra khoảng 90 giờ, vượt quỹ 60 giờ |
| BE-2 | 19 | |
| QA-1 | 4 | |
| PL | 1 | |
| FE-1 | 0 | #24 đang làm |

Phân bổ lệch: phần nền và hàm DB dồn vào BE-1, còn FE-1 phải chờ.

## 2. Burndown

![Burndown Sprint 1](./progress/burndown-sprint1.png)

| Ngày | 12/07 | 12/08 | 12/09 | 12/10 | 12/11 | 12/14 | 12/15 | 12/16 | 12/17 | 12/18 |
|---|---|---|---|---|---|---|---|---|---|---|
| Kế hoạch (SWP còn lại) | 61,2 | 54,4 | 47,6 | 40,8 | 34,0 | 27,2 | 20,4 | 13,6 | 6,8 | 0 |
| Thực tế (SWP còn lại) | 68 | 66 | 63 | 59 | 51 | 45 | 39 | 33 | 25 | 14 |

**Thực tế lệch kế hoạch ở đâu:**

- **Ngày 1–4: gần như phẳng.**
  - Ngày đầu dành để dựng DB test cho CI. Việc này cần cho #4, #8, #22 nhưng **không có issue riêng**, nên không hiện trên burndown.
  - #3 (đánh số theo ngày) mất 3 ngày thay vì 1,5 ngày, vì phải khởi tạo bộ đếm từ dữ liệu cũ (PREMISE G2).
- **Ngày 5–9: tốc độ gần bằng kế hoạch** (khoảng 6–8 SWP/ngày), khi các hàm thuần của 完納奨励金 và ánh xạ lỗi (#7) xong liền nhau.
- **Cuối sprint còn 14 SWP:**
  - 9 SWP do #22 tìm ra lỗi thật (một lần khóa sai thứ tự) và #24 bắt đầu muộn.
  - 3 SWP đang review.
  - 2 SWP bị chặn vì chờ khách.
- **Bài học cho lần lập kế hoạch sau:**
  - Việc chuẩn bị môi trường test phải là một issue riêng.
  - FE chỉ nên nhận việc khi API nền đã xong; nếu không thì phải cho FE việc độc lập trong lúc chờ.

## 3. Rủi ro trễ tiến độ

**Mốc dùng để đánh giá (PREMISE G7):**

- **M1 (2027-01-03):** cuối Sprint 2, bàn giao staging 6 màn cốt lõi để test nội bộ.
- **M2 (2027-01-29):** khách bắt đầu UAT các màn này.

| # | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|---|
| R1 | **Sprint 2 quá tải.** Đã xếp 135 SWP + 14 SWP chuyển từ Sprint 1, gấp khoảng **2,8 lần velocity** 54 SWP | Toàn bộ 31 issue Sprint 2 | **M1 không đạt** nếu giữ nguyên. Ước cần thêm khoảng 2 sprint, tức M1 lùi tới khoảng 2027-01-31, kéo theo M2 | Lập lại kế hoạch Sprint 2, giữ khoảng 55 SWP theo thứ tự ưu tiên: E5 race (#33–#35) → E7 (#52, #53, #55) → E4 → E6. Chuyển phần UI thuần (#15, #16, #25, #30, #43, #64) sang Sprint 3–4. Báo khách đề xuất lùi M1, hoặc thu hẹp M1 còn luồng 相対 + 完納奨励金 | PL. Lập lại kế hoạch trong buổi planning 12/21. Báo khách trong báo cáo tuần 12/22 |
| R2 | **Nghẽn FE.** FE-1 có 47 SWP ở Sprint 2 (khoảng 141 giờ) trong quỹ 60 giờ, trong khi Sprint 1 gần như không có việc | #15, #16, #25, #26, #29, #30, #36, #42, #43, #56, #64 | M1, M2 | Cho BE-2 nhận #29 và #42 (phần API đã có). Dùng chung hộp xác nhận UI-05 (làm 1 lần, dùng cho #30, #36, #43, #64). Cân nhắc thêm 1 FE từ tuần 2 của Sprint 2 | PL. Quyết định 12/21. Nếu thêm người: xin từ PM trước 12/23 |
| R3 | **Câu hỏi khách chưa trả lời, lại trùng kỳ nghỉ cuối năm** (12/29–01/03, PREMISE G8) | #17 → chặn #14. #58 → chặn #53, #57. #37 (Q-S503-09) | M1: phần chốt kỳ và chênh lệch 奨励金. M2: UAT 完納奨励金 | Nhắc khách qua BrSE trước 12/24, kèm phương án đề xuất và hạn trả lời 12/26. Nếu không có trả lời: làm theo giả định trong PREMISE, đánh dấu "chờ xác nhận" trong UAT | PL + BrSE. Gửi nhắc 12/22, chốt 12/26 |
| R4 | **Tải BE lệch người.** BE-1 làm 30 SWP ở Sprint 1, cao hơn quỹ. BE-2 có 55 SWP ở Sprint 2 | #32, #34, #41, #44, #45, #53, #55, #61, #63 | M1 | Chia lại Sprint 2: BE-1 nhận #44 và #45. Retro hỏi BE-1 giờ thực tế để xem hệ số 1 SWP = 3 giờ có ước dư cho việc DB quen tay không | PL. Retro 12/18. Chia lại 12/21 |
| R5 | **Lỗi do test tranh chấp phát hiện có thể lan sang các hàm khác** (cùng thứ tự khóa) | #22, #5, #35, #61 | M1 | Viết lại quy tắc thứ tự khóa thành checklist review PR. Chạy lại test tranh chấp cho `approve_correction` và `confirm_trade` trong Sprint 2 | BE-1 + QA-1. Đầu Sprint 2 (12/21–12/23) |
| R6 | **Định dạng file thực thu (RFP-Q6) chưa chốt** | #55, #56 | M2: không có dữ liệu thật thì không UAT được 完納奨励金 | Dùng bảng ánh xạ cột cấu hình được (#55). Xin khách 1 file mẫu đã che thông tin trước 01/08 | PL + BrSE. Gửi yêu cầu 12/22 |
