# Guideline — QA Agentic Workflow

> Dành cho QA/BA team. Đọc 10 phút là chạy được. Cập nhật: 2026-07-19.

## 1. Đây là gì?

Bộ skill Claude Code tự động hóa quy trình QA từ tài liệu requirement: đưa **BRD/SRS** vào, nhận về **3 deliverable** chuẩn format của team, lưu trong thư mục `Data/`.

```
BRD/SRS (đặt trong Data/)
   │
   ▼
/qa-workflow  (orchestrator — tự điều phối 3 bước bên dưới)
   │
   ├─ [1] risk-analysis        → Data/Risk-Analysis_<Module>.md   (bảng RISK + bảng GAP)
   ├─ [2] generate-test-case   → Data/Test-Cases_<Module>.md      (test case 18 cột Excel-ready)
   ├─ [3] generate-uat-script  → Data/UAT-Script_<Module>.md      (UAT script 9 cột cho client)
   ├─ [4] export Excel          → Data/QA-Deliverables_<Module>.xlsx  (1 file, 3 sheet)
   └─ [5] Final Report ngay trong chat (số liệu, traceability, việc cần confirm BA)
```

Điểm mấu chốt: **các bước nối nhau bằng file trong `Data/`** — risk HIGH ở bước 1 bắt buộc có test case phủ ở bước 2; UAT script bước 3 lọc từ các test case có `UAT_Script = Yes` của bước 2.

## 2. Chuẩn bị (1 lần duy nhất)

1. Mở project `QA-fullflow` bằng Claude Code (VS Code extension hoặc CLI đều được).
2. Copy file BRD/SRS của dự án vào thư mục `Data/`. Nhận `.docx`, `.md`, `.pdf`, hoặc text dán thẳng vào chat.
3. Mở **session chat mới** — skill chỉ được nạp khi session bắt đầu. Nếu vừa pull skill mới về mà gõ không thấy chạy → mở session mới là hết.

Ví dụ hiện tại trong repo đã có sẵn: `Data/[Internal] Arc Share - Software Requirement Specification.docx`.

## 3. Chạy full pipeline

Gõ vào chat (kèm tên file trong `Data/`):

```
QA workflow cho file "Data/[Internal] Arc Share - Software Requirement Specification.docx", module ArcShare
```

Hoặc gọi trực tiếp: `/qa-workflow` rồi mô tả file. Có thể kèm thêm context nếu muốn kết quả sát hơn (không bắt buộc — thiếu thì agent tự suy và ghi rõ Assumption):

```
QA workflow cho file "Data/[Internal] Arc Share - Software Requirement Specification.docx"
- Module: ArcShare
- Product Type: Web
- Environment: UAT
- User Roles: Admin, Member
- Feature Size: Major
```

**Thời gian chạy**: vài phút (bước sinh test case là lâu nhất — 40–120 case). Cứ để agent chạy, không cần bấm gì thêm. Agent chỉ hỏi lại đúng 1 trường hợp: quên đính kèm/chỉ đường dẫn BRD.

**Kết quả nhận được**:

| Bước | File output | Nội dung |
|------|-------------|----------|
| 1 | `Data/Risk-Analysis_ArcShare.md` | Bảng RISK + bảng GAP (7 cột), sắp theo Priority, kèm Tóm tắt |
| 2 | `Data/Test-Cases_ArcShare.md` | Test case 18 cột theo template `QC_generate_test_case_new.md`, kèm clarification questions |
| 3 | `Data/UAT-Script_ArcShare.md` | UAT script 9 cột (Feature, US-ID, US name, Steps, Acceptance Criteria, Status by KD, Evidence tested by KD, Status by client, Comment by client) |
| 4 | `Data/QA-Deliverables_ArcShare.xlsx` | **File Excel hợp nhất 3 sheet** (`Risks`, `Test_Cases`, `UAT_Script`) — bản dùng để gửi client / import vào test management tool. Sheet Risks gộp cả RISK + GAP, phân biệt bằng cột `Type`. |
| 5 | Report trong chat | Số liệu tổng, traceability check, top 3–5 việc cần confirm BA |

## 4. Chạy lẻ từng bước (khi không cần cả pipeline)

Mỗi skill đứng độc lập được — dùng khi chỉ cần 1 deliverable, hoặc chạy lại 1 bước sau khi sửa input:

| Cần gì | Gõ gì | Input cần có |
|--------|-------|--------------|
| Chỉ phân tích risk/gap | `Risk Analysis` + file BRD/SRS | BRD/SRS |
| Chỉ sinh test case | `generate test case` + file requirement | BRD/SRS (kèm file Risk-Analysis nếu có → test case sẽ phủ risk HIGH) |
| Chỉ sinh UAT script | `generate UAT script` + file test case | File test case có cột `UAT_Script` |
| Chỉ xuất lại Excel (sau khi sửa tay file .md) | `xuất lại Excel cho module ArcShare` — hoặc tự chạy: `python .claude/skills/qa-workflow/scripts/export_excel.py --module ArcShare` | 3 file `.md` trong `Data/` |
| Phân tích sâu 1 function | `phân tích edge case` + tên function + tài liệu | SRS + tên function cụ thể |
| Review feedback client | `phân tích feedback` + file feedback | File feedback + SRS |

Ví dụ hay gặp — client/BA sửa requirement, chỉ cần sinh lại UAT script sau khi đã cập nhật test case:

```
generate UAT script từ file Data/Test-Cases_ArcShare.md
```

## 5. Quy tắc BẮT BUỘC phải hiểu trước khi dùng output

1. **Mọi status đều là `Not Run` / để trống khi vừa sinh ra.** `Status by KD`, `Evidence tested by KD`, `Status by client`, `Comment by client`, `Execution Status` — agent KHÔNG BAO GIỜ điền kết quả test, và **member cũng không được điền tay nếu chưa test thật**. Chỉ cập nhật từ kết quả chạy thật, kèm evidence thật.
2. **"Cần confirm BA" nghĩa là chưa chốt.** Mọi dòng Expected có đánh dấu này là **đề xuất của agent**, không phải requirement — phải mang đi confirm với BA/client trước khi test theo. Đừng coi output là chân lý.
3. **Output là bản draft chất lượng cao, không phải bản final.** Trách nhiệm review vẫn thuộc về QA: đọc lại bảng, xóa case không hợp ngữ cảnh dự án, bổ sung case đặc thù nghiệp vụ mà tài liệu không viết ra. Agent chỉ biết những gì có trong BRD.
4. **Không sửa format cột** của 3 file output (thêm/bớt/đổi tên cột) — format là chuẩn chung của team để import Excel và trace giữa các file. Cần đổi format → sửa trong skill (báo người quản lý skill), không sửa tay từng file.
5. **File output bị ghi đè khi chạy lại** cùng module. Muốn giữ bản cũ → đổi tên/di chuyển trước khi chạy lại (vd `Test-Cases_ArcShare_v1.md`).

## 6. Checklist trước khi gửi deliverable đi

- [ ] Đã đọc lại toàn bộ bảng, xóa/sửa case không đúng ngữ cảnh dự án
- [ ] Các mục "cần confirm BA" đã được hỏi BA (đưa vào file Clarification Questions gửi client)
- [ ] Risk HIGH nào cũng có test case phủ (xem bảng traceability trong report cuối)
- [ ] Số dòng UAT script khớp số test case `UAT_Script = Yes`
- [ ] Mọi status vẫn là `Not Run` / trống (chưa test thì không có Pass/Fail)
- [ ] Đã mở file `QA-Deliverables_<Module>.xlsx` kiểm tra nhanh cả 3 sheet trước khi gửi
- [ ] Nếu có sửa tay file `.md` sau khi pipeline chạy xong → đã xuất lại Excel để 2 bản đồng bộ (xem mục 4)

## 7. Troubleshooting

| Hiện tượng | Nguyên nhân & cách xử lý |
|------------|--------------------------|
| Gõ "QA workflow" nhưng agent không chạy pipeline | Skill chưa được nạp — mở session chat mới. Kiểm tra thư mục `.claude/skills/qa-workflow/` có tồn tại không. |
| Pipeline dừng giữa chừng, báo bước X fail | Đây là chủ đích (không cho chạy tiếp bằng dữ liệu bịa). Đọc lý do agent báo, sửa input, rồi yêu cầu chạy lại từ đúng bước đó — các file đã sinh vẫn còn nguyên. |
| Test case ra ít hơn 40/60 case | Template quy định volume tối thiểu theo Feature Size. Nói agent: "chưa đạt volume rule, bổ sung cho đủ" — hoặc khai báo lại `Feature Size` cho đúng. |
| Agent đọc không được file `.docx` | Yêu cầu agent convert: nó sẽ dùng Python đọc docx. Nếu vẫn lỗi → export BRD ra `.md`/`.pdf` rồi bỏ vào `Data/`. |
| Bước xuất Excel báo thiếu `openpyxl` | Chạy `python -m pip install openpyxl`. Nếu pip báo `No module named pip` (gặp trên máy cài Python ở root ổ đĩa, vd `D:\`): chạy trước `$env:PYTHONPATH='D:\Lib\site-packages'` rồi cài lại. Excel fail thì 3 file `.md` vẫn đầy đủ nội dung — xuất lại sau được. |
| Muốn output tiếng Việt/tiếng Anh | Mặc định: Risk Analysis tiếng Việt; Test case & UAT script tiếng Anh (client-facing). Muốn khác → ghi rõ trong prompt, vd "UAT script viết tiếng Việt". |

## 8. Ai quản lý skill?

Toàn bộ skill nằm trong `.claude/skills/` của repo này:

```
.claude/skills/
├── qa-workflow/           # orchestrator pipeline
│   └── scripts/export_excel.py   # gom 3 file .md → 1 file .xlsx 3 sheet
├── risk-analysis/         # bước 1
├── generate-test-case/    # bước 2 (đọc template QC_generate_test_case_new.md lúc chạy)
├── generate-uat-script/   # bước 3
├── phan-tich-edge-case/   # phân tích sâu 1 function (độc lập)
├── phan-tich-feedback/    # review feedback client (độc lập)
└── QC_generate_test_case_new.md   # template test case — SỬA Ở ĐÂY nếu muốn đổi rule sinh test case
```

Muốn đổi rule (số cột, governance %, format...) → sửa file skill tương ứng rồi thông báo team, **không** tự chế prompt riêng lệch chuẩn. Có vấn đề về skill → liên hệ Helen (helen.phan@kyanon.digital).
