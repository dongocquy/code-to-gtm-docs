# Hướng dẫn viết

## Bốn khung
- **FAB:** Feature → Advantage → Benefit. Không dừng ở tính năng. Benefit là hệ quả kinh doanh có thể suy logic từ cơ chế; con số chỉ khi có nguồn.
  - Ví dụ: Feature: "Phân quyền theo vai trò đến cấp trường dữ liệu [ref]" → Advantage: "mỗi vai trò chỉ thấy dữ liệu của mình" → Benefit: "giảm rủi ro lộ dữ liệu nhạy cảm khi nhiều phòng ban dùng chung".
- **PAS:** Problem → Agitate (hậu quả nếu không xử lý) → Solve.
- **SCQA:** Situation → Complication → Question → Answer. Cho Executive Summary (Proposal) và mở đầu Whitepaper.
- **PREP:** Point → Reason → Example → Point. Cho đoạn lập luận ngắn.

## SaaS vs Product
| Chủ đề | SaaS (Cloud multi-tenant) | Product (On-premise) |
|---|---|---|
| Giá trị chính | Triển khai nhanh, OpEx, không đầu tư hạ tầng, tự động cập nhật | Kiểm soát dữ liệu tại chỗ (kể cả air-gapped), tùy biến sâu, tích hợp hạ tầng sẵn có |
| Cam kết | SLA uptime (chỉ khi có trong `01` confirmed) | Hỗ trợ theo hợp đồng bảo trì |
| Kỹ thuật | Cô lập dữ liệu đa khách hàng, vùng dữ liệu | Yêu cầu phần cứng/phần mềm, cài đặt, nâng cấp, backup do khách |
| Thương mại | Gói thuê bao theo user/tính năng | License theo server/core/user + phí bảo trì hằng năm |
| Lộ trình | Onboarding | Khảo sát → cài đặt → UAT → go-live |
Chỉ viết điều đúng với mô hình đang nói. Code chỉ chứng minh được Product nếu có đóng gói cài đặt; chỉ chứng minh SaaS nếu có multi-tenant. Thiếu → hỏi.

## Chống mùi quảng cáo rỗng
1. Cấm: "hàng đầu", "vượt trội", "đột phá", "thông minh toàn diện", "tối ưu nhất", "toàn diện", "giải pháp một cửa", "số 1", "cách mạng", "world-class", "cutting-edge", "best-in-class", "seamless", "leading", "revolutionary". Thay bằng cơ chế cụ thể hoặc bỏ.
2. Pitch Deck: tiêu đề slide là câu khẳng định giá trị ("Báo cáo tự động hóa việc chốt số cuối tháng"), không phải danh từ ("Tính năng báo cáo").
3. Một thuật ngữ một tên (`05_glossary.md`).
4. Câu ngắn, chủ động, mỗi đoạn một ý. Tránh "có thể", "giúp", "hỗ trợ" lặp lại; chọn động từ chỉ hành động của sản phẩm.
5. "Tích hợp với X" chỉ khi có connector/chuẩn trong `04`. Nếu chỉ có API chung, viết "kết nối qua API".
6. Không so sánh đối thủ nếu người dùng chưa cung cấp và xác nhận thông tin.
7. Ngôn ngữ phù hợp với người đọc: CEO (kết quả kinh doanh, rủi ro), CIO/IT (kiến trúc, bảo mật, vận hành), Procurement (giá, điều khoản, SLA, tuân thủ).

## Từ vựng theo đối tượng (Luật 10)
| Đối tượng | Dùng | Tránh |
|---|---|---|
| CEO, lãnh đạo, DPO | kết quả nghiệp vụ, rủi ro, thời hạn, trách nhiệm | RLS, enum, tên DB/phiên bản, docker, tên bảng, UPDATE/DELETE, fail-closed |
| CIO, IT | kiến trúc, bảo mật, vận hành, tích hợp, yêu cầu hạ tầng | slogan |
| Procurement | giá, điều khoản, SLA, tuân thủ | thuật ngữ kỹ thuật không giải thích |

Ví dụ dịch: "RLS fail-closed" → "mỗi tổ chức chỉ thấy dữ liệu của mình, kể cả khi ứng dụng lỗi"; "append-only + hash chain" → "nhật ký không bị sửa lặng lẽ, mọi can thiệp bị phát hiện".

## Cam kết bảo mật: nêu lớp bảo vệ
Câu hứa như "log không sửa được", "dữ liệu không lưu plaintext" phải kèm lớp và điều kiện (tầng ứng dụng hay DB, chặn hay phát hiện, ai vẫn vượt được, đã nối vào luồng thật chưa). Mẫu: "Ứng dụng không thể sửa hoặc xóa nhật ký; nếu ai đó can thiệp trực tiếp vào cơ sở dữ liệu, chuỗi băm làm lộ việc đó." Không chứng minh được thì chỉ mô tả cơ chế.

## Giọng Việt tự nhiên
Nếu skill `viet-nhu-nguoi` có sẵn, dùng sau khi nội dung đã chốt để bớt giọng dịch/AI; không đổi thuật ngữ trong glossary và không làm mất thẻ `[TBD]`.

## Tích hợp write-like-an-expert
Bộ khung PAS/SCQA/PREP ở trên được siết thêm bởi skill `write-like-an-expert` (MIT, bản sao trong `scripts/vendor/` và `references/vendor/`):
- `references/vendor/01-thinking-frameworks.md`: mẫu câu và lỗi thường gặp của từng khung.
- `references/vendor/02-anti-ai-patterns.md`: mở bài đà, kết bài rỗng, thổi phồng, "Không phải X mà là Y"…
- `references/vendor/04-fact-preservation.md`: quy tắc khóa số, tên, phủ định.
Nếu người dùng đã cài skill gốc, ưu tiên bản gốc: https://github.com/dongocquy/write-like-an-expert
