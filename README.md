# code-to-gtm-docs

Skill cho AI coding agent (Claude Code, Cursor, Codex, Gemini CLI…): đọc codebase, dựng kho tri thức có trích dẫn file, rồi xuất 6 tài liệu bán hàng & tư vấn giải pháp cho sản phẩm SaaS hoặc On-premise.

Tài liệu đầu ra: One-Pager, Pitch Deck, Product Catalog, Datasheet, Solution Proposal, Whitepaper.

## Cách hoạt động
1. **Pha 1:** agent quét nông rồi khoan sâu codebase, ghi sự thật kỹ thuật vào `.gtm-docs/1_knowledge_base/`, mỗi dòng kèm `[ref: path]`.
2. **Pha 2:** agent chỉ đọc kho tri thức. Thiếu thông tin thương mại (giá, SLA, CTA, case study, chứng chỉ) thì dừng và hỏi bạn; câu trả lời được lưu lại để tái dùng.
3. **Kiểm duyệt:** lint cấu trúc, kiểm tra giọng văn và khóa dữ kiện, Red-Team review, rồi xuất bản sạch.

Không bịa số liệu, ROI, SLA, chứng chỉ, tên khách hàng: thiếu thì gắn `[TBD]`.

## Cài đặt

Yêu cầu: **Python 3.8+** (chỉ dùng thư viện chuẩn cho các script kiểm duyệt).

### Cách 1: Cài nhanh qua `skills` CLI (khuyên dùng)
Hỗ trợ Claude Code, Cursor, Codex, Gemini CLI và các coding agent tương thích chuẩn Agent Skills:

```bash
npx skills add dongocquy/code-to-gtm-docs
```

### Cách 2: Cài thủ công từ mã nguồn
```bash
git clone https://github.com/dongocquy/code-to-gtm-docs.git
cd code-to-gtm-docs

./install.sh claude-user                     # Claude Code (toàn cục: ~/.claude/skills)
./install.sh claude-project /path/to/app     # Claude Code (riêng một dự án)
./install.sh cursor /path/to/app             # Cursor (.cursor/skills + rule .mdc)
./install.sh agents-md /path/to/app          # Codex, Gemini CLI (.agents/skills + AGENTS.md)
```

## Sử dụng
Trong repo sản phẩm, nói với agent: *"Dùng skill code-to-gtm-docs, khởi tạo `.gtm-docs/` và quét repo."* Các câu lệnh mẫu: `code-to-gtm-docs/references/prompts.md`.

## Cấu trúc
```
code-to-gtm-docs/
├── SKILL.md              # workflow
├── references/           # luật, mẫu, công thức, checklist Red-Team
│   └── vendor/           # tài liệu từ write-like-an-expert
└── scripts/
    ├── lint_outputs.py   # cấu trúc, từ cấm, bí mật, [ref]
    ├── polish_check.py   # giọng AI, khung, khóa dữ kiện
    └── vendor/write-like-an-expert/
```

## Giấy phép
MIT, xem `LICENSE`. Thành phần của [write-like-an-expert](https://github.com/dongocquy/write-like-an-expert) (MIT) xem `NOTICE.md`.
