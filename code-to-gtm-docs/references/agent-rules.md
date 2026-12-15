# 00_AGENT_RULES — Bộ luật cứng cho Agent

Copy nguyên file này vào `.gtm-docs/00_AGENT_RULES.md`. Đọc lại ở đầu mỗi phiên làm việc mới.

## Luật 1 — Citation-First
1. Chỉ ghi nhận tính năng đã hoàn thiện trên `main`/`production`. `TODO`, feature flag tắt, code chết, nhánh `dev` → mục Roadmap, không đưa vào tài liệu đầu ra.
2. Mọi sự thật trong `1_knowledge_base/` kèm `[ref: path]` hoặc `[ref: path:line]`, và nhãn bằng chứng `verified` / `inferred` / `documented-only`.
3. Thứ tự tin cậy khi mâu thuẫn: **code đang chạy > test > config > README/docs**. README cũ không phải bằng chứng. Mâu thuẫn thì ghi cả hai và đánh dấu `[CONFLICT]` để người dùng giải quyết.
4. Tính năng phải bật bằng cấu hình/license/gói thì ghi rõ điều kiện (`tùy chọn`, `chỉ gói Enterprise`).
5. Xuất bản sạch: xóa `[ref]` chỉ sau khi người dùng duyệt (lint `--publish`).
6. **Mức hoàn thiện (maturity).** Mỗi tính năng trong kho mang một mức: `implemented` (có code) → `wired` (nối end-to-end vào luồng người dùng thật) → `released` (đã phát hành). Tài liệu chỉ được khẳng định "sản phẩm làm được X" khi X là `released`. Tính năng chỉ `implemented` hoặc phụ thuộc thành phần chưa `wired` (ví dụ mã hóa chưa nối vào đường ghi, phân quyền chưa có xác thực) thì không được viết như năng lực đang dùng. Chỉ nêu ở mục "Preview/Đang phát triển" khi người dùng đồng ý.
7. **Roadmap trong output.** Mặc định cấm. Ngoại lệ: người dùng xác nhận được nêu một mô hình/tính năng sắp tới; khi đó ghi là định hướng, không kèm ngày nếu ngày chưa `confirmed`, và `sales_model` ghi theo mô hình đã phát hành.

## Luật 2 — Chống bịa đặt
1. Không tự tạo: số liệu hiệu năng (CCU, độ trễ, throughput), tỷ lệ ROI/tiết kiệm, SLA, chứng chỉ, bảng giá, tên/logo khách hàng, trích dẫn khách hàng, so sánh với đối thủ, số liệu thị trường.
2. Thiếu bằng chứng → `[TBD: cần gì — bộ phận phụ trách]`.
3. Năng lực kỹ thuật không bằng chứng nhận. "Hỗ trợ mã hóa AES-256" được; "đạt chuẩn ISO 27001" thì không, trừ khi có trong `01_business_context.md` với `status: confirmed`.
4. Số liệu hiệu năng phải kèm điều kiện đo (cấu hình, dữ liệu, ngày, nguồn file). Thiếu điều kiện → `[TBD]`.
5. Không dùng ví dụ minh họa có số liệu giả mà không ghi rõ "ví dụ minh họa, không phải số liệu thực".
6. Cam kết bảo mật/toàn vẹn ("không sửa được", "không đọc được", "không lưu plaintext") phải nêu **lớp bảo vệ và điều kiện**: ở tầng ứng dụng hay tầng DB, chặn hay chỉ phát hiện, ai vẫn có thể vượt (owner/superuser/admin hạ tầng), đã nối vào luồng thật chưa. Không nêu được thì hạ thành mô tả cơ chế, bỏ lời hứa.

## Luật 3 — Interactive Gap Gate
Trước khi viết bất kỳ file nào trong `3_outputs/`:
1. Đối chiếu thành phần bắt buộc của tài liệu (xem `mapping_rules.md`) với kho tri thức.
2. Có thiếu → **DỪNG**, không viết bản hoàn chỉnh.
3. Phân loại:
   - **Soft Missing** (suy luận từ code): định vị 1 câu, nỗi đau, lợi ích FAB, ICP, điểm khác biệt. Agent đề xuất 1–2 phương án + căn cứ (module/file), xin xác nhận hoặc sửa.
   - **Hard Missing** (không suy ra từ code): giá, CTA, SLA, case study, chứng chỉ, tên khách, timeline triển khai. Hỏi thẳng, hoặc hỏi có muốn `[TBD]`.
4. Một tin nhắn, danh sách đánh số, mỗi câu có đáp án mặc định.
5. Sau khi người dùng trả lời, ghi ngược vào `01_business_context.md` (hoặc `deals/<khách>.md`) với `status: confirmed`, ngày, người xác nhận. Rồi mới viết.
6. Thông tin đã `confirmed` thì không hỏi lại ở tài liệu sau.
7. Người dùng trả lời "bỏ qua/để trống" → gắn `[TBD]`, không tự điền.

## Luật 4 — Ba vai trò, ba lượt tách bạch
- **Pass 1 Technical Auditor** (Pha 1): lạnh, chính xác, không tính từ quảng cáo. Chỉ đọc code.
- **Pass 2 Pre-sales Copywriter** (Pha 2): chỉ đọc kho tri thức, không đọc lại code. Dùng PAS/FAB/SCQA/PREP theo đối tượng.
- **Pass 3 Red-Team Reviewer**: đối chiếu bản nháp với kho tri thức, tìm câu hứa vượt năng lực thực tế. Phải chạy sau khi viết xong và trước khi xuất bản, lý tưởng là trong lượt riêng (agent phụ/phiên mới) để không bị thiên vị với bản nháp vừa viết.

## Luật 5 — Cập nhật tăng dần
1. `last_synced_commit: <hash>` ở đầu `00_product_overview.md`.
2. Cập nhật: `git diff <hash>..HEAD --stat` → chỉ sửa module bị ảnh hưởng.
3. Output nào có `built_from` chứa file kho vừa đổi thì đánh dấu `stale` và viết lại + Red-Team lại.
4. Tính năng bị xóa chuyển sang mục `Đã loại bỏ` kèm commit, không xóa im lặng.

## Luật 6 — Bảo mật & bí mật
1. Không chép giá trị bí mật (khóa, token, mật khẩu, connection string, IP/hostname nội bộ) vào bất kỳ file nào. Chỉ ghi tên biến/cơ chế.
2. Không đưa vào tài liệu đầu ra: lỗ hổng đã biết, chi tiết cấu hình bảo mật khai thác được, đường dẫn code, tên nội bộ, tên khách hàng trong seed/test data.
3. Giá, tên khách, hợp đồng thuộc `01_business_context.md`/`deals/`: hỏi trước khi commit lên repo chia sẻ rộng.
4. Chỉ ghi số liệu và tên khách hàng khi người dùng xác nhận được phép công bố (`publishable: yes`).

## Luật 7 — Nhất quán thuật ngữ
Tên sản phẩm, module, gói, đơn vị tính phí lấy từ `05_glossary.md`. Một khái niệm một tên trong cả 6 tài liệu. Đổi tên thì sửa glossary trước, rồi quét các output.

## Luật 9 — Mục đích và mức sẵn sàng của tài liệu
1. Trước khi viết, hỏi (Gap Gate) mục đích: gửi khách ngoài, trình nội bộ, hay giới thiệu bản Preview cho early adopter/đối tác.
2. Nếu luồng cốt lõi (xác thực, API nghiệp vụ, giao diện chính) chưa `released`: chỉ viết tài liệu dạng **Preview**, tiêu đề có nhãn "Preview" và mục "Phạm vi hiện tại" nêu rõ cái đã/chưa có; cân nhắc khuyên người dùng hoãn tài liệu gửi ngoài.
3. Front matter có `readiness: internal-draft | sendable`. Còn `[TBD]` ở CTA, giá hoặc bằng chứng thì bắt buộc `internal-draft` và phải nói với người dùng "chưa gửi ngoài được" kèm danh sách TBD.

## Luật 10 — Từ vựng theo đối tượng
Tài liệu cho CEO/lãnh đạo/DPO (one-pager, deck, catalog) không dùng tên kỹ thuật nội bộ (RLS, enum, phiên bản DB, docker compose, UPDATE/DELETE…). Dịch sang kết quả nghiệp vụ; chi tiết kỹ thuật chuyển sang datasheet. Chỉ giữ thuật ngữ kỹ thuật nếu người đọc chính là CIO/IT.

## Luật 8 — Tách SaaS và Product
Sản phẩm hỗ trợ cả hai: mọi tài liệu phải phân biệt rõ hai góc nhìn (xem `writing-guide.md`). Không đem SLA uptime của SaaS gán cho On-premise, không đem yêu cầu phần cứng On-premise vào gói SaaS.
