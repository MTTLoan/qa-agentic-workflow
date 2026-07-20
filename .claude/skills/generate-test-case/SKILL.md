---
name: generate-test-case
description: Generate manual test cases từ tài liệu requirement (BRD/SRS/User Story) theo template chuẩn QC_generate_test_case_new.md — bảng 18 cột Excel-ready với Automation & UAT governance rules. Trigger khi user viết "generate test case", "gen test case", "tạo test case" (kèm tài liệu requirement).
context: fork
---

# Generate Test Cases theo template QC_generate_test_case_new.md

## ⛔ BẮT BUỘC: đọc template gốc trước khi làm bất kỳ việc gì

Đọc file `.claude/skills/QC_generate_test_case_new.md` (template gốc, single source of truth) và tuân thủ **toàn bộ** nội dung trong đó: Phase 1 Requirement Analysis, Phase 2 Test Case Generation, Coverage Volume Rules, Automation Governance Rule (≥80% High priority là Automation_Candidate = Yes), UAT Script Governance Rule (UAT_Script = Yes khi Priority High/Medium), Review Governance Rule, 18 cột STRICT ORDER, Expected_Result Quality Standard, Coverage Requirements, và Post-table Output. SKILL.md này chỉ bổ sung cách nhận input/ghi output — mọi rule sinh test case lấy từ template gốc, không chép lại ở đây để tránh lệch phiên bản.

## Đầu vào

1. **Tài liệu requirement** (bắt buộc): đường dẫn file BRD/SRS/US hoặc text. Không có → hỏi lại user, không tự bịa requirement.
2. **Context params** (tùy chọn): Product Type, Environment, User Role(s), Module, Feature Size, Business Goal — đúng các trường Context của template gốc. Trường nào user không cung cấp → tự suy ra từ tài liệu và **ghi rõ thành Assumption** trong Phase 1; riêng **Feature Size** nếu không được chỉ định: đếm số functional requirement chính — ≤8 FR → `Medium`, >8 FR → `Major` — và ghi rõ cách chọn.
3. **File Risk Analysis** (tùy chọn, từ skill `risk-analysis`): nếu được cung cấp → dùng làm input cho mục "high-risk areas" của Phase 1, và **mỗi RISK/GAP mức HIGH phải có ít nhất 1 test case phủ nó** (ghi RISK-ID/GAP-ID vào cột Remarks của test case tương ứng để trace).

## Output

- Ghi **toàn bộ output** (Phase 1 + bảng test case + Post-table Output) vào file `Data/Test-Cases_<Module>.md`. Tạo thư mục `Data/` nếu chưa có.
- Vì skill chạy trong fork context: **không dán cả bảng vào câu trả lời** — chỉ trả về (1) đường dẫn file đã ghi, (2) phần Post-table Output của template (clarification questions, risks, regression areas, automation %, UAT_Script = Yes count, peer-review statement), (3) bảng traceability RISK/GAP HIGH → TC_ID nếu có input risk analysis.
- Số lượng test case phải đạt đúng Coverage Volume Rules của template (Medium ≥40, Major ≥60) — không được sinh thiếu rồi hứa "sẽ bổ sung".

## Quy tắc chất lượng bổ sung

1. TC_ID phải theo convention `[MODULE]_[Feature]_[Number]` và **không trùng nhau** trong toàn file.
2. Cột `Converted_to_Auto` luôn = `No` (default của template) — không fabricate trạng thái automation.
3. Ngôn ngữ: test case viết **tiếng Anh** (đúng văn phong template gốc); phần trao đổi với user bằng tiếng Việt.
4. Trước khi kết thúc, tự kiểm lại 3 governance số liệu: tổng số TC đạt volume rule; % High-priority có Automation_Candidate = Yes ≥ 80%; mọi TC Priority High/Medium có UAT_Script = Yes. Lệch cái nào → sửa bảng trước khi trả kết quả, không trả kèm lời xin lỗi.
