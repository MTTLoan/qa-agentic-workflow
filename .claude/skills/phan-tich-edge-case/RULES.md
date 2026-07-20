# RULES ràng buộc mọi output — không cần nhắc

Áp dụng cho **mọi output phân tích requirement**: file `.md` lưu trong `Data/`, bảng trả lời trong chat, và comment post lên Google Docs. Các rule này có hiệu lực tự động — không cần nhắc lại trong prompt.

## Rule 1 — Mỗi case phải đủ trường

Mỗi dòng GAP/EC bắt buộc có đủ:

| Trường | Yêu cầu |
|--------|---------|
| **Module ID** | FR-ID chính xác (vd `FR-ACS-HBM-2.2.2`) — không để trống, không ghi chung chung |
| **Steps / Ví dụ cụ thể** | Kịch bản dạng Step 1 → Step n, đủ cụ thể để dev/QA tái hiện |
| **Expected** | Đề xuất xử lý cụ thể; nhiều phương án thì ghi (a)/(b) |
| **Priority** | HIGH / MEDIUM / LOW |
| **Execution Status** | Xem Rule 3 |

Thiếu bất kỳ trường nào → **không được output dòng đó**.

## Rule 2 — Không suy diễn ngoài SRS

- Mọi nhận định phải trỏ về FR-ID / đoạn text **có thật** trong tài liệu.
- Điểm tài liệu chưa nói rõ → không tự quyết, đánh dấu rõ **"cần confirm BA"** trong cột Expected.
- Không bịa requirement, không thêm giả định về hành vi hệ thống mà SRS không mô tả.

## Rule 3 — Execution Status luôn `Not Run`

- Đây là phân tích tài liệu, **chưa chạy test** — không fabricate kết quả thực thi.
- Mọi dòng đều ghi `Not Run`. Trạng thái Pass/Fail chỉ được cập nhật từ kết quả chạy thật, bởi người chạy thật.

## Rule 4 — Ngôn ngữ

- Phân tích viết **tiếng Việt**.
- Thuật ngữ kỹ thuật giữ **tiếng Anh**: field, input, toggle, validate, submit, error message, badge, payload...

---

## Cơ chế enforcement

| Lớp | Cách enforce |
|-----|--------------|
| Skill `phan-tich-edge-case` | SKILL.md bắt buộc đọc file này trước khi viết output; format bảng 8 cột chứa đủ các trường của Rule 1 |
| Converter `md_to_gaps.py` | Validate khi parse `Data/*.md`: Module ID phải là FR-ID hợp lệ, Mô tả/Steps/Expected không rỗng, Priority hợp lệ (vi phạm → WARN + loại dòng); Execution Status khác `Not Run` → WARN + ép về `Not Run` |
| `gaps.json` | Mọi entry mang `"execution_status": "Not Run"` |
