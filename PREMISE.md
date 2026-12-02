# PREMISE — Backlog LAB-5 khác bản LAB-4 đã nộp ở đâu

Bản LAB-4 làm gốc: `specs/` v0.2 (2026-12-01). Không nộp lại bộ spec. Không có thay đổi lớn kiểu thêm màn hình, nên không đặt bản sửa nào trong repo này.

## 1. Spec thêm / bỏ / sửa so với LAB-4

| # | Spec (mã / file) | Thêm / Bỏ / Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| S1 | `03_共通仕様` Q-COM-04, BD SCR-712 Q-S712-02 | Sửa | Để mở 3 phương án đếm "4 lần/năm", và hai nguồn mâu thuẫn: US-20 AC4 / F10-05 nói "cảnh báo", GOV-RULE-01 và prototype thì chặn cứng → **chỉ đếm bản 承認済, chặn cứng** (giả định, chờ khách xác nhận) | Khi chia task, E8-3 không viết được tiêu chí "Xong khi". Skill chấm cũng ghi gap "Q-COM-04 answer pending; rule may change" ở #62 | #62, #65, #63 |
| S2 | DD SCR-301 §10.3 | Sửa | Để lại cho LAB-5 cách phân biệt 201 và 200 khi 2 request cùng `Idempotency-Key` đến cùng lúc → **dựa vào ràng buộc UNIQUE**: bên thua bắt lỗi unique, đọc lại bản ghi, trả 200 | Agent viết DD SCR-301 ghi rõ đây là việc chưa quyết (báo cáo sửa LAB-4, mục D-E). Không quyết thì #21 không có tiêu chí test | #21 |
| S3 | BC-04 bước 5 (điều kiện trả đủ, đúng hạn) | Sửa | Không nói `paid_date` là gì khi khách trả nhiều lần → **`paid_date` = ngày của khoản làm tổng đã trả đạt `billed_amount`** | Skill chấm SWP ghi gap ở #51: "paid_date rule for instalments not stated". Có ảnh hưởng thật: trả 2 lần, lần sau trễ hạn, thì thưởng phải = 0 | #51, #57 |
| S4 | DB-D4 / BC-04 (chốt kỳ 奨励金) | Sửa | Không nêu ai được chốt kỳ → **người có `incentive.calc` (ROLE-SETTLEMENT)**, cùng quyền với người tính | Skill ghi gap ở #52: "Who may close a period not stated". Không có quyền thì API chốt kỳ không bọc được `route()` (ADR-0002) | #52 |
| S5 | DB-D14 / DD SCR-602 (trạng thái dòng 照合) | Sửa | Không nêu permission để đổi trạng thái dòng → **`day.close`** (cùng người chốt ngày) | Skill ghi gap ở #41 và #42: "permission code not stated" | #41, #42 |
| S6 | BC-01 / DB-D3 (`market_calendar`) | Sửa | Không nói ngày **chưa có dòng** trong lịch thì xử lý thế nào → **chưa có dòng = chợ mở, kèm cảnh báo cho quản trị** | Skill ghi gap ở #11. Chọn "mở" để lịch chưa nhập đủ không chặn go-live. Ngày nghỉ phải được nhập rõ là `is_open = false` | #11 |

Không có spec nào bị **bỏ**. Phần spec LAB-4 không thành issue không phải là bỏ, mà chưa vào backlog đợt này. Danh sách và lý do ở `task-breakdown.md` §2.

## 2. Giả định bổ sung

Giả định chỉ lấp chỗ spec hoặc RFP để ngỏ. Chỗ nào RFP đã nói rõ thì không ghi đè.

| # | Giả định | Chỗ spec / RFP để ngỏ | Ảnh hưởng tới issue / estimate |
|---|---|---|---|
| G1 | "Cùng nội dung" khi gửi lại cùng `Idempotency-Key` = trùng `lot_id, buyer_id, kind, quantity, unit_price, business_day` | DD SCR-301 §10 (skill ghi gap ở #21) | #21: test có tiêu chí rõ. SWP không đổi |
| G2 | Bảng `daily_counters` khởi tạo từ số lớn nhất đang có của mỗi ngày. Ngày tính theo 業務日 JST | DB-D10 (skill ghi gap ở #3) | #3: thêm một bước migration. Đã nằm trong 4 SWP |
| G3 | Nhập lại cùng file thực thu: khóa chống trùng là `(participant_id, period)` + hash nội dung file | DB-D5 (skill ghi gap ở #56) | #56: 8 SWP giữ nguyên (PL đã chốt ở bước review mẫu) |
| G4 | Bản 起票 quá ngày hiệu lực không còn chiếm lượt trong năm, và người soạn được thu hồi | Q-S712-01 (để mở ở LAB-4) | #63. Nếu khách chọn khác thì #63 phải làm lại một phần |
| G5 | Thời gian chờ khách trả lời không tính vào SWP của issue làm rõ. Issue làm rõ chỉ tính công soạn câu hỏi và cập nhật spec | RFP không nói cách tính công chờ | #17, #37, #58, #65 đều 1 SWP |
| G6 | Đội giả định 5 người: PL, BE-1, BE-2, FE-1, QA-1. Mỗi người 6 giờ làm tập trung mỗi ngày. Sprint 2 tuần (10 ngày làm việc) | RFP và LAB-4 không nói quy mô đội | Năng lực ≈ 60 giờ = 20 SWP / người / sprint. Dùng trong `progress-report.md` |
| G7 | Mốc **M1**: hết Sprint 2 (2027-01-03), bàn giao staging để test nội bộ 6 màn cốt lõi. Mốc **M2**: 2027-01-29, khách bắt đầu UAT các màn này | Lịch tổng (RFP 9 tháng) chưa chia mốc cho phần này | Dùng để đánh giá rủi ro trễ |
| G8 | Ngày 12/29–01/03 là kỳ nghỉ cuối năm (年末年始) bên khách. Câu hỏi gửi trong kỳ này chỉ được trả lời sau 01/05 | Không nêu | Rủi ro R3 trong `progress-report.md` |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Đếm giới hạn 4 lần/năm (Q-COM-04) | A chỉ đếm 承認済 / B đếm cả 起票 (như prototype) / C theo năm tài chính | **A**, chặn cứng | Bản nháp không nên giữ chỗ (lỗi H2 của DD SCR-712 do chính cách B gây ra). Chặn cứng đúng chữ GOV-RULE-01 |
| Phân biệt 201 / 200 khi 2 request cùng key (DD SCR-301 §10.3) | (1) khóa advisory theo key / (2) bắt lỗi UNIQUE rồi đọc lại | **(2)** | Không thêm cơ chế khóa mới; ràng buộc UNIQUE đã có trong thiết kế (DB-D11) |
| Quy đổi SWP ra giờ | Ước giờ trực tiếp từng issue / quy ước đổi cố định | **Quy ước 1 SWP = 3 giờ** | Một quy tắc dùng chung, kiểm lại được; chi tiết ở `estimate.md` §3 |
| Thứ tự làm | Theo màn hình / theo nền tảng trước | **Nền tảng (E1) và các biến tính 奨励金 thuần (E7-1…5) trước**, rồi mới đến màn hình | E1 là điều kiện của mọi rpc. E7-1…5 là hàm thuần, test độc lập được, không phụ thuộc câu trả lời của khách |
| Đánh số mã lô / giao dịch (Q-COM-08) | A đánh lại mỗi ngày / B sequence chung ≥ 6 chữ số / C theo mẫu của chợ | **A** (giữ baseline LAB-4) | Sửa đúng lỗi trùng sau 9.999 và giữ được định dạng mã hiện tại |
