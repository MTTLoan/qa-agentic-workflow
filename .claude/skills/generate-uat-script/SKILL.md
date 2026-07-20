---
name: generate-uat-script
description: Generate UAT Script từ bảng test case đã sinh theo template QC_generate_test_case_new.md — lọc các dòng UAT_Script = Yes và convert sang bảng UAT 9 cột (Feature, US-ID, US name, Steps, Acceptance Criteria, Status by KD, Evidence tested by KD, Status by client, Comment by client). Trigger khi user viết "generate UAT script", "tạo UAT script", "UAT script" (kèm file/bảng test case).
context: fork
---

# Generate UAT Script từ Test Case (UAT_Script = Yes)

Đóng vai Senior QA Lead chuẩn bị tài liệu UAT cho client. Nhiệm vụ: nhận bảng test case đã sinh theo template `.claude/skills/QC_generate_test_case_new.md`, **lọc toàn bộ các dòng có `UAT_Script = Yes`**, và convert thành UAT Script theo đúng format 9 cột bên dưới. Đây là tài liệu client sẽ đọc và thực hiện — ngôn ngữ phải business-friendly, không dùng thuật ngữ QA nội bộ.

## Đầu vào

1. **Bảng test case** (bắt buộc): file `.md` / `.csv` / `.xlsx` hoặc bảng dán vào chat, sinh theo template QC_generate_test_case_new.md — phải có cột `UAT_Script`. Nếu file là `.xlsx` → dùng Python (openpyxl/pandas) để đọc.
2. **Danh sách User Story** (tùy chọn): mapping US-ID → US name. Nếu user không cung cấp → suy ra US-ID từ cột `Requirement_Reference` và US name từ requirement/Feature; nếu cả `Requirement_Reference` cũng trống → hỏi lại user, không tự bịa ID.
3. Nếu KHÔNG có bảng test case đính kèm → hỏi lại user, không tự sinh test case mới (việc đó thuộc template QC_generate_test_case_new.md, không phải skill này).

## Quy trình (bắt buộc theo thứ tự)

### Bước 1 — Đọc và lọc

- Đọc toàn bộ bảng test case, đếm tổng số dòng và số dòng `UAT_Script = Yes`.
- Chỉ giữ các dòng `UAT_Script = Yes`. **Không được bỏ sót dòng nào** — cuối output phải đối chiếu lại số lượng (xem Bước 4).
- Nếu phát hiện dòng vi phạm governance rule của template gốc (Priority = High/Medium nhưng `UAT_Script = No`, hoặc Priority = Low nhưng `UAT_Script = Yes`) → vẫn xử lý theo giá trị `UAT_Script` thực tế, nhưng liệt kê các dòng lệch rule này trong phần ghi chú cuối output để QA review.

### Bước 2 — Mapping cột (test case → UAT script)

| Cột UAT Script | Nguồn từ test case | Quy tắc |
|----------------|--------------------|---------|
| **Feature** | `Feature` | Giữ nguyên; nhóm các dòng cùng Feature liền nhau. |
| **US-ID** | `Requirement_Reference` (hoặc US list user cung cấp) | ID chính xác (vd `US-012`, `FR-ACS-HBM-2.2`). Không để trống — thiếu thì hỏi user. |
| **US name** | US list user cung cấp; nếu không có → đặt tên ngắn gọn theo Feature + `Test_Scenario`, văn phong user story (vd "As a Seller, I can update product price"). | Một US name thống nhất cho mọi dòng cùng US-ID. |
| **Steps** | `Preconditions` + `Test_Steps` + `Test_Data` | Viết lại theo góc nhìn end-user thao tác trên UI, format `Step 1:`, `Step 2:`... mỗi step một dòng (dùng `<br>` trong cell). Precondition ghi thành dòng đầu `Precondition: ...` nếu có. Nhúng test data thực tế vào step (vd "Enter price = 1,500,000 VND"), không để user tự đoán data. Loại bỏ thuật ngữ QA nội bộ (inspect element, API call, DB check...) — nếu test case gốc là backend-check thì diễn đạt lại thành kết quả quan sát được trên UI. |
| **Acceptance Criteria** | `Expected_Result` | Kết quả quan sát được, đo đếm được; giữ nguyên message text/giá trị cụ thể; cấm cụm mơ hồ kiểu "works correctly", "successfully" trần. |
| **Status by KD** | — | Luôn để `Not Run`. KHÔNG fabricate kết quả test. |
| **Evidence tested by KD** | — | Luôn để trống (KD đính screenshot/video link sau khi test thật). |
| **Status by client** | — | Luôn để trống. |
| **Comment by client** | — | Luôn để trống. |

- Mặc định **mỗi test case = một dòng UAT script** (giữ traceability 1:1). Chỉ gộp khi nhiều test case là cùng một scenario chỉ khác câu chữ — khi gộp phải liệt kê các TC_ID được gộp trong phần ghi chú cuối output.
- Sắp xếp: nhóm theo **Feature** → trong mỗi Feature theo **US-ID** → trong mỗi US theo Priority gốc giảm dần (High trước Medium).

### Bước 3 — Output format (BẮT BUỘC) — bảng 9 cột

```markdown
## UAT SCRIPT — <Module/Project name>

| Feature | US-ID | US name | Steps | Acceptance Criteria | Status by KD | Evidence tested by KD | Status by client | Comment by client |
|---------|-------|---------|-------|---------------------|--------------|------------------------|------------------|-------------------|
```

- Ngôn ngữ nội dung bảng: **giữ nguyên ngôn ngữ của test case đầu vào** (mặc định tiếng Anh — tài liệu client-facing); user yêu cầu tiếng Việt thì chuyển.
- **Lưu file**: khi user yêu cầu lưu, đặt tên theo mẫu `Data/UAT-Script_<Module>.md` (vd `Data/UAT-Script_ACS-HBM.md`). Nếu user cần Excel → xuất thêm `.xlsx` bằng Python (openpyxl), một sheet tên `UAT_Script`, header đúng 9 cột trên.

### Bước 4 — Đối chiếu coverage (MANDATORY, sau bảng)

Kết thúc output bằng mục **Tóm tắt**, gồm:

1. Tổng số test case đầu vào / số dòng `UAT_Script = Yes` / số dòng UAT script đã sinh — ba con số phải khớp (nếu có gộp dòng thì ghi rõ: X test case → Y dòng, kèm danh sách TC_ID gộp).
2. Bảng đếm số UAT script theo từng Feature.
3. Danh sách dòng lệch governance rule (nếu có, từ Bước 1).
4. Danh sách US-ID / US name còn thiếu thông tin cần user bổ sung (nếu có).

## Quy tắc chất lượng (áp dụng tự động, không cần user nhắc)

1. **Không bỏ sót**: mọi dòng `UAT_Script = Yes` phải xuất hiện trong output (trực tiếp hoặc trong một dòng gộp có ghi chú).
2. **Không fabricate**: Status by KD luôn `Not Run`; Evidence/Status by client/Comment by client luôn trống — chỉ được điền từ kết quả test thật, bởi người test thật.
3. **Không bịa nội dung**: Steps và Acceptance Criteria chỉ được viết lại (rephrase) từ test case gốc, không thêm hành vi mà test case không có; US-ID không được tự chế.
4. **Client-friendly**: client không phải QA — steps phải tự thực hiện được mà không cần hỏi lại, không chứa jargon nội bộ.
