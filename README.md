# code-to-gtm-docs

Skill cho AI coding agent (Claude Code, Cursor, Codex, Gemini CLI…): đọc codebase, dựng kho tri thức có trích dẫn file, rồi xuất 6 tài liệu bán hàng & tư vấn giải pháp cho sản phẩm SaaS hoặc On-premise.

Tài liệu đầu ra: One-Pager, Pitch Deck, Product Catalog, Datasheet, Solution Proposal, Whitepaper.

## Cách hoạt động
1. **Pha 1:** agent quét nông rồi khoan sâu codebase, ghi sự thật kỹ thuật vào `.gtm-docs/1_knowledge_base/`, mỗi dòng kèm `[ref: path]`.
2. **Pha 2:** agent chỉ đọc kho tri thức. Thiếu thông tin thương mại (giá, SLA, CTA, case study, chứng chỉ) thì dừng và hỏi bạn; câu trả lời được lưu lại để tái dùng.
3. **Kiểm duyệt:** lint cấu trúc, kiểm tra giọng văn và khóa dữ kiện, Red-Team review, rồi xuất bản sạch.

Không bịa số liệu, ROI, SLA, chứng chỉ, tên khách hàng: thiếu thì gắn `[TBD]`.

## Cài đặt
```bash
./install.sh claude-user              # Claude Code, mọi dự án
./install.sh claude-project <dự_án>   # Claude Code, một dự án
./install.sh cursor <dự_án>           # Cursor
./install.sh agents-md <dự_án>        # Codex, Gemini CLI và agent đọc AGENTS.md
```
Cần Python 3 (chỉ thư viện chuẩn). Adapter Cursor và `agents-md` chưa được kiểm thử trên agent thật.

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
docs/legacy/              # bản playbook gốc (tham khảo)
```

## Giấy phép
MIT, xem `LICENSE`. Thành phần của [write-like-an-expert](https://github.com/dongocquy/write-like-an-expert) (MIT) xem `NOTICE.md`.
