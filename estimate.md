# Estimate — SWP và giờ ước lượng

**Báo cáo HTML của skill chấm SWP:** [`swp-report/sun-estimate-loctt-3634-project-2-20261202.html`](./swp-report/sun-estimate-loctt-3634-project-2-20261202.html)

- File tự chứa, mở offline được. Trên GitHub, bấm "Download raw file" rồi mở bằng trình duyệt.
- Báo cáo do skill `tkm:sun-estimate` tạo ra. Skill đọc GitHub Project #2 (chỉ đọc) lúc 2026-12-02, **trước** khi đóng các issue Done của Sprint 1. Vì vậy báo cáo ghi "53 open, 0 closed".

**Kết quả chính:**

- Tổng **203 SWP** trên 53 issue lá. Khoảng bất định 159 – 255.
- Trạng thái hiệu chỉnh: **accepted** (PL giữ nguyên cả 5 issue mẫu).
- Độ tin cậy: 6 cao / 43 vừa / 4 thấp. 4 issue thấp đều là issue làm rõ.
- Theo loại việc:
  - Build: 174 SWP.
  - Test/QA: 13 SWP.
  - Sửa lỗi của prototype (Bug/Rework): 16 SWP, gồm #33, #34, #35, #47.

## 1. Issue mẫu skill chọn để kiểm

Skill chọn 5 issue **tất định** theo các vai trò: điểm thấp nhất, trung vị dưới, điểm cao nhất, lệch xa trung vị, độ tin cậy thấp nhất.

PL được hỏi từng issue, mỗi issue 2 vòng: chọn mức độ (rất dễ / dễ / vừa / khó / rất khó), rồi chọn điểm cụ thể trong mức đó.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| #9 Test hợp đồng route-guard | Scope 1 × Complexity 1 → **1** (rất dễ) | **1** | Một test quét tĩnh các file `route.ts`, có danh sách cho phép. Phạm vi hẹp, logic đơn giản |
| #29 Tách danh sách 相対/せり, ẩn nút theo quyền | Scope 3 × Complexity 1 → **4** (dễ) | **4** | UI + lọc ở API (cắt qua 2 lớp), nhưng logic quyền chỉ là ẩn/hiện theo một permission |
| #56 Màn xem trước và nhập CSV thực thu | Scope 5 × Complexity 2 → **8** (vừa) | **8** | Trọn một luồng (màn + bảng batch + API + audit). Phần khó nhất là đọc CSV đã tách sang #55, nên không nâng lên mức khó |
| #13 Ràng buộc cặp kind ↔ basis | Scope 1 × Complexity 1 → **1** (rất dễ) | **1** | Một CHECK constraint. Đã kiểm trên DB thật: dữ liệu demo đều đúng cặp, không cần dọn trước |
| #17 Làm rõ Q-COM-03 | Scope 1 × Complexity 0 → **1** (rất dễ) | **1** | Chỉ soạn câu hỏi (đã có sẵn 3 phương án) và cập nhật spec. Thời gian chờ khách không tính vào SWP (PREMISE G5) |

**Vì sao giữ nguyên cả 5:**

- Với 4 issue kỹ thuật, lý do skill đưa ra trùng với những gì PL biết từ code prototype: đúng số lớp phải đụng, đúng chỗ khó.
- Issue duy nhất PL cân nhắc nâng điểm là #56: định dạng file kế toán chưa chốt có thể làm phải làm lại. PL quyết định không nâng, vì rủi ro đó đã nằm ở #55 (bảng ánh xạ cột cấu hình được) và đã được đưa vào phần rủi ro của báo cáo tiến độ.
- Do không có issue mẫu nào bị sửa, skill **không lan truyền** điều chỉnh nào sang các issue cùng nhóm.

## 2. Cách quy ra giờ

**Cách chọn:** dùng **quy ước đổi SWP ra giờ**, không ước giờ trực tiếp từng issue.

**Vì sao:**

- SWP đã chứa cả độ rộng (Scope) và độ khó (Complexity), lại được người chốt qua issue mẫu.
- Nếu ước giờ riêng cho từng issue, sẽ có thêm một nguồn sai lệch thứ hai không kiểm được.
- Một hệ số chung giúp đối chiếu với velocity của Sprint 1 về sau.

**Quy tắc:**

| Quy tắc | Áp dụng |
|---|---|
| **1 SWP = 3 giờ công** (một người, 6 giờ tập trung/ngày, đã gồm code + test + tự review) | Mọi issue lá, kể cả issue làm rõ |
| Giờ của epic / story = **tổng giờ của issue con** | Không tính lại từ SWP tổng của container |
| Không cộng giờ chờ khách, giờ review PR của người khác, giờ họp sprint | Các phần này nằm trong quỹ giờ chung của sprint (PREMISE G6) |

**Cơ sở chọn hệ số 3.** PL hiệu chỉnh trên 3 issue mẫu đã chốt:

| Issue | SWP | Giờ thực tế PL ước | Quy đổi |
|---|---|---|---|
| #13 | 1 | ~3 giờ: viết CHECK, kiểm dữ liệu demo, test 4 cặp | 1 × 3 = 3 giờ ✓ |
| #29 | 4 | ~1,5–2 ngày | 4 × 3 = 12 giờ ✓ |
| #56 | 8 | ~3–4 ngày FE + BE | 8 × 3 = 24 giờ, sát cận dưới |

**Áp dụng nhất quán:**

- Script `tools/write_swp_to_project.py` ghi `Giờ ước lượng = SWP × 3` cho cả 65 item trên Project, trong một lần chạy.
- Không có ngoại lệ nhập tay.

**Kiểm chéo với Sprint 1.**

- Đội đạt 54 SWP trong 10 ngày, tương đương 162 giờ quy đổi.
- Năng lực danh nghĩa của 4 người làm trực tiếp (BE-1, BE-2, FE-1, QA-1) là 240 giờ.
- Ở mức cả đội, 162 giờ thấp hơn 240 giờ: một phần năng lực đã dùng cho việc dựng môi trường test DB, việc này không nằm trong issue nào.
- Nhưng tính theo từng người thì kết quả ngược lại. BE-1 xong 30 SWP, quy ra khoảng 90 giờ, vượt quỹ 60 giờ.
- Hai cách giải thích:
  - các việc DB mà BE-1 đã quen từ LAB-2 được ước dư;
  - BE-1 làm thêm giờ.
- Giữ hệ số 3 cho đến hết Sprint 2, hỏi lại giờ thực tế trong buổi retro (rủi ro R4 trong `progress-report.md`). Lý do: mới có 1 sprint dữ liệu.

## 3. Tổng theo epic

| Epic | Số issue (lá) | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 E1 Nền tảng dữ liệu và an toàn thay đổi | 9 | 36 | 108 | Nhiều việc khóa dòng và transaction (#5 = 6 SWP) |
| #12 E2 Tư cách tham gia 許可 / 承認 | 5 | 18 | 54 | #14 (rpc đổi trạng thái có khóa) = 6 SWP |
| #18 E3 Nhập giao dịch 相対 (luồng chính) | 7 | 28 | 84 | `create_trade` (#20) = 6 SWP |
| #27 E4 Xác nhận và hủy giao dịch | 3 | 12 | 36 | Phần khóa dòng đã nằm ở E1 |
| #31 E5 Sửa giao dịch sau khi chốt | 6 | 24 | 72 | 3 issue sửa lỗi prototype (#33–#35) |
| #38 E6 Đối soát và chốt ngày | 6 | 25 | 75 | |
| #46 E7 完納奨励金 | 11 | 37 | 111 | **Epic lớn nhất.** Tách theo từng biến, xem `task-breakdown.md` §3 |
| #59 E8 Phiên bản tỷ lệ 業務規程 | 6 | 23 | 69 | |
| **Tổng** | **53** | **203** | **609** | ≈ 87 người-ngày (7 giờ/ngày) |

## 4. So với estimate LAB-1

LAB-1 ước phần phát triển theo feature: size S/M/L/XL quy ra 2/4/7/12 người-ngày, cộng 25 người-ngày nền tảng, 1 người-ngày = 7 giờ. Bảng dưới chỉ so phần chức năng mà backlog LAB-5 có đụng tới.

| Phần (chức năng / epic) | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| Nền tảng ↔ E1 | 25 MD = 175 giờ | 108 giờ | −67 giờ | Prototype LAB-2 đã có auth, layout, wrapper quyền. LAB-5 chỉ còn phần sửa và gia cố mà LAB-4 phát hiện (đánh số, khóa, audit, RLS) |
| F02 Tham gia ↔ E2 | 29 MD = 203 giờ | 54 giờ | −149 giờ | SCR-101/102/105 đã chạy. Còn ràng buộc DB, rpc đổi trạng thái, form theo cơ sở pháp lý. Cảnh báo hết hạn và RPT-03 đã có |
| F04 相対 + F05 せり ↔ E3 + E4 | 42 MD = 294 giờ | 120 giờ | −174 giờ | Nhập và xác nhận đã chạy ở prototype. LAB-5 làm lại phần nguyên tử, idempotency, UI bàn phím. せり dùng chung màn hình (ADR-0007), nên LAB-1 đếm F05 riêng là thừa |
| F07 Sửa ↔ E5 | 26 MD = 182 giờ | 72 giờ | −110 giờ | Luồng đảo / xác nhận lại đã có. Còn các lỗi race và truy vết mà review LAB-4 chỉ ra |
| F08 Đối soát ↔ E6 | 26 MD = 182 giờ | 75 giờ | −107 giờ | Chưa tính phần khiếu nại (F08-05), do LAB-4 hoãn thiết kế |
| F09 奨励金 + phần nhập thực thu của F12 ↔ E7 | 25 + ~8 MD ≈ 231 giờ | 111 giờ | −120 giờ | Hàm tính đã có và có unit test. **Phần tăng** so với cách nghĩ ở LAB-1 là chốt kỳ và chênh lệch sau chốt (#52, #53), cùng bộ vector (#57). Các phần này chỉ lộ ra khi thiết kế (PREMISE S3, S4) |
| F10 Phiên bản tỷ lệ ↔ E8 | 19 MD = 133 giờ | 69 giờ | −64 giờ | Màn và API đã có. Còn luật đếm (PREMISE S1) và các race H5/H6 |

**Nhận xét.**

- LAB-5 thấp hơn LAB-1 ở mọi phần. Lý do: LAB-1 ước **làm mới toàn bộ**, còn LAB-5 là **phần còn thiếu** sau khi đã có prototype chạy thật, đối chiếu với thiết kế LAB-4.
- Phần chênh **không** có nghĩa là LAB-1 ước dư. Các chức năng LAB-1 có mà backlog này chưa chia (F01 MFA, F03, F06, F11, F13, F15, F16, F18…) vẫn còn nguyên, xem `task-breakdown.md` §2.
- Muốn so sánh công bằng cho cả dự án thì phải cộng công đã bỏ ra ở LAB-2 với backlog LAB-5 và các phần chưa chia.
