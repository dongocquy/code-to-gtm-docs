---
name: code-to-gtm-docs
description: >
  Đọc codebase, dựng kho tri thức sản phẩm có trích dẫn file, rồi xuất bộ tài liệu bán hàng & tư vấn giải pháp
  (One-Pager, Pitch Deck, Product Catalog, Datasheet, Solution Proposal, Whitepaper) cho phần mềm SaaS hoặc On-premise.
  Dùng khi người dùng muốn viết tài liệu sales / pre-sales / go-to-market / brochure / datasheet / proposal / whitepaper
  từ mã nguồn; hoặc cập nhật bộ tài liệu đó theo commit mới. Generates sales & pre-sales collateral from source code
  with citation-first facts and interactive gap checks. Không dùng cho tài liệu kỹ thuật dành cho developer (API docs, README).
license: MIT
---

# code-to-gtm-docs

Biến codebase thành 6 tài liệu GTM mà **không bịa**. Hai pha tách bạch: Pha 1 đọc code → kho tri thức có `[ref]`; Pha 2 chỉ đọc kho tri thức → tài liệu. Mọi thông tin thương mại (giá, SLA, khách hàng, chứng chỉ) phải do con người cung cấp.

## Tệp trong skill này (đọc khi cần, không nạp hết một lúc)

| Tệp | Đọc khi |
|---|---|
| `references/agent-rules.md` | Khởi tạo workspace (copy thành `.gtm-docs/00_AGENT_RULES.md`) và mỗi khi bắt đầu phiên mới |
| `references/kb-templates.md` | Viết các file trong `1_knowledge_base/` |
| `references/mapping-rules.md` | Trước khi viết một tài liệu ở Pha 2 (nguồn, thành phần bắt buộc, thứ tự phụ thuộc) |
| `references/doc-templates.md` | Dựng khung 6 tài liệu đầu ra |
| `references/writing-guide.md` | Viết nội dung: PAS/FAB/SCQA/PREP, SaaS vs Product, từ cấm |
| `references/review-checklist.md` | Red-Team review (Pass 3) |
| `references/prompts.md` | Gợi ý câu lệnh người dùng có thể gõ |
| `scripts/lint_outputs.py` | Kiểm tra cấu trúc, từ cấm, bí mật, `[ref]` trước khi xuất bản |
| `scripts/polish_check.py` | Chấm giọng AI, khung PAS/SCQA, khóa dữ kiện (số/tên không có trong kho tri thức) |
| `references/vendor/` | Tài liệu của write-like-an-expert: khung lập luận, mẫu giọng AI cần tránh, khóa dữ kiện |

## Bước 0 — Khởi tạo hoặc tiếp tục

1. Nếu chưa có `.gtm-docs/` ở gốc repo: tạo cây thư mục dưới đây, copy `references/agent-rules.md` → `.gtm-docs/00_AGENT_RULES.md`, copy `references/mapping-rules.md` → `.gtm-docs/2_doc_recipes/mapping_rules.md`, tạo `.gtm-docs/STATE.md` (mẫu trong `kb-templates.md`).
2. Nếu đã có: đọc `.gtm-docs/STATE.md` và `00_AGENT_RULES.md`, tiếp tục từ bước đang dở. Nếu `last_synced_commit` khác `HEAD`, chuyển sang **Chế độ cập nhật** (cuối file).
3. Hỏi người dùng 3 điều nếu chưa có trong `STATE.md` (một tin nhắn, danh sách đánh số):
   1. Mô hình bán: SaaS, Product/On-premise hay cả hai? (Nếu code có Dockerfile/helm/license check thì nêu suy đoán để họ xác nhận.)
   2. Ngôn ngữ tài liệu đầu ra (mặc định: tiếng Việt) và đối tượng chính (CEO/CIO/IT/Procurement…).
   3. Phạm vi repo: monorepo, hay còn repo khác (frontend/backend/infra) thuộc cùng sản phẩm? Ghi lại đường dẫn từng repo vào `STATE.md`.

```text
.gtm-docs/
├── 00_AGENT_RULES.md
├── STATE.md                      # tiến độ, mô hình bán, ngôn ngữ, last_synced_commit, repo phạm vi
├── 1_knowledge_base/
│   ├── 00_product_overview.md
│   ├── 01_business_context.md    # thông tin thương mại, status: confirmed
│   ├── 02_architecture_infra.md
│   ├── 03_security_compliance.md
│   ├── 04_integrations_api.md
│   ├── 05_glossary.md            # tên chính thức: sản phẩm, module, gói, đơn vị tính phí
│   └── modules/mod_XX_<ten>.md
├── 2_doc_recipes/mapping_rules.md
├── 3_outputs/                    # 01..06, mỗi file có front matter built_from
├── 4_reviews/                    # báo cáo Red-Team theo từng tài liệu
└── deals/<ten_khach>.md          # ngữ cảnh riêng từng khách (dùng cho Solution Proposal)
```

Khuyến nghị commit `.gtm-docs/` lên Git. **Nhưng** `01_business_context.md` và `deals/` chứa giá/khách hàng: hỏi người dùng repo có public/được chia sẻ rộng không trước khi commit; nếu có thì thêm hai đường dẫn đó vào `.gitignore`.

## Pha 1A — Quét nông (persona: Technical Auditor)

Chỉ đọc: cây thư mục, `README`, `docs/`, manifest (`package.json`, `go.mod`, `pom.xml`, `pyproject.toml`…), Dockerfile/compose/k8s/helm, danh sách routes, schema DB, `.env.example`. **Không đọc logic bên trong.**

Ghi `00_product_overview.md` (1–2 trang): mục tiêu hệ thống, tech stack, mô hình triển khai, **3–7 module** kèm thư mục, và dòng đầu `last_synced_commit: <hash>` (`git rev-parse HEAD`; không có git thì ghi `none` và dùng ngày + checksum thư mục).

Bảng điểm neo cần quét nằm ở `kb-templates.md`. Repo lớn/monorepo: quét từng package, liệt kê module theo ranh giới nghiệp vụ, không theo ranh giới kỹ thuật (đừng đặt "module Backend").

**DỪNG — Checkpoint 1.** Trình bày danh sách module, hỏi người dùng gộp/tách/bỏ module nào và module nào còn đang phát triển. Cập nhật `STATE.md`.

## Pha 1B — Khoan sâu (persona: Technical Auditor)

Với mỗi mục trong bản đồ đã duyệt, viết `02`, `03`, `04`, `modules/mod_XX`, `05_glossary.md` theo mẫu trong `kb-templates.md`. Quy tắc bắt buộc:

- Mỗi sự thật kỹ thuật kèm `[ref: path]` (nên kèm dòng: `path:line`). Không có `[ref]` thì không được vào kho.
- Mỗi sự thật mang một nhãn bằng chứng: `verified` (đọc code thấy trực tiếp), `inferred` (suy ra, nói rõ căn cứ), `documented-only` (chỉ thấy trong README/docs, chưa kiểm chứng trong code).
- Chỉ nhánh `main`/`production`. Feature flag tắt, `TODO`, code chết → mục *Roadmap/Không công bố*. Kiểm tra mặc định cấu hình: tính năng phải bật bằng cấu hình thì ghi "tùy chọn, cần cấu hình X".
- Phân biệt **năng lực kỹ thuật** (code hỗ trợ mã hóa AES-256) với **chứng chỉ/tuân thủ** (ISO 27001, SOC2): chứng chỉ không bao giờ suy ra từ code, luôn thuộc `01_business_context.md`.
- Số liệu hiệu năng chỉ nhận từ kết quả test thực có trong repo (`tests/k6/`, benchmark), kèm điều kiện đo. Không có thì `[TBD]`.
- Không chép bí mật: không giá trị trong `.env`, token, hostname/IP nội bộ, tên khách hàng trong fixtures/seed. Chỉ ghi tên biến.
- Mỗi tính năng gắn mức `maturity`: `implemented` / `wired` / `released` (xem Luật 1.6). Kiểm tra tính năng có thực sự được gọi từ luồng người dùng (route đã đăng ký, UI/API đã nối, config mặc định) chứ không chỉ có mã. Ghi các phụ thuộc chưa nối vào mục "Giới hạn hiện tại".
- Mỗi module có bảng FAB, vai trò người dùng, luồng chính, giới hạn hiện tại.

**DỪNG — Checkpoint 2.** Tech Lead/PM rà soát kho tri thức 5–10 phút, gạch tính năng cũ/chưa xong. Ghi kết quả vào `STATE.md`.

## Pha 2 — Lắp ráp tài liệu (persona: Pre-sales Copywriter)

Thứ tự khuyến nghị (theo phụ thuộc): `04_datasheet` → `01_one_pager` → `03_product_catalog` → `02_pitch_deck` → `06_whitepaper` → `05_solution_proposal` (cuối, vì cần ngữ cảnh khách hàng). Người dùng có thể chọn thứ tự khác.

Với mỗi tài liệu, theo đúng 7 bước:

1. **Nạp** đúng file nguồn trong `mapping-rules.md` (không nạp thừa, không đọc lại code).
2. **Gap Gate** (Luật 3 và 9): hỏi trước mục đích tài liệu (gửi ngoài / nội bộ / Preview) và đối tượng; nếu luồng cốt lõi chưa `released`, đề xuất nhãn Preview. Đối chiếu danh sách thành phần bắt buộc với kho. Thiếu → **DỪNG**, hỏi theo 2 nhóm:
   - *Soft Missing* (suy luận được từ code): tự đề xuất 1–2 phương án kèm căn cứ module/file, xin xác nhận.
   - *Hard Missing* (giá, CTA, SLA, case study, chứng chỉ, tên khách): hỏi thẳng, hoặc hỏi có muốn gắn `[TBD]`.
   Câu hỏi là danh sách đánh số, mỗi câu có đáp án mặc định để trả lời nhanh ("2: bỏ qua = TBD").
3. **Lưu ngược** câu trả lời vào `01_business_context.md` (hoặc `deals/`) với `status: confirmed` + ngày + người xác nhận. Chưa lưu thì chưa viết.
4. **Viết** bản nháp vào `3_outputs/`, mới giữ thẻ `[ref]` nội bộ và `[TBD]`. Front matter bắt buộc (mẫu trong `doc-templates.md`) gồm `built_from` liệt kê file kho tri thức đã dùng.
5. **Lint:** `python3 <skill>/scripts/lint_outputs.py .gtm-docs`. Sửa mọi lỗi.
5b. **Trau chuốt văn phong + khóa dữ kiện:** đọc `references/vendor/02-anti-ai-patterns.md` khi viết, sau đó chạy `python3 <skill>/scripts/polish_check.py .gtm-docs <file>.md`. Lỗi `INVENTED` (số/tên không có trong kho tri thức) phải sửa hoặc đưa vào kho qua Gap Gate; điểm giọng AI ≥ 15 thì viết lại câu. Khi trau chuốt không được đổi số, tên, phủ định, mức chắc chắn (`dự kiến` ≠ `đã`).
6. **Red-Team (Pass 3):** đổi persona, đọc `review-checklist.md`, đối chiếu bản nháp với kho, ghi báo cáo `4_reviews/<tên>_review.md`, sửa bản nháp theo từng phát hiện.
7. **Xuất bản sạch:** người dùng duyệt xong mới xóa thẻ `[ref]` (chạy `lint_outputs.py --publish`). `[TBD]` còn lại phải được liệt kê cho người dùng; tài liệu còn `[TBD]` ghi `status: draft` và `readiness: internal-draft` ("chưa gửi ngoài được"). Chỉ đặt `readiness: sendable` khi không còn `[TBD]` và Red-Team PASS.

Cập nhật `STATE.md` sau mỗi tài liệu.

## Định dạng đầu ra

Mặc định Markdown. Nếu người dùng cần `.pptx`/`.docx`/PDF, dùng skill tương ứng (pptx, docx, pdf) nếu agent có, **sau khi** bản Markdown đã qua review. Không viết trực tiếp vào định dạng nhị phân.

## Chế độ cập nhật (Luật 5)

1. `git diff <last_synced_commit>..HEAD --stat` → ánh xạ file đổi sang module (dùng bảng thư mục trong `00_product_overview.md`).
2. Chỉ đọc lại và sửa file kho của module bị ảnh hưởng; tính năng bị xóa chuyển sang `Đã loại bỏ`, không xóa im lặng.
3. Tìm output bị ảnh hưởng: mọi file trong `3_outputs/` có `built_from` chứa file kho vừa đổi → đánh dấu `stale` trong `STATE.md`, đề xuất viết lại và chạy lại Red-Team.
4. Cập nhật `last_synced_commit`.
5. Nếu diff quá lớn (>30% số file) hoặc đổi kiến trúc: đề nghị chạy lại Pha 1A.

## Ranh giới

- Không tự bịa số liệu, ROI, SLA, giá, tên khách hàng, chứng chỉ, so sánh đối thủ. Thiếu → `[TBD: <cần gì> — <bộ phận>]`.
- Whitepaper: số liệu ngành/xu hướng từ bên ngoài chỉ dùng khi người dùng cung cấp nguồn, hoặc ghi `[TBD: cần nguồn]`. Agent không tự trích số liệu thị trường từ trí nhớ.
- Solution Proposal là văn bản có tính cam kết thương mại: luôn đặt `status: draft — cần Legal/Sales Lead duyệt` cho đến khi người dùng nói khác.
- Nếu không đọc được code (repo trống, chỉ binary): nói rõ, không viết.
