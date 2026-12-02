# Task breakdown — Chia bộ thiết kế LAB-4 thành backlog

## 1. Nguyên tắc chia task

### 1.1 Độ hạt: chia tới đâu thì dừng

Một **issue lá** đạt khi thỏa đủ 4 điều kiện:

1. **Một người làm được**, thuộc đúng một vai: BE, FE, QA hoặc PL.
2. **Có câu "Xong khi" kiểm được bằng test hoặc thao tác cụ thể.** Ví dụ: "Test 0,7 kg × 45円 = 32円", "ROLE-INTAKE mở trang không thấy nút ghi".
3. **≤ 8 SWP, tức ≤ khoảng 3 ngày công.** Issue lớn nhất hiện là #56 với 8 SWP.
4. **Nối được về ít nhất một mã spec LAB-4**: dòng chênh lệch `P/D/G/H` trong mục 3 của DD, `DB-D…`, `BC-…`, `Q-…`.

Dừng chia khi chia thêm sẽ làm mất câu "Xong khi" riêng, ví dụ tách "thêm cột" khỏi "dùng cột" của cùng một hàm.

### 1.2 Khi nào tách sub-issue

Một mục spec được làm thành **story** có sub-issue khi nó có ≥ 2 phần giao được độc lập, thường do khác người làm hoặc khác lớp:

| Story | Sub-issue | Lý do tách |
|---|---|---|
| #2 Đánh số theo 業務日 | #3 làm migration (BE), #4 làm test 9.999 → 10.000 (QA) | Khác người, test chạy được độc lập |
| #19 Tạo giao dịch nguyên tử | #20 hàm DB, #21 API và Idempotency-Key, #22 test tranh chấp | 3 lớp, 3 người |
| #40 Trạng thái dòng 照合 | #41 bảng và API (BE), #42 UI (FE) | Khác lớp |
| #54 Nhập CSV thực thu | #55 đọc và kiểm CSV, #56 màn xem trước và nhập | Đọc file làm và test riêng được |

**Câu hỏi làm rõ** với khách là issue riêng, có label `clarification`, gắn vào đúng epic: #17, #37, #58, #65. Issue nào bị chặn bởi câu hỏi thì ghi tên câu hỏi trong phần "Việc cần làm".

### 1.3 Định nghĩa xong (DoD)

Một issue lá chỉ chuyển sang **Done** khi:

1. Code và test (unit, hoặc tích hợp DB nếu đụng plpgsql) chạy xanh trong CI.
2. PR đã được review. Nếu PR đổi quyền, hàm DB hay migration thì phải có người thứ hai review.
3. Câu "Xong khi" trong issue đã được kiểm.
4. Nếu đổi hành vi so với spec LAB-4 thì đã cập nhật spec, hoặc ghi vào `PREMISE.md`.
5. Thao tác ghi có audit, route có `route(permission)` (test #9 bắt).

Issue làm rõ chỉ Done khi có câu trả lời của khách, hoặc PL đã chốt giả định và ghi vào `PREMISE.md` (như #65).

### 1.4 Cách dùng epic → issue → sub-issue trên Project

- **Epic** (label `epic`, 8 cái) = một nhóm chức năng hoặc một màn cốt lõi của LAB-4.
- **Story** (label `story`) chỉ dùng khi cần gom sub-issue.
- **Task** và **clarification** là issue lá.
- Quan hệ cha–con dùng tính năng **sub-issue** của GitHub. Cột "Sub-issues progress" trên Project tự tính phần trăm.
- **Trường trên Project:**
  - `Status`: Todo / In Progress / In Review / Blocked / Done.
  - `Iteration`: Sprint 1 / Sprint 2.
  - `Phụ trách (giả định)`.
  - `SWP`: đã qua review mẫu.
  - `Giờ ước lượng`.
- **Container** (epic, story) không được chấm trực tiếp. SWP và giờ của container là **tổng của các issue con**.

## 2. Spec → issue

| Spec LAB-4 | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| BC-05, DB-D10 | #1 E1 | #2 → #3, #4 | — |
| BC-01, ADR-0003 (bổ sung), DD SCR-302 D6/D11 | #1 E1 | #5 | — |
| BC-06, BC-01 (US-15 AC2), DD SCR-302 D4 | #1 E1 | #6 | — |
| `03_共通仕様` §3, UI-07 | #1 E1 | #7 | — |
| ADR-0002, DB-D16 | #1 E1 | #8, #9 | — |
| architecture §6, ADR-0009 | #1 E1 | #10 | Chuyển Supabase lên gói trả phí và region Tokyo là việc hạ tầng có chi phí, cần khách duyệt. Chưa vào backlog phát triển |
| BC-01, DB-D3, F16-03 | #1 E1 | #11 | Danh mục mặt hàng và người gửi (SCR-A06/A07, F16-01/02) chưa vào đợt này. Không chặn 6 màn cốt lõi |
| DD SCR-102 P1–P8, DB-D1, BR-PERM-03 | #12 E2 | #13, #14, #15, #16, #17 | — |
| DD SCR-301 P1–P12, BC-02/03, DB-D11 | #18 E3 | #19 → #20, #21, #22; #23, #24, #25, #26 | — |
| DD SCR-302 D1–D12, DB-D12 | #27 E4 | #28, #29, #30 | D5 (lỗi xung đột → 409) gộp vào #7. D6/D11 (khóa) gộp vào #5 |
| DD SCR-503 D1–D15, DB-D13 | #31 E5 | #32, #33, #34, #35, #36, #37 | D10 (khóa ngày khi đang chốt) gộp vào #5. D13 (mã lỗi) gộp vào #7 |
| DD SCR-602 G1–G12, DB-D6/D7/D14 | #38 E6 | #39, #40 → #41, #42; #43, #44, #45 | G8 (409) gộp vào #7. Review LAB-4 mục #21 (SQL DA-07 dùng số lượng gốc) để mở, xem §4 dòng H6 |
| BC-04, BC-08, DB-D4/D5, FR-INC-03, BR-INC-01 | #46 E7 | #47–#53, #54 → #55, #56; #57, #58 | Xem §3 |
| DD SCR-712 H1–H14, DB-D15 | #59 E8 | #60, #61, #62, #63, #64, #65 | H3 (kết quả kỳ đã chốt không đổi) nằm ở #52 thuộc E7. H8 (audit) nằm ở #6 |
| 58 màn còn lại của screen list | — | — | Prototype đã có, dùng chung 共通設計書. Chưa có thiết kế chi tiết ở LAB-4, nên chưa chia task (sẽ chia khi có BD/DD) |
| F13 通知, SCR-603/604 紛争 + RPT-09 | — | — | LAB-4 hoãn thiết kế: danh sách sự kiện Critical (RFP-Q11) và quy trình khiếu nại chưa chốt |
| F15 業務継続 (ADR-0008), F18 データ移行, MFA (Q-COM-06) | — | — | ADR-0008 đang Proposed (chờ RFP-Q4). Chuyển dữ liệu chờ RFP-Q7. MFA chờ Q-COM-06. Chia task khi có quyết định |
| OPT-01…05 | — | — | Option báo giá riêng, ngoài baseline |

## 3. Hạng mục chịu ràng buộc đặc thù của đề

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| **完納奨励金: phiên bản tỷ lệ áp dụng** | #47 Chọn phiên bản theo ngày đầu kỳ | Đổi tỷ lệ không được áp ngược (bẫy T8). Đây là một biến độc lập, có test biên riêng (2026-12 / 2027-01) |
| **完納奨励金: số tiền đủ điều kiện** | #48 Tổng posted entries theo `business_day` | Liên quan bút toán sửa -R/-C (BC-08). Sai ở đây sai hết các bước sau |
| **完納奨励金: bậc tỷ lệ** | #49 Ngưỡng bao gồm (INC-EDGE-01) | Lỗi biên kinh điển (`>` hay `≥`). Một issue với một test biên |
| **完納奨励金: hệ số thuế và làm tròn** | #50 × 110/100, floor, chỉ số nguyên (INC-EDGE-03) | Dùng số thực sẽ lệch 1 yên. Phải có vector chuẩn |
| **完納奨励金: trả đủ và đúng hạn** | #51 Không ân hạn, trả nhiều lần | Bẫy T9 (thêm ân hạn). Có giả định mới S3 về trả nhiều lần |
| **完納奨励金: chốt kỳ** | #52 `incentive_periods`, kỳ đã chốt không tính lại | Prototype tính lại cả kỳ (lỗi H3). Cần trạng thái riêng và điều kiện "mọi 業務日 đã chốt" |
| **完納奨励金: chênh lệch sau chốt** | #53 Rơi vào kỳ của ngày ghi sổ (FR-INC-03) | Bẫy T7. Thiết kế LAB-4 từng có 2 cơ chế chồng nhau, review đã gộp còn 1. Cần ví dụ số riêng |
| **完納奨励金: dữ liệu thực thu** | #54 → #55, #56 | `payments` đang là dữ liệu giả. Định dạng file kế toán chưa chốt (RFP-Q6). Điều kiện "trả đúng hạn" phụ thuộc dữ liệu này |
| **完納奨励金: bằng chứng đúng** | #57 Bộ ≥ 20 vector, chạy với cả TS và SQL | Logic nhiều biến tồn tại ở 2 nơi. Chỉ test theo từng biến thì không bắt được lỗi khi các biến kết hợp |
| **完納奨励金: câu hỏi mở** | #58 Q-COM-05 + RFP-Q3 | Tỷ lệ cho khoản chênh lệch, độ dài kỳ, hạn trả chưa chốt. Tách riêng để #53 và #57 biết mình bị chặn bởi đâu |

**Tổng cộng:** 11 issue lá (+1 story #54). E7 có 37 SWP, lớn nhất trong 8 epic. Cả nhóm có label `constraint-incentive` để lọc trên Project.

**Ràng buộc đặc thù khác** cũng được tách riêng, không gộp vào task chung:

- **2 cấp quyền pháp lý 許可 / 承認:**
  - #13: ràng buộc DB.
  - #14: luật gỡ tạm dừng theo loại.
  - #15: nhãn theo cơ sở pháp lý.
- **相対 là luồng chính:** E3 có label `main-flow-aitai`. Test tranh chấp #22 chỉ làm cho luồng này.

## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi chia task

| # | Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|---|
| H1 | Q-COM-04, US-20 AC4, GOV-RULE-01 | US-20 và F10-05 nói "cảnh báo" khi quá 4 lần, GOV-RULE-01 và prototype chặn cứng. Cách đếm cũng chưa chốt | Đã sửa thiết kế: [PREMISE S1](./PREMISE.md#1-spec-thêm--bỏ--sửa-so-với-lab-4). Tạo issue làm rõ #65 |
| H2 | DD SCR-301 §10.3 | Để lại cho LAB-5 cách xử lý 2 request cùng key | Đã sửa thiết kế: PREMISE S2 |
| H3 | BC-04 bước 5 | Không định nghĩa `paid_date` khi trả nhiều lần | Giả định: PREMISE S3 |
| H4 | DB-D4 | Không nêu ai được chốt kỳ 奨励金 | Giả định: PREMISE S4 |
| H5 | DB-D14 | Không nêu permission đổi trạng thái dòng 照合 | Giả định: PREMISE S5 |
| H6 | DD SCR-602 §11.2 DA-07 | SQL dùng số lượng của bút toán gốc thay vì số hiện hành (review LAB-4, mục #21) | Để mở: sửa trong lúc làm #44. Khi làm #34 (hàm giá trị hiện hành), dev dùng lại hàm này, nên không cần issue riêng |
| H7 | BC-01, DB-D3 | Không nói ngày chưa có dòng trong `market_calendar` xử lý thế nào | Giả định: PREMISE S6 |
| H8 | Q-COM-03 (RFP-Q10) | Luật gỡ tạm dừng của 卸売業者 chưa có | Tạo issue làm rõ #17 (Blocked) |
| H9 | Q-COM-05, RFP-Q3 | Tỷ lệ cho chênh lệch sau chốt kỳ; độ dài kỳ; hạn trả | Tạo issue làm rõ #58 (Blocked) |
| H10 | Q-S503-09 | Không hủy được giao dịch đã xác nhận trên ngày đã chốt | Tạo issue làm rõ #37 |
| H11 | DB-D10 | Không nói cách khởi tạo bộ đếm từ dữ liệu cũ | Giả định: PREMISE G2 |
