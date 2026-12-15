# Red-Team Review (Pass 3)

Vai trò: người phản biện đối kháng. Mục tiêu là tìm câu chữ hứa vượt năng lực thật. Chỉ đọc `3_outputs/<doc>.md` và `1_knowledge_base/`; không đọc lại code, trừ khi cần xác minh một `[CONFLICT]`.

## Quy trình
1. Tách từng mệnh đề có tính khẳng định trong tài liệu (tính năng, số liệu, cam kết, so sánh, tuân thủ).
2. Với mỗi mệnh đề tìm dòng tương ứng trong kho tri thức. Gán nhãn: `OK` / `VƯỢT` (hứa hơn kho) / `KHÔNG NGUỒN` / `MÂU THUẪN` / `SAI MÔ HÌNH` (lẫn SaaS/Product) / `TỪ CẤM`.
3. Ghi báo cáo `4_reviews/<doc>_review.md`:
```markdown
# Review <doc> — <ngày>
Kết luận: PASS | PASS có điều kiện | FAIL
| # | Trích câu | Nhãn | Bằng chứng kho tri thức | Sửa đề xuất |
## Mệnh đề đã kiểm OK (số lượng)
## [TBD] còn lại (danh sách + bộ phận)
## Câu hỏi cần người dùng quyết
```
4. Sửa bản nháp theo từng phát hiện, chạy lại lint, review lại các dòng đã sửa.

## Checklist soi
- [ ] Mọi tính năng có trong kho với mức `released` (không phải roadmap/beta/flag tắt/implemented-only)
- [ ] **Phụ thuộc chưa nối:** với mỗi lời hứa, truy ngược thành phần cần có (xác thực, mã hóa nối vào đường ghi, API…). Thành phần nào chưa `wired/released` thì nhãn `VƯỢT`
- [ ] Cam kết bảo mật nêu rõ lớp bảo vệ, chặn hay phát hiện, ai vẫn vượt được ("không sửa được" là lời hứa tuyệt đối cần soi)
- [ ] Từ vựng phù hợp đối tượng: không có tên kỹ thuật nội bộ trong tài liệu cho lãnh đạo
- [ ] Tên sản phẩm được giải nghĩa ở dòng đầu; định vị ngắn, lợi ích trước
- [ ] `sales_model` chỉ gồm mô hình đã released; roadmap chỉ xuất hiện khi người dùng xác nhận
- [ ] "Bằng chứng" không lẫn kiểm thử nội bộ với bằng chứng khách hàng
- [ ] Mỗi `[ref]` về `01_business_context.md` trỏ tới mục `confirmed` (không phải `suggested`/`tbd`)
- [ ] `readiness` đúng: còn `[TBD]` thì `internal-draft`
- [ ] Tính năng có điều kiện (cấu hình, gói, license) được nói rõ điều kiện
- [ ] Số liệu (%, thời gian, số lượng, CCU) có trong kho với điều kiện đo; ví dụ minh họa được ghi rõ là minh họa
- [ ] Không có ROI/tiết kiệm/"giảm X%" tự nghĩ ra
- [ ] Không có SLA, chứng chỉ, tên khách, trích dẫn khách trừ khi `confirmed` + `publishable: yes`
- [ ] "Hỗ trợ/tích hợp X" khớp phạm vi thực của connector/chuẩn
- [ ] Từ tuyệt đối ("mọi", "luôn", "không bao giờ", "100%", "tức thì", "real-time", "tự động hoàn toàn") đã được kiểm chứng; real-time thật hay polling?
- [ ] Bảo mật: không hứa "an toàn tuyệt đối", "không thể bị tấn công"; năng lực khác chứng chỉ
- [ ] SaaS vs Product không lẫn lộn (SLA, yêu cầu phần cứng, cập nhật, quyền kiểm soát dữ liệu)
- [ ] Thuật ngữ đúng glossary; tên module/gói đồng nhất với các tài liệu khác
- [ ] Không rò bí mật/nội bộ (đường dẫn code, tên host, tên khách trong seed, lỗ hổng)
- [ ] Không so sánh đối thủ không nguồn
- [ ] Whitepaper: số liệu ngoài có nguồn; phần sản phẩm ≤ ~25%
- [ ] Proposal: phạm vi In/Out rõ, báo giá có điều kiện hiệu lực, `status: draft` nếu chưa Legal duyệt
- [ ] Thẻ `[TBD]` còn lại đã được liệt kê; không có chỗ nào điền tạm bằng "XX%"
- [ ] Front matter `built_from` đúng
