# SKILL: `code-to-gtm-docs`
# HƯỚNG DẪN AI CODING AGENT XÂY DỰNG BỘ TÀI LIỆU KINH DOANH & TƯ VẤN GIẢI PHÁP PHẦN MỀM

*(Áp dụng cho cả mô hình SaaS và Product / On-premise)*

---

## PHẦN 1: MỤC TIÊU & KIẾN TRÚC TỔNG THỂ

### 1.1. Mục tiêu của Skill `code-to-gtm-docs`
Tài liệu này là bộ quy tắc và quy trình chuẩn (Playbook) dùng để cấu hình và điều phối **AI Coding Agent** (Cursor, Claude Code, Gemini CLI...) tự động đọc mã nguồn (codebase), phối hợp xác nhận thông tin thương mại với con người, và xuất ra trọn bộ **6 tài liệu Bán hàng & Tư vấn giải pháp (Sales & Pre-sales / Go-To-Market)**:

1. **Product Brochure / One-Pager** (Tài liệu mở cửa 1–2 trang)
2. **Product Deck / Sales Pitch Deck** (Bộ slide thuyết trình 10–15 trang)
3. **Product Catalog / Portfolio** (Tổng hợp hệ sinh thái sản phẩm/module)
4. **Product Datasheet / Spec Sheet** (Bảng thông số kỹ thuật chi tiết)
5. **Solution Proposal** (Đề xuất giải pháp may đo cho B2B/Chào thầu)
6. **Whitepaper** (Sách trắng phân tích chuyên sâu xây uy tín chuyên gia)

### 1.2. Nguyên tắc cốt lõi: Kiến trúc 2 Pha (Top-Down)
Agent **KHÔNG** được đọc tràn lan mã nguồn rồi viết thẳng tài liệu bán hàng. Quá trình bắt buộc tách làm 2 pha độc lập:
* **Pha 1 — Xây dựng Kho tri thức sản phẩm (Tổng quan → Chi tiết):** Agent chỉ đọc codebase **một lần duy nhất** để trích xuất "Sự thật kỹ thuật" (Facts) theo cấu trúc từ tổng quan đến chi tiết từng phân hệ, lưu vào thư mục ẩn `.gtm-docs/1_knowledge_base/`.
* **Pha 2 — Lắp ráp tài liệu theo công thức:** Agent không cần đọc lại code. Khi cần viết tài liệu nào, Agent chỉ nhặt đúng nguyên liệu từ Kho tri thức, kiểm tra thông tin thiếu để hỏi xác nhận người dùng, rồi lắp ráp thành văn bản hoàn chỉnh trong `.gtm-docs/3_outputs/`.

### 1.3. Cấu trúc thư mục chuẩn (`.gtm-docs/`)
Khởi tạo thư mục ẩn `.gtm-docs/` ngay tại thư mục gốc của repo *(nên **commit** lên Git để cả PM, Pre-sales và Dev dùng chung dữ liệu đã xác nhận và giữ lại `last_synced_commit`)*:

```text
.gtm-docs/
├── 00_AGENT_RULES.md             # Bộ luật cứng điều phối Agent (trích từ Phần 2)
├── 1_knowledge_base/             # PHA 1: Kho tri thức sản phẩm (Single Source of Truth)
│   ├── 00_product_overview.md    # Bản đồ tổng quan, danh sách phân hệ, mô hình triển khai
│   ├── 01_business_context.md    # Thông tin thương mại (ICP, nỗi đau, giá, SLA, CTA, case study)
│   ├── 02_architecture_infra.md  # Kiến trúc, hạ tầng, yêu cầu hệ thống (SaaS vs Product)
│   ├── 03_security_compliance.md # Xác thực, phân quyền, mã hóa, tách dữ liệu, Audit Log
│   ├── 04_integrations_api.md    # API, Webhook, SSO, chuẩn kết nối bên thứ 3
│   └── modules/                  # Chi tiết từng phân hệ nghiệp vụ
│       ├── mod_01_core.md
│       ├── mod_02_reporting.md
│       └── mod_03_admin.md
│
├── 2_doc_recipes/                # CẦU NỐI: Công thức ánh xạ nguyên liệu cho từng tài liệu
│   └── mapping_rules.md
│
└── 3_outputs/                    # PHA 2: Thành phẩm tài liệu bán hàng & tư vấn
    ├── 01_one_pager.md
    ├── 02_pitch_deck.md
    ├── 03_product_catalog.md
    ├── 04_datasheet.md
    ├── 05_solution_proposal.md
    └── 06_whitepaper.md
```

---

## PHẦN 2: BỘ LUẬT BẮT BUỘC CHO CODING AGENT (`.gtm-docs/00_AGENT_RULES.md`)

*(Sao chép toàn bộ nội dung Phần 2 này vào file `.gtm-docs/00_AGENT_RULES.md` để Agent luôn tuân thủ.)*

### Luật 1: Chỉ trích xuất sự thật trên bản phát hành (Citation-First)
* Chỉ ghi nhận các tính năng đã hoàn thiện trên nhánh `main` / `production`. Các tính năng đang là `TODO`, `feature flag = false` hoặc nằm ở nhánh `dev` chỉ được ghi vào mục *Roadmap (Lộ trình sắp tới)*.
* Mọi tính năng và thông số kỹ thuật trong `.gtm-docs/1_knowledge_base/` bắt buộc phải đính kèm đường dẫn file chứng minh ngay phía sau. Ví dụ: `Hỗ trợ đăng nhập SSO qua OIDC [ref: src/auth/oidc.service.ts]`.
* Khi xuất bản sạch ở `.gtm-docs/3_outputs/`, xóa thẻ `[ref:...]` sau khi đã kiểm duyệt xong.

### Luật 2: Chống bịa đặt bằng cơ chế `[TBD]`
* Tuyệt đối **không tự bịa** số liệu hiệu năng (CCU, độ trễ), tỷ lệ ROI (*"giảm 50% chi phí"*), cam kết SLA, chứng chỉ bảo mật, bảng giá hay tên khách hàng nếu không có bằng chứng trong `.gtm-docs/1_knowledge_base/`.
* Nếu thông tin chưa có, bắt buộc chèn thẻ `[TBD: Mô tả rõ thông tin cần bổ sung và bộ phận phụ trách]`.

### Luật 3: Cổng kiểm tra thiếu hụt tương tác (Interactive Gap Gate)
Trước khi viết bất kỳ tài liệu nào trong `.gtm-docs/3_outputs/`:
1. Đối chiếu danh sách thành phần bắt buộc của tài liệu đó với `.gtm-docs/1_knowledge_base/`.
2. Nếu phát hiện thiếu thông tin, **BẮT BUỘC DỪNG LẠI** — không tự ý viết tài liệu hoàn chỉnh ngay.
3. Phân loại thông tin thiếu thành 2 nhóm:
   * **Nhóm 1 — Suy luận được từ code (Soft Missing):** Định vị 1 câu, 3–4 nỗi đau khách hàng, 4–6 lợi ích nổi bật (FAB), chân dung khách hàng (ICP), điểm khác biệt. → **Agent tự phán đoán 1–2 phương án cụ thể**, nêu rõ căn cứ suy luận từ module/file nào, và **yêu cầu người dùng xác nhận hoặc chỉnh sửa**.
   * **Nhóm 2 — Không thể suy luận từ code (Hard Missing):** Bảng giá, CTA (hotline, email, link đặt lịch), SLA, Case Study, chứng chỉ. → **Hỏi thẳng người dùng cung cấp** hoặc hỏi có muốn gắn thẻ `[TBD]` không.
4. Trình bày câu hỏi thành danh sách đánh số ngắn gọn để người dùng trả lời nhanh trong 1 tin nhắn.
5. Ngay sau khi người dùng xác nhận, **ghi ngược toàn bộ câu trả lời vào `.gtm-docs/1_knowledge_base/01_business_context.md`** (kèm đánh dấu `status: confirmed`) để tái sử dụng cho mọi tài liệu sau, rồi mới tiến hành viết file đầu ra.

### Luật 4: Tách 3 vai trò xử lý (Multi-Pass Personas)
* **Pass 1 (Technical Auditor — Pha 1):** Giọng văn lạnh lùng, chính xác, chỉ trích xuất sự thật kỹ thuật từ code. Cấm dùng tính từ quảng cáo.
* **Pass 2 (Pre-sales Copywriter — Pha 2):** Chỉ đọc `.gtm-docs/1_knowledge_base/`, áp dụng các khung viết thuyết phục (PAS, FAB, SCQA, PREP) theo đúng đối tượng người đọc.
* **Pass 3 (Red-Team Reviewer — Kiểm duyệt):** Đối chiếu ngược bản nháp ở `.gtm-docs/3_outputs/` với `.gtm-docs/1_knowledge_base/` để bắt mọi câu chữ đang hứa vượt quá năng lực thực tế của code.

### Luật 5: Cập nhật tăng dần theo Git Commit
* Ghi dòng metadata `last_synced_commit: <git_hash>` ở đầu file `.gtm-docs/1_knowledge_base/00_product_overview.md`.
* Khi cập nhật tài liệu cho phiên bản mới, chạy `git diff <old_hash>..HEAD --stat` để xác định chính xác module nào thay đổi, chỉ cập nhật lại các file bị ảnh hưởng thay vì quét lại toàn bộ repo.

---

## PHẦN 3: PHA 1 — XÂY DỰNG KHO TRI THỨC SẢN PHẨM (TỔNG QUAN → CHI TIẾT)

### Bước 1A: Quét nông — Dựng Bản đồ Tổng quan (`00_product_overview.md`)
**Chỉ thị cho Agent:** Cấm đọc chi tiết logic bên trong file code. Chỉ quét cây thư mục (`tree`), `README.md`, `package.json`/`go.mod`, `docker-compose.yml`, danh sách routes và schema cơ sở dữ liệu.

**Bảng ánh xạ điểm neo cần quét trong Codebase:**

| Vị trí trong Codebase | Thông tin cần trích xuất | Lưu vào file trong `.gtm-docs/1_knowledge_base/` |
| :--- | :--- | :--- |
| `README.md`, `docs/`, `ARCHITECTURE.md` | Mục tiêu hệ thống, sơ đồ tổng quan, tech stack | `00_product_overview.md` |
| `Dockerfile`, `docker-compose.yml`, `k8s/`, `helm/` | Yêu cầu hạ tầng (OS, RAM/CPU, DB, Redis, GPU), khả năng chạy Cloud hay On-premise/Air-gapped | `02_architecture_infra.md` |
| `migrations/`, `schema.prisma`, `models/`, `entities/` | Đối tượng nghiệp vụ chính, cơ chế tách dữ liệu đa khách hàng (Multi-tenant: shared DB hay isolated DB) | `02_architecture_infra.md` & `03_security_compliance.md` |
| `auth/`, `middleware/`, `rbac/`, `security/` | Xác thực (OAuth2, SAML/SSO, LDAP, JWT), phân quyền (RBAC/ABAC), mã hóa, Audit Log | `03_security_compliance.md` |
| `routes/`, `controllers/`, `openapi.yaml`, `swagger.json` | Danh sách API, Webhook, khả năng tích hợp bên thứ 3 | `04_integrations_api.md` |
| `frontend/pages/`, `app/`, `components/` | Màn hình nghiệp vụ, vai trò người dùng, luồng thao tác | `modules/mod_XX.md` |
| `config/`, `.env.example`, `limits/`, `tests/k6/` | Giới hạn hệ thống (file size, rate limit), kết quả load test thực tế (nếu có) | `02_architecture_infra.md` |

**Đầu ra Bước 1A (`00_product_overview.md`):** Tóm tắt 1–2 trang gồm mục tiêu hệ thống, tech stack, mô hình triển khai hỗ trợ (SaaS / Product), và **danh sách 3–5 phân hệ nghiệp vụ (Modules)** kèm đường dẫn thư mục tương ứng của từng phân hệ.

### Bước 1B: Khoan sâu có mục tiêu — Viết các file chi tiết
Từ bản đồ ở Bước 1A, Agent đi vào từng thư mục liên quan để viết:
1. `02_architecture_infra.md`: Kiến trúc tổng thể, yêu cầu phần cứng/phần mềm (cho Product), cơ chế vận hành/backup/multi-tenant (cho SaaS).
2. `03_security_compliance.md`: Cơ chế xác thực, phân quyền, mã hóa dữ liệu (at-rest & in-transit), nhật ký kiểm toán (Audit Log).
3. `04_integrations_api.md`: Danh sách nhóm API, Webhook, SSO, chuẩn xuất/nhập dữ liệu.
4. `modules/mod_XX.md` (mỗi phân hệ nghiệp vụ 1 file):
   * Mục đích nghiệp vụ & Vai trò người dùng (Admin, Manager, Staff...).
   * Luồng thao tác chính & Danh sách tính năng thực tế (kèm `[ref: path]`).
   * **Bảng chuyển ngữ FAB (Feature → Advantage → Benefit):** Dịch từng tính năng kỹ thuật sang lợi ích kinh doanh.
   * Giới hạn hiện tại của phân hệ.

### Điểm dừng duyệt 1 (Human Checkpoint)
Tech Lead/PM rà soát nhanh `.gtm-docs/1_knowledge_base/` trong 5–10 phút để gạch bỏ tính năng cũ/chưa hoàn thiện, sau đó điền (hoặc để Agent hỏi và điền qua Luật 3) các thông tin thương mại vào `01_business_context.md`.

---

## PHẦN 4: CẦU NỐI — CÔNG THỨC LẮP RÁP TÀI LIỆU (`.gtm-docs/2_doc_recipes/mapping_rules.md`)

| Tài liệu đầu ra (`.gtm-docs/3_outputs/`) | File nguồn cần đọc trong `1_knowledge_base/` | Thông tin trọng tâm cần trích xuất | Khung viết & Văn phong |
| :--- | :--- | :--- | :--- |
| **1. `01_one_pager.md`** *(Brochure / One-Pager)* | `00_product_overview.md`<br>`01_business_context.md`<br>Phần **FAB** của `modules/` | Định vị 1 câu, 3–4 nỗi đau, 4–6 lợi ích nổi bật nhất, bằng chứng tin cậy, CTA | **PAS** + **FAB**<br>Ngắn gọn, đọc lướt 30 giây |
| **2. `02_pitch_deck.md`** *(Product / Sales Pitch Deck)* | `00_product_overview.md`<br>`01_business_context.md`<br>Toàn bộ `modules/`<br>Tóm tắt `02_architecture_infra.md` | Bài toán → Cái giá của việc không đổi → Giải pháp → Tính năng theo phân hệ → Khác biệt → Case study → Gói/Giá | **PAS** + **FAB**<br>10–15 slide, tiêu đề dạng Action Title |
| **3. `03_product_catalog.md`** *(Product Catalog / Portfolio)* | `00_product_overview.md`<br>Tóm tắt từng `modules/`<br>`01_business_context.md` (gói sản phẩm) | Sơ đồ hệ sinh thái, mô tả ngắn gọn từng sản phẩm/module, ma trận đối chiếu nhu cầu – sản phẩm | Cấu trúc so sánh & Ma trận trực quan |
| **4. `04_datasheet.md`** *(Product Datasheet / Spec Sheet)* | `02_architecture_infra.md`<br>`03_security_compliance.md`<br>`04_integrations_api.md`<br>Danh sách tính năng `modules/` | Thông số kỹ thuật, hiệu năng, yêu cầu hạ tầng (SaaS vs Product), bảo mật, tích hợp, giới hạn hệ thống | Bảng biểu chuẩn hóa, trung tính, chính xác tuyệt đối |
| **5. `05_solution_proposal.md`** *(Solution Proposal)* | `04_datasheet.md` (hoặc 3 file kỹ thuật)<br>`01_business_context.md` (giá, SLA, timeline)<br>`00_product_overview.md` | Executive Summary, Hiện trạng, Phạm vi In/Out-of-scope, Kiến trúc đề xuất, Timeline UAT/Go-live, SLA, Báo giá | **SCQA** (cho Executive Summary) + Văn phong trang trọng, chặt chẽ |
| **6. `06_whitepaper.md`** *(Sách trắng)* | `01_business_context.md` (bài toán ngành)<br>`02_architecture_infra.md`<br>`03_security_compliance.md` | 75–80% phân tích bài toán ngành & mô hình kiến trúc chuẩn; 20–25% minh họa bằng cách sản phẩm giải quyết | **SCQA** + Phân tích chuyên sâu, khách quan |

---

## PHẦN 5: KỸ THUẬT VIẾT & KHÁC BIỆT SAAS vs. PRODUCT

### 5.1. Bốn khung viết bắt buộc áp dụng
* **FAB (Feature → Advantage → Benefit):** Không bao giờ dừng ở tính năng kỹ thuật. Luôn dịch sang lợi ích kinh doanh (tiết kiệm thời gian, giảm rủi ro, tăng tốc độ ra quyết định).
* **PAS (Problem – Agitate – Solve):** Nêu nỗi đau → Khoét sâu hệ quả nếu không xử lý → Đưa giải pháp vào đúng lúc.
* **SCQA (Situation – Complication – Question – Answer):** Dùng cho Executive Summary trong Proposal và mở đầu Whitepaper.
* **PREP (Point – Reason – Example – Point):** Đưa kết luận trước → Lý do → Ví dụ/Số liệu → Chốt lại.

### 5.2. Điểm khác biệt bắt buộc giữa SaaS và Product (On-premise)
Khi viết bất kỳ tài liệu nào ở Pha 2, Agent phải phân tách rõ 2 góc nhìn nếu sản phẩm hỗ trợ cả hai:
* **Mô hình SaaS (Cloud Multi-tenant):** Nhấn mạnh tốc độ triển khai nhanh (Onboarding), không cần đầu tư hạ tầng (OpEx), tự động cập nhật, cam kết **SLA Uptime**, cô lập dữ liệu đa khách hàng, bảng giá theo gói thuê bao (Starter/Pro/Enterprise).
* **Mô hình Product (On-premise / Packaged):** Nhấn mạnh toàn quyền kiểm soát dữ liệu tại chỗ (kể cả Air-gapped), tùy biến sâu, tích hợp hạ tầng sẵn có, bảng **yêu cầu phần cứng/phần mềm**, mô hình cấp phép (**License** theo server/core/user), lộ trình khảo sát → cài đặt → UAT → Go-live và **phí bảo trì hằng năm (Annual Maintenance Fee)**.

### 5.3. Nguyên tắc chống "mùi quảng cáo rỗng"
1. **Diệt tính từ sáo rỗng:** Cấm dùng *"hàng đầu"*, *"vượt trội"*, *"đột phá"*, *"thông minh toàn diện"*. Thay bằng cơ chế kỹ thuật cụ thể hoặc số liệu đã kiểm chứng.
2. **Tiêu đề kết luận (Action Title):** Trong Pitch Deck, tiêu đề slide phải là một câu khẳng định giá trị thay vì danh từ chung chung.
3. **Thống nhất thuật ngữ:** Tên tính năng, tên gói sản phẩm, đơn vị tính phí phải khớp 100% giữa cả 6 tài liệu.

---

## PHẦN 6: BỘ PROMPT MẪU ĐIỀU PHỐI SKILL `code-to-gtm-docs`

### Prompt 1: Khởi chạy Pha 1A (Quét nông lập bản đồ tổng quan)
> "Kích hoạt skill `code-to-gtm-docs`. Đọc `.gtm-docs/00_AGENT_RULES.md` và tuân thủ tuyệt đối. Đóng vai **Technical Auditor (Pass 1)**. Hãy quét nông codebase (chỉ đọc cây thư mục, `README.md`, file cấu hình hạ tầng, danh sách routes và database schema — KHÔNG đọc sâu logic) để tạo file `.gtm-docs/1_knowledge_base/00_product_overview.md`. Ghi rõ `last_synced_commit` ở đầu file và liệt kê 3–5 phân hệ nghiệp vụ kèm đường dẫn thư mục tương ứng. Xong bước này thì dừng lại để tôi duyệt."

### Prompt 2: Khởi chạy Pha 1B (Khoan sâu xây dựng Kho tri thức)
> "Tiếp tục skill `code-to-gtm-docs`. Dựa vào bản đồ trong `.gtm-docs/1_knowledge_base/00_product_overview.md` đã duyệt, hãy đi vào từng thư mục liên quan để viết hoàn chỉnh các file: `02_architecture_infra.md`, `03_security_compliance.md`, `04_integrations_api.md` và từng file trong thư mục `modules/`. Mọi tính năng và thông số bắt buộc gắn thẻ `[ref: đường_dẫn_file]`, kèm bảng chuyển ngữ FAB cho từng module. Xong bước này thì dừng lại."

### Prompt 3: Khởi chạy Pha 2 (Lắp ráp từng tài liệu có Interactive Gap Gate)
> "Tiếp tục skill `code-to-gtm-docs`. Đóng vai **Pre-sales Copywriter (Pass 2)**. Đọc `.gtm-docs/2_doc_recipes/mapping_rules.md` cho mục `[Tên tài liệu, ví dụ: 01_one_pager.md]`. Chỉ nạp các file được chỉ định trong `.gtm-docs/1_knowledge_base/`.
> Áp dụng **Luật 3 (Interactive Gap Gate)**: Nếu thiếu bất kỳ thông tin bắt buộc nào, HÃY DỪNG LẠI, đưa ra phương án phán đoán từ code (với nhóm suy luận được) hoặc hỏi thẳng (với nhóm không suy luận được) thành danh sách đánh số để tôi xác nhận. Chỉ sau khi tôi xác nhận và bạn đã lưu ngược vào `01_business_context.md`, mới tiến hành xuất file vào `.gtm-docs/3_outputs/`."

### Prompt 4: Kiểm duyệt chéo (Red-Team Review)
> "Đóng vai **Red-Team Reviewer (Pass 3)**. Đối chiếu toàn bộ nội dung file `.gtm-docs/3_outputs/[tên_file].md` với kho sự thật trong `.gtm-docs/1_knowledge_base/`. Liệt kê tất cả các câu chữ đang hứa vượt quá năng lực thực tế của code, các số liệu chưa có nguồn, hoặc chỗ nhầm lẫn giữa mô hình SaaS và Product để tôi chỉnh sửa trước khi phát hành."