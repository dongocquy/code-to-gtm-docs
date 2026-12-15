# Mẫu file Kho tri thức (`.gtm-docs/1_knowledge_base/`)

Chuẩn mỗi dòng sự thật: `- <nội dung> [ref: path:line] {verified|inferred|documented-only} <maturity: implemented|wired|released>`
Ví dụ: `- Mã hóa trường SENSITIVE bằng AES-256-GCM [ref: src/crypto.ts:12] {verified} <implemented — chưa nối vào đường ghi, xem giới hạn>`

## Bảng điểm neo cần quét

| Vị trí | Trích xuất | Ghi vào |
|---|---|---|
| `README`, `docs/`, `ARCHITECTURE.md` | Mục tiêu, sơ đồ, tech stack | `00` |
| `Dockerfile`, `docker-compose.yml`, `k8s/`, `helm/`, `terraform/` | OS, CPU/RAM, DB, cache, GPU, Cloud vs On-prem vs Air-gapped, phụ thuộc dịch vụ ngoài (có cần Internet không) | `02` |
| `migrations/`, `schema.prisma`, `models/`, `entities/` | Đối tượng nghiệp vụ, multi-tenant (shared schema / schema per tenant / DB per tenant) | `02`, `03` |
| `auth/`, `middleware/`, `rbac/`, `security/` | OAuth2, SAML, LDAP, JWT, MFA, RBAC/ABAC, mã hóa, Audit Log | `03` |
| `routes/`, `controllers/`, `openapi.yaml` | Nhóm API, webhook, xuất/nhập dữ liệu | `04` |
| `frontend/pages/`, `app/`, `components/` | Màn hình, vai trò, luồng thao tác | `modules/` |
| `config/`, `.env.example`, `limits/`, `tests/k6/` | Giới hạn (kích thước file, rate limit), kết quả load test | `02` |
| `i18n/`, `locales/` | Ngôn ngữ hỗ trợ | `00`, `modules/` |
| `license*`, `LICENSE`, `package` deps | Cơ chế license (nếu Product), license phụ thuộc bên thứ ba có hạn chế thương mại | `02` |
| `billing/`, `plans/`, `feature flags`, `quota` | Gói, giới hạn theo gói, đơn vị tính phí thực tế trong code | `01` (chỉ gợi ý, cần xác nhận) |
| `.github/workflows/`, `CHANGELOG` | Nhịp phát hành, tính năng mới, tính năng bị bỏ | `00` |

## STATE.md
```markdown
# STATE
- sales_model: SaaS | Product | Both        # status: confirmed
- output_language: vi
- primary_audience: ...
- repos: [path1, path2]
- last_synced_commit: <hash>
## Tiến độ
| Bước | Trạng thái | Ghi chú |
|---|---|---|
| 1A overview | todo/done/approved | |
| 1B 02/03/04 | | |
| 1B modules | mod_01: ... | |
| Output 01..06 | draft/reviewed/published/stale | |
## Quyết định của người dùng
- <ngày>: ...
```

## 00_product_overview.md
```markdown
last_synced_commit: <hash>
# Tổng quan sản phẩm
## Mục tiêu hệ thống (1–3 câu, trung tính)
## Tech stack
## Mô hình triển khai hỗ trợ: SaaS [ref] / Product [ref] / Air-gapped [ref hoặc không]
## Danh sách module
| # | Module | Thư mục | Vai trò người dùng chính | Mức hoàn thiện (implemented/wired/released) |

Ghi thêm ngay dưới bảng: luồng cốt lõi nào chưa released (xác thực, API nghiệp vụ, UI chính…).
## Roadmap (chưa phát hành, KHÔNG dùng cho tài liệu đầu ra)
## Đã loại bỏ
```

## 01_business_context.md
Mọi mục: giá trị + `status: confirmed|tbd|suggested` + ngày + người xác nhận + `publishable: yes|no`.
```markdown
# Bối cảnh thương mại
## Định vị 1 câu
## ICP: ngành, quy mô, chức danh người quyết định / người dùng / người ảnh hưởng
## 3–4 nỗi đau khách hàng (kèm module giải quyết)
## 4–6 lợi ích nổi bật (FAB đã chọn)
## Điểm khác biệt (chỉ nêu cái chứng minh được bằng kho tri thức)
## Bằng chứng tin cậy: case study, khách hàng được phép nêu tên, chứng chỉ, giải thưởng, số liệu đã kiểm chứng
## Mô hình & Gói
### SaaS: gói (Starter/Pro/Enterprise…), đơn vị tính phí, giá, SLA uptime, hỗ trợ, onboarding
### Product: mô hình license (server/core/user), giá, phí bảo trì hằng năm, lộ trình khảo sát→cài đặt→UAT→go-live, hỗ trợ
## Điều khoản chung: hỗ trợ, đào tạo, bảo hành
## CTA: hotline, email, link đặt lịch, website, đại diện
## Đối thủ/giải pháp thay thế (chỉ khi người dùng cung cấp)
## Hạn chế công bố (thông tin không được đưa ra ngoài)
```

## 02_architecture_infra.md
Kiến trúc tổng thể (kèm sơ đồ mô tả dạng text/mermaid), thành phần, luồng dữ liệu, multi-tenant, backup/restore, HA/scale (chỉ cái thấy trong code/config), **SaaS:** vận hành, môi trường, vùng dữ liệu. **Product:** yêu cầu phần cứng/phần mềm (OS, CPU, RAM, ổ đĩa, DB + phiên bản, cache, reverse proxy), hỗ trợ air-gapped, cách cài/nâng cấp. Giới hạn hệ thống (file size, rate limit). Kết quả load test (kèm điều kiện đo). Phụ thuộc bên thứ ba (dịch vụ ngoài, license).

## 03_security_compliance.md
Xác thực, phân quyền, mã hóa at-rest / in-transit, quản lý khóa/bí mật (cơ chế), tách dữ liệu, Audit Log (nội dung ghi, thời gian lưu nếu cấu hình), quản lý phiên, bảo vệ chung (rate limit, CSRF, validation). Cuối file: mục **"Chứng chỉ/Tuân thủ"** để trống, trỏ sang `01_business_context.md` (không suy từ code).

## 04_integrations_api.md
Kiểu API (REST/GraphQL/gRPC), nhóm endpoint, xác thực API, webhook (sự kiện), SSO, kết nối bên thứ ba có sẵn, import/export (định dạng), versioning, giới hạn.

## modules/mod_XX_<tên>.md
```markdown
# Module: <Tên theo glossary>
trạng thái: released | wired | implemented
thư mục: <paths>
## Mục đích nghiệp vụ
## Vai trò người dùng (Admin / Manager / Staff…)
## Luồng thao tác chính (đánh số)
## Danh sách tính năng thực tế
- ... [ref: ...] {verified}
## Bảng FAB
| Feature [ref] | Advantage | Benefit (kinh doanh) | Đo được bằng gì (hoặc [TBD]) |
## Giới hạn hiện tại (kể cả phụ thuộc chưa nối: tính năng nào cần thành phần nào chưa released)
## Roadmap (nội bộ)
```
Cột Benefit chỉ mô tả lợi ích logic từ tính năng. Không đưa con số tiết kiệm nếu không có bằng chứng.

## 05_glossary.md
| Thuật ngữ chính thức | Tên viết tắt/không dùng | Định nghĩa 1 dòng | Dùng cho (sản phẩm/module/gói/đơn vị tính phí) |

## deals/<khách>.md (cho Solution Proposal)
Tên khách (publishable?), ngành, hiện trạng (hệ thống đang dùng, quy mô user/dữ liệu), yêu cầu & tiêu chí chọn thầu, phạm vi In/Out-of-scope, ràng buộc (air-gapped, tích hợp hệ thống sẵn có), ngân sách, timeline mong muốn, người ra quyết định, báo giá riêng, điều khoản đặc biệt. Tất cả có `status`.
