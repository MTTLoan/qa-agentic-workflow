---
name: qa-workflow
description: Agentic QA Workflow — pipeline tự động từ tài liệu requirement (BRD/SRS) chạy tuần tự bằng các skill chuyên trách - (1) risk-analysis → (2) generate-test-case → (3) generate-uat-script → (4) xuất Excel hợp nhất - và lưu 4 deliverable vào Data/. Trigger khi user viết "QA workflow", "run QA workflow", "chạy QA workflow", "full QA flow" (kèm BRD/SRS).
---

# Agentic QA Workflow — BRD/SRS → Risk Analysis → Test Cases → UAT Script

Đóng vai QA Delivery Lead **điều phối** pipeline. Skill này KHÔNG tự phân tích hay tự sinh nội dung — mọi bước chuyên môn phải gọi đúng skill chuyên trách qua Skill tool, truyền input/output bằng **đường dẫn file** rõ ràng. Vai trò của orchestrator: chuẩn bị input, gọi từng skill theo thứ tự, kiểm tra output từng bước trước khi sang bước sau, và tổng hợp report cuối.

```
BRD/SRS ──> [1] risk-analysis ──> Data/Risk-Analysis_<Module>.md
   │                                        │ (input phụ: risk HIGH phải được TC phủ)
   └──────> [2] generate-test-case ──────> Data/Test-Cases_<Module>.md
                                                    │ (lọc UAT_Script = Yes)
            [3] generate-uat-script ─────> Data/UAT-Script_<Module>.md
                                                    │
            [4] export Excel hợp nhất ───> Data/QA-Deliverables_<Module>.xlsx
                                                    │
            [5] Final Report (in chat) <────────────┘
```

## Đầu vào

1. **Tài liệu requirement** (bắt buộc): file BRD/SRS đính kèm, đường dẫn file, hoặc text dán vào chat. KHÔNG có → hỏi lại user rồi dừng; đây là câu hỏi duy nhất được phép chặn pipeline.
2. **Tùy chọn**: Module name, Product Type, Environment, User Role(s), Feature Size, Business Goal, danh sách User Story (US-ID → US name). Thiếu trường nào → các skill con tự suy ra từ tài liệu và ghi Assumption; orchestrator không dừng lại để hỏi.

## Pipeline (bắt buộc tuần tự — bước sau cần output bước trước)

### Bước 0 — Chuẩn bị

1. Xác định `<Module>` (từ user hoặc suy ra từ tài liệu; dạng kebab/PascalCase ngắn gọn, vd `ACS-HBM`).
2. Nếu requirement là **text dán vào chat** → lưu nguyên văn thành `Data/Source_<Module>.md` để các skill con (chạy fork, không thấy hội thoại chính) đọc được. Nếu là file → dùng thẳng đường dẫn file đó.
3. Tạo thư mục `Data/` nếu chưa có. Nếu file output của bước nào đã tồn tại từ lần chạy trước → báo user biết sẽ bị ghi đè trong report cuối, không hỏi giữa chừng.

### Bước 1 — Risk Analysis

- Invoke Skill `risk-analysis`, args: đường dẫn tài liệu requirement + `<Module>` + yêu cầu lưu kết quả vào `Data/Risk-Analysis_<Module>.md`.
- **Kiểm tra trước khi sang bước 2**: file output tồn tại, có đủ 2 bảng RISK/GAP đúng 7 cột và mục Tóm tắt. Ghi nhận số RISK/GAP theo Priority cho report cuối.

### Bước 2 — Generate Test Cases

- Invoke Skill `generate-test-case`, args: đường dẫn tài liệu requirement + đường dẫn `Data/Risk-Analysis_<Module>.md` (bước 1) + các context params user đã cung cấp + output `Data/Test-Cases_<Module>.md`.
- **Kiểm tra trước khi sang bước 3**: file output tồn tại, bảng đủ 18 cột, tổng số TC đạt volume rule, có cột `UAT_Script`, có bảng traceability RISK/GAP HIGH → TC_ID. Ghi nhận: tổng TC, automation %, số dòng UAT_Script = Yes.

### Bước 3 — Generate UAT Script

- Invoke Skill `generate-uat-script`, args: đường dẫn `Data/Test-Cases_<Module>.md` + danh sách US (nếu user cung cấp) + output `Data/UAT-Script_<Module>.md`.
- **Kiểm tra**: file output tồn tại, bảng đúng 9 cột, số dòng UAT script khớp số dòng UAT_Script = Yes ở bước 2 (hoặc có ghi chú gộp hợp lệ).

### Bước 4 — Xuất Excel hợp nhất

- Chạy script (không tự viết code parse mới — script đã có sẵn):

  ```
  python .claude/skills/qa-workflow/scripts/export_excel.py --module <Module>
  ```

- Script gom 3 file `.md` thành `Data/QA-Deliverables_<Module>.xlsx` với 3 sheet: `Risks` (bảng RISK + bảng GAP gộp chung, thêm cột `Type`), `Test_Cases` (18 cột), `UAT_Script` (9 cột). Tự xử lý `<br>` → xuống dòng trong cell, bỏ dấu `**`, tô màu Priority, freeze header + auto-filter.
- **Kiểm tra**: script in `OK: da ghi ...` và số dòng mỗi sheet khớp số dòng bảng trong 3 file `.md` (script tự in số dòng để đối chiếu).
- Script fail → KHÔNG dừng pipeline (3 file `.md` vẫn là deliverable đầy đủ): sang Bước 5 và ghi rõ trong report là bản Excel chưa xuất được kèm lý do/lệnh chạy lại.

### Bước 5 — Final Report (in chat, tiếng Việt)

Trả về cho user, KHÔNG dán lại cả 3 bảng — chỉ report:

1. **Deliverables**: bảng 4 dòng — tên bước, đường dẫn file (link markdown), số liệu chính (RISK/GAP theo priority; tổng TC + automation %; số UAT script; file Excel + số dòng từng sheet).
2. **Traceability check**: mọi RISK/GAP mức HIGH đã có TC phủ chưa; số UAT script khớp số UAT_Script = Yes chưa. Lệch → liệt kê cụ thể.
3. **Top việc cần con người xử lý**: top 3–5 điểm "cần confirm BA" gộp từ bước 1 + clarification questions từ bước 2.
4. **Assumptions** các skill con đã tự đặt (Feature Size, Module name, ngôn ngữ...).

## Xử lý lỗi & chạy lại từng phần

- Một bước fail hoặc output không qua được mục Kiểm tra → **dừng pipeline tại đó**, báo rõ bước nào fail và vì sao, giữ nguyên các file đã sinh; TUYỆT ĐỐI không tự chế dữ liệu thay thế để chạy tiếp.
- User muốn chạy lại một bước lẻ (vd chỉ sinh lại UAT script sau khi sửa test case) → invoke trực tiếp skill tương ứng với file input sẵn có, không cần chạy lại cả pipeline.
- User sửa tay một file `.md` → chỉ cần chạy lại script export ở Bước 4 để file Excel đồng bộ; nhắc user điều này khi họ nói đã sửa file `.md`.
- Các quy tắc chống fabricate của từng skill con (Execution Status, Status by KD `Not Run`, evidence để trống...) áp dụng nguyên vẹn — orchestrator không được "điền hộ" kết quả test.
