# Công thức lắp ráp tài liệu (`.gtm-docs/2_doc_recipes/mapping_rules.md`)

## Bảng ánh xạ

| Output | Đọc từ kho tri thức | Trích xuất | Khung & văn phong |
|---|---|---|---|
| `01_one_pager.md` (1–2 trang, ~400–600 từ) | `00`, `01`, `05`, phần FAB của `modules/` | Định vị 1 câu, 3–4 nỗi đau, 4–6 lợi ích, bằng chứng tin cậy, CTA | PAS + FAB, đọc lướt 30 giây |
| `02_pitch_deck.md` (10–15 slide) | `00`, `01`, `05`, toàn bộ `modules/`, tóm tắt `02` | Bài toán → cái giá của việc không đổi → giải pháp → tính năng theo module → khác biệt → bằng chứng → gói/giá | PAS + FAB, Action Title |
| `03_product_catalog.md` | `00`, `05`, tóm tắt mỗi `modules/`, `01` (gói) | Sơ đồ hệ sinh thái, mô tả ngắn từng module, ma trận nhu cầu – module, ma trận module – gói | So sánh, ma trận |
| `04_datasheet.md` | `02`, `03`, `04`, danh sách tính năng `modules/`, `05` | Thông số, yêu cầu hạ tầng (SaaS vs Product), bảo mật, tích hợp, giới hạn | Bảng chuẩn hóa, trung tính |
| `05_solution_proposal.md` | `04_datasheet` (đã duyệt), `00`, `01`, `deals/<khách>.md` | Executive Summary, hiện trạng, phạm vi In/Out, kiến trúc đề xuất, timeline, SLA, báo giá | SCQA + trang trọng |
| `06_whitepaper.md` | `01` (bài toán ngành), `02`, `03`, glossary | 75–80% phân tích vấn đề & mô hình chuẩn; 20–25% minh họa cách sản phẩm giải quyết | SCQA, khách quan, có nguồn trích dẫn |

## Thứ tự phụ thuộc
`04` → `01` → `03` → `02` → `06` → `05`. `05` dùng `04` làm nguồn kỹ thuật. Nếu `04` đang `stale`, cập nhật `04` trước.

## Câu hỏi Gap Gate chung cho mọi tài liệu (hỏi một lần, lưu `STATE.md`)
1. Mục đích: gửi khách ngoài / trình nội bộ / Preview cho early adopter. [Hard]
2. Mô hình bán đã phát hành: SaaS, Product, hay cả hai? Mô hình nào chỉ là roadmap? [Hard]
3. Luồng cốt lõi nào chưa `released` (từ kho tri thức)? Có đồng ý viết dạng Preview không? [Hard]
4. Đối tượng đọc chính, để chọn mức thuật ngữ (Luật 10). [Hard]

## Thành phần bắt buộc & phân loại thiếu hụt (Gap Gate)

### 01_one_pager
- Tên sản phẩm + giải nghĩa 1 câu bằng ngôn ngữ thường (không viết tắt không giải thích) [Soft]
- Định vị 1 câu, dưới 25 từ, lợi ích trước cơ chế [Soft]
- 3–4 nỗi đau [Soft: suy từ module; cần xác nhận ICP]
- 4–6 lợi ích FAB [Soft]
- Bằng chứng tin cậy: số liệu/khách/chứng chỉ [Hard, nếu không có → bỏ khối hoặc `[TBD]`]
- CTA [Hard]
- Mô hình bán (SaaS/Product) [Hard, đã có ở STATE]

### 02_pitch_deck
- Tất cả của one-pager
- Cái giá của việc không đổi (hậu quả) [Soft; số liệu thiệt hại là Hard → TBD]
- Khác biệt [Soft: chỉ dựa vào năng lực có trong code; so sánh đối thủ là Hard]
- Case study [Hard]
- Gói/Giá [Hard]
- Người trình bày & đối tượng (CEO/CIO/IT) [Hard, ảnh hưởng độ sâu kỹ thuật]

### 03_product_catalog
- Danh sách module + mô tả [từ kho]
- Gói sản phẩm và module nào thuộc gói nào [Hard]
- Ma trận nhu cầu – module [Soft]
- Phiên bản/ngày phát hành [Hard hoặc từ git tag nếu người dùng đồng ý]

### 04_datasheet
- Yêu cầu hạ tầng, giới hạn, bảo mật, tích hợp [từ kho]
- Hiệu năng (CCU, độ trễ) [Hard nếu không có load test]
- Chứng chỉ/tuân thủ [Hard]
- Phiên bản sản phẩm, trình duyệt/thiết bị hỗ trợ [Soft/Hard]
- Ngôn ngữ giao diện hỗ trợ [từ code i18n]

### 05_solution_proposal
- Tất cả của datasheet
- Hiện trạng khách, yêu cầu, phạm vi In/Out, ràng buộc [Hard, từ `deals/`]
- Kiến trúc đề xuất theo mô hình triển khai [Soft; xác nhận lựa chọn SaaS/Product]
- Timeline UAT/Go-live [Hard]
- SLA, hỗ trợ [Hard]
- Báo giá (license/subscription, triển khai, bảo trì) [Hard]
- Điều khoản, giả định, rủi ro [Soft + Hard]
- Điều kiện hiệu lực báo giá [Hard]

### 06_whitepaper
- Chủ đề/luận điểm trung tâm [Soft]
- Dữ liệu và nguồn trích dẫn của ngành [Hard; agent không tự điền số liệu thị trường]
- Đối tượng đọc [Hard]
- Khung kiến trúc chuẩn (khách quan) [Soft, có thể dùng kiến thức chung nhưng không gán số liệu nếu không có nguồn]
- Phần minh họa sản phẩm 20–25% [từ kho]

## Ma trận SaaS vs Product theo tài liệu
Sản phẩm hỗ trợ cả hai: One-pager, Deck, Catalog tách hai khối rõ ràng hoặc tạo hai biến thể; Datasheet có hai cột/mục (SaaS / Product); Proposal chọn một mô hình theo khách; Whitepaper trung lập, mô hình triển khai chỉ xuất hiện ở phần minh họa.
