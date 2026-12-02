# AIDD LAB-5 — Backlog, GitHub Project và báo cáo tiến độ

| | |
|---|---|
| **Dự án** | Hệ thống vận hành chợ bán buôn thủy sản 産地市場 |
| **Mã học viên** | _(điền mã học viên)_ |
| **Đề** | Product A |

## 1. Tổng quan

- **Nguồn backlog.** Bộ thiết kế LAB-4 `specs/`, bản **v0.2**, nộp ngày **2026-12-01**. Gồm wireframe, architecture, 9 ADR, database diagram và basic design + detail design của 6 màn cốt lõi.
- **PREMISE.md có thay đổi so với LAB-4.** Thêm giả định cho các chỗ spec để ngỏ phát hiện khi chia task, và chốt các vấn đề LAB-4 còn để nhiều phương án. Xem [PREMISE.md](./PREMISE.md).
- **Quy mô backlog:** **8 epic**, 4 story, 53 issue lá (task và câu hỏi làm rõ). Tổng **203 SWP ≈ 609 giờ**.
- **Sprint giả lập đã chạy:** **Sprint 1**, ngày 2026-12-07 → 2026-12-18, 10 ngày làm việc.
  - Cam kết 68 SWP, xong 54 SWP (79%).
  - Sprint 2 đã xếp lịch, chưa chạy.

## 2. Link

| Mục | Link |
|---|---|
| Repo (public) | https://github.com/loctt-3634/aidd-lab5-fish-market |
| GitHub Project (public) | https://github.com/users/loctt-3634/projects/2 |
| Báo cáo HTML của skill chấm SWP | [`swp-report/sun-estimate-loctt-3634-project-2-20261202.html`](./swp-report/sun-estimate-loctt-3634-project-2-20261202.html) (tải về rồi mở bằng trình duyệt; file tự chứa, không cần mạng) |

**Kiểm tra truy cập không đăng nhập:**

- Repo, Project và trang issue đều trả HTTP 200 khi gọi không kèm token (2026-12-02).
- Đã mở thử bằng cửa sổ ẩn danh: ☐ _(học viên tự mở và đánh dấu trước khi nộp)_

## 3. Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này: tổng quan, link, cấu trúc, bảng spec → epic |
| `PREMISE.md` | Backlog khác LAB-4 ở đâu: spec thêm/bỏ/sửa, giả định bổ sung, hướng đã chốt |
| `task-breakdown.md` | Nguyên tắc chia task, bảng spec → issue, hạng mục chịu ràng buộc 完納奨励金, chỗ hở của spec LAB-4 |
| `estimate.md` | Issue mẫu skill chọn và kết quả chốt, cách quy ra giờ, tổng theo epic, so sánh với LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1: trạng thái, burndown, rủi ro trễ |
| `AI-report.md` | Cách dùng AI cho từng việc, cách review, điểm làm tốt và chưa tốt |
| `swp-report/` | Báo cáo HTML của skill `tkm:sun-estimate` (chấm Scope × Complexity → SWP) |
| `progress/` | Ảnh burndown Sprint 1 và số liệu theo ngày (`sprint1-daily.json`) |
| `tools/` | Script đã dùng để dựng backlog và Project: định nghĩa backlog (`backlog.py`), tạo issue và sub-issue, tạo Project và các trường, ghi SWP và giờ lên Project, giả lập Sprint 1. Kèm các file map số issue và id Project |

Không có thư mục `skills/`: bài dùng nguyên skill của bộ kit, không viết skill mới (xem AI-report §1).

## 4. Spec → epic

| Spec LAB-4 (mã / file) | Epic trên Project | Ghi chú |
|---|---|---|
| `architecture.md` §6–7, ADR-0002, ADR-0003, ADR-0009, BC-01/05/06/07, `03_共通仕様` §3, `database-diagram` §3 (DB-D3, D10, D16) | [#1 — E1 Nền tảng dữ liệu và an toàn thay đổi](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/1) | Có lỗi thật của prototype: mã số trùng sau 9.999 (BC-05) |
| BD/DD SCR-102 (+SCR-103), ADR-0005, FL-04, BC-02, DB-D1 | [#12 — E2 Tư cách tham gia 許可 / 承認](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/12) | **Ràng buộc đặc thù**: 2 cấp quyền pháp lý không gộp; luật gỡ tạm dừng theo loại |
| BD/DD SCR-301 (+SCR-311), ADR-0007, FL-01, BC-02, BC-03, DB-D11 | [#18 — E3 Nhập giao dịch 相対 — luồng chính](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/18) | 相対 chiếm 90% giá trị, nên được test sâu nhất. せり chỉ ghi kết quả |
| BD/DD SCR-302 (+SCR-312), DB-D12 | [#27 — E4 Xác nhận và hủy giao dịch](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/27) | Khóa dòng chống bán quá, kiểm tư cách lần 2 |
| BD/DD SCR-503 (+SCR-501/502), ADR-0004, FL-02, DB-D13 | [#31 — E5 Sửa giao dịch sau khi chốt](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/31) | Bút toán đảo -R / xác nhận lại -C, người xin ≠ người duyệt |
| BD/DD SCR-602 (+SCR-601), FL-02, DB-D6, D7, D14 | [#38 — E6 Đối soát và chốt ngày](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/38) | Không sửa ngày đã chốt; CSV kế toán có batch code |
| BC-04, BC-08, ADR-0006, FL-03, DD SCR-712 H3/H4, DB-D4, D5, `architecture` §4 IF-ACC-02 | [#46 — E7 完納奨励金 (tách theo từng biến nghiệp vụ)](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/46) | **Ràng buộc đặc thù của đề**: tách 11 issue lá, xem `task-breakdown.md` §3 |
| BD/DD SCR-712 (+SCR-711/713), ADR-0006, DB-D15 | [#59 — E8 Phiên bản tỷ lệ theo 業務規程](https://github.com/loctt-3634/aidd-lab5-fish-market/issues/59) | 業務規程 riêng của chợ: tối đa 4 lần/năm, người soạn ≠ người duyệt |
| PREMISE.md (LAB-5) dòng S1–S6, G1–G8 | Không tạo epic mới. Các issue bị ảnh hưởng được ghi trong cột cuối của PREMISE | Sửa spec và giả định mới phát sinh khi chia task |
