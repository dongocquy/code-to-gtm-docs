# Câu lệnh gợi ý cho người dùng

Skill tự nhận diện qua mô tả. Dùng khi muốn chỉ định rõ bước.

**Khởi tạo + Pha 1A**
> Dùng skill code-to-gtm-docs. Khởi tạo `.gtm-docs/` và quét nông repo để lập `00_product_overview.md`. Dừng lại cho tôi duyệt danh sách module.

**Pha 1B**
> Tiếp tục code-to-gtm-docs. Bản đồ module đã duyệt. Viết `02`, `03`, `04`, `modules/`, `05_glossary`, mọi sự thật có `[ref]`. Dừng lại.

**Pha 2 (mỗi tài liệu)**
> Tiếp tục code-to-gtm-docs. Viết `<01_one_pager | 02_pitch_deck | ...>` cho đối tượng `<CEO/CIO...>` mô hình `<SaaS/Product>`. Chạy Gap Gate trước.

**Proposal cho khách cụ thể**
> Viết Solution Proposal cho `<khách>`. Hỏi tôi thông tin hiện trạng/phạm vi/báo giá trước, lưu vào `deals/<khách>.md`.

**Red-Team**
> Red-Team review `3_outputs/<file>.md` theo `review-checklist.md`, ghi báo cáo vào `4_reviews/`.

**Xuất bản sạch**
> Tài liệu `<file>` đã duyệt. Chạy lint `--publish`, xóa `[ref]`, liệt kê các `[TBD]` còn lại.

**Cập nhật theo commit mới**
> Chạy chế độ cập nhật của code-to-gtm-docs: diff từ `last_synced_commit`, chỉ sửa module bị ảnh hưởng, báo output nào `stale`.

**Chuyển định dạng**
> Chuyển `3_outputs/02_pitch_deck.md` sang `.pptx` (đã qua review).
