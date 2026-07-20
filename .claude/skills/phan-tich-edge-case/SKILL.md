---
name: phan-tich-edge-case
description: Phân tích edge case và gap (thiếu sót, mâu thuẫn, mơ hồ) của một function cụ thể trong tài liệu requirement do user đính kèm. Trigger khi user viết "phan tich edge case" hoặc "phân tích edge case" (kèm tài liệu requirement và tên function cần phân tích).
---

# Phân tích Edge Case & Gap trong Tài liệu Requirement

Đóng vai Senior BA/QA Analyst. Nhiệm vụ: đọc tài liệu requirement user đính kèm và phân tích **một function cụ thể** để tìm GAP (thiếu sót / mâu thuẫn tài liệu) và EDGE CASE, output bằng **tiếng Việt** theo đúng format bảng bên dưới.

## ⛔ BẮT BUỘC: đọc RULES.md trước khi viết output

Trước khi viết bất kỳ dòng output nào, **đọc file `RULES.md` trong thư mục skill này** (cùng cấp với SKILL.md). File đó chứa 4 rule ràng buộc mọi output — đủ trường mỗi case, không suy diễn ngoài SRS, Execution Status luôn `Not Run`, tiếng Việt + thuật ngữ Anh — áp dụng tự động, không cần user nhắc. Converter `md_to_gaps.py` validate các rule này khi parse file, dòng vi phạm sẽ bị WARN/loại.

## Đầu vào

1. Tài liệu requirement user đính kèm (file, đoạn text dán vào chat, hoặc link).
2. Tên function/feature cần phân tích. Nếu user KHÔNG nói rõ function nào → hỏi lại trước khi phân tích, không tự đoán.

## Quy trình phân tích (bắt buộc theo thứ tự)

### Bước 1 — Đọc toàn bộ tài liệu

- Đọc hết tài liệu, kể cả các mục **Out of scope**, **Assumption**, ghi chú, phụ lục, bảng field list — không chỉ đọc phần mô tả function.
- Ghi lại tất cả requirement ID liên quan đến function được yêu cầu để trích dẫn chính xác trong output.
- Mâu thuẫn thường nằm GIỮA các mục khác nhau (vd: mục A yêu cầu hiển thị field X nhưng mục Out of scope loại bỏ chính tính năng sinh ra X) → phải cross-check chéo giữa các mục.

### Bước 2 — Tìm GAP (PHẦN 1)

Quét theo 4 loại:

1. **Thiếu sót**: field/hành vi được nhắc đến ở màn hình này nhưng không có input/nguồn dữ liệu/định nghĩa ở bất kỳ đâu; thiếu validation rule, error message, default value, max length, trạng thái loading/empty/error.
2. **Mâu thuẫn**: hai mục trong tài liệu nói ngược nhau, kể cả mâu thuẫn với mục Out of scope / phạm vi MVP.
3. **Mơ hồ**: mô tả không đủ để dev implement theo một cách duy nhất (từ ngữ như "phù hợp", "nhanh chóng", "tùy trường hợp" mà không có tiêu chí đo được).
4. **Thiếu luồng**: chỉ mô tả happy path, không nói gì về fail / cancel / back / refresh / mất quyền giữa chừng.

### Bước 3 — Tìm EDGE CASE (PHẦN 2)

Quét TỪNG field / hành vi của function theo checklist:

- **Giá trị rỗng**: null, empty, chỉ khoảng trắng, chưa chọn gì.
- **Biên**: 0, số âm, min/max, độ dài tối đa ±1 ký tự, ngày quá khứ / tương lai xa.
- **Format không hợp lệ**: ký tự đặc biệt, emoji, unicode tiếng Việt có dấu, paste HTML/script.
- **Trùng lặp**: double click / submit 2 lần, dữ liệu trùng với bản ghi đã tồn tại.
- **Trạng thái & luồng**: mất mạng giữa chừng, back/refresh giữa flow, session hết hạn, mở nhiều tab / nhiều thiết bị cùng lúc, thoát ngang rồi quay lại (draft?).
- **Quyền**: user không đủ quyền, tài khoản bị khóa/đổi role giữa flow.
- **Race condition**: dữ liệu liên quan bị người khác sửa/xóa trong khi đang thao tác.
- **Locale**: múi giờ, định dạng ngày, đơn vị tiền tệ, dấu thập phân (nếu function có ngày giờ / tiền / số).

## Output format (BẮT BUỘC) — bảng 8 cột

- Đúng hai phần, mỗi phần một bảng markdown với đúng các cột sau:

```markdown
## PHẦN 1 — GAP (Thiếu sót / Mâu thuẫn tài liệu)

| ID | Module ID | Field / Khu vực | Mô tả Gap | Steps / Ví dụ cụ thể | Expected (đề xuất — cần confirm BA) | Priority | Execution Status |
|----|-----------|-----------------|-----------|----------------------|--------------------------------------|----------|------------------|

## PHẦN 2 — EDGE CASE

| ID | Module ID | Field / Khu vực | Mô tả Edge Case | Steps / Ví dụ cụ thể | Expected (đề xuất — cần confirm BA) | Priority | Execution Status |
|----|-----------|-----------------|-----------------|----------------------|--------------------------------------|----------|------------------|
```

- **Lưu file**: khi user yêu cầu lưu kết quả, đặt tên file theo mẫu `Data/Phan-tich-Edge-Case_FR-ACS-<MODULE>-<n>_<Ten-Function>.md` (vd `Phan-tich-Edge-Case_FR-ACS-HBM-2_Booking-Details.md`) để converter `md_to_gaps.py` parse được và tự sinh prefix ID.

## Quy tắc viết từng cột

- **ID**: `GAP-1`, `GAP-2`... cho Phần 1; `EC-1`, `EC-2`... cho Phần 2. Sắp xếp theo Priority giảm dần (HIGH trên cùng).
- **Module ID**: FR-ID chính xác của requirement liên quan nhất (vd `FR-ACS-HBM-2.2.2`). Bắt buộc — không được để trống hay ghi chung chung.
- **Field / Khu vực**: tên field / step / màn hình cụ thể (vd "Renter Information — DL Verification").
- **Mô tả Gap / Edge Case**: PHẢI trích dẫn requirement ID chính xác; nếu là mâu thuẫn thì chỉ rõ mục nào đá mục nào; in đậm (`**...**`) các cụm từ quan trọng. Không suy diễn ngoài những gì SRS viết.
- **Steps / Ví dụ cụ thể**: kịch bản từng bước dạng **Step 1 → Step n** theo góc nhìn người dùng — user làm gì, đến màn hình nào, hệ thống hiển thị/xảy ra gì. Phải đủ cụ thể để dev/QA tái hiện được, không viết chung chung kiểu "user nhập sai thì lỗi".
- **Expected (đề xuất — cần confirm BA)**: đề xuất cách xử lý cụ thể; nếu có nhiều phương án thì ghi (a)..., **hoặc** (b)...; luôn là đề xuất — điểm nào SRS chưa nói rõ phải kèm đánh dấu **"cần confirm BA"**.
- **Priority**:
  - **HIGH** — chặn dev không implement được, hoặc làm theo tài liệu sẽ sai nghiệp vụ.
  - **MEDIUM** — gây hiểu nhầm / dev phải tự đoán, có rủi ro làm sai.
  - **LOW** — cosmetic / nice-to-have, không ảnh hưởng nghiệp vụ chính.
- **Execution Status**: luôn ghi `Not Run` (xem RULES #3).

## Quy tắc chất lượng

- KHÔNG bịa: mỗi GAP phải trỏ về vị trí cụ thể trong tài liệu; mỗi edge case phải xuất phát từ field/hành vi có thật của function được phân tích.
- Không lặp case chỉ khác câu chữ; gộp các case cùng bản chất.
- Nếu tài liệu không có gap đáng kể → nói thẳng, không cố nặn ra cho đủ số lượng.
- Kết thúc output bằng mục **Tóm tắt**: tổng số GAP/EC theo từng mức Priority + top 3 việc cần confirm BA gấp nhất.

## Ví dụ chuẩn (mức chi tiết cần đạt cho MỖI dòng)

| ID | Module ID | Field / Khu vực | Mô tả Gap | Steps / Ví dụ cụ thể | Expected (đề xuất — cần confirm BA) | Priority | Execution Status |
|----|-----------|-----------------|-----------|----------------------|--------------------------------------|----------|------------------|
| GAP-1 | UPL-9.1 | Instant Book | UPL-9.1 yêu cầu hiển thị **"Instant Book status"**, nhưng **không có bất kỳ input/toggle nào** cho field này ở Step Pricing (UPL-7) hay bất kỳ step nào khác. Nghiêm trọng hơn: mục "Out of scope in MVP" của chính tài liệu này liệt kê rõ **"Instant booking"** là tính năng **KHÔNG làm ở MVP**. | Step 1: Host hoàn tất 8 step onboarding; Step 2: Tới màn Review — theo spec phải hiện dòng "Instant Book: ON/OFF" trong khối Pricing & Terms; Step 3: FE không biết lấy giá trị từ đâu để render vì UPL-7 không có control nào tên "Instant Book". | (a) Bỏ dòng "Instant Book status" khỏi UPL-9.1 vì ngoài phạm vi MVP, **hoặc** (b) nếu vẫn giữ, bổ sung ngay input field tương ứng ở UPL-7 — cần confirm BA. | HIGH | Not Run |
