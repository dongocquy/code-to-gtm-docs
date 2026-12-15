# Khung 6 tài liệu đầu ra

## Front matter bắt buộc (mọi file trong `3_outputs/`)
```yaml
---
doc: 01_one_pager
status: draft | reviewed | published | stale
readiness: internal-draft | sendable   # còn [TBD] thì bắt buộc internal-draft
sales_model: SaaS | Product | Both    # chỉ mô hình đã released; mô hình roadmap không ghi ở đây
audience: <đối tượng>
language: vi
built_from:
  - 1_knowledge_base/00_product_overview.md
  - 1_knowledge_base/01_business_context.md
  - 1_knowledge_base/modules/mod_01_core.md
synced_commit: <hash lúc viết>
reviewed: <ngày + file 4_reviews/...>
---
```
Trong bản nháp giữ `[ref: ...]` sau các câu có tính năng/thông số. Bản xuất bản sạch xóa `[ref]`, giữ `built_from` trong front matter.

---

## 01_one_pager (1–2 trang)
0. Dòng đầu: tên sản phẩm là gì, bằng một câu thường (không dùng viết tắt chưa giải nghĩa). Chưa `released` luồng cốt lõi: thêm nhãn "Preview" ở tiêu đề.
1. Tiêu đề + định vị 1 câu (dưới 25 từ, nêu lợi ích cho người đọc trước, cơ chế sau)
2. **Problem:** 3–4 nỗi đau (gạch đầu dòng ngắn)
3. **Agitate:** 1–2 câu hậu quả (không số liệu nếu không có nguồn)
4. **Solve:** 4–6 lợi ích dạng FAB (mỗi lợi ích: câu lợi ích in đậm + 1 dòng cơ chế)
5. Phù hợp với ai (ICP)
6. Bằng chứng, tách hai khối: **Bằng chứng khách hàng** (case study, số liệu triển khai thật, khách được phép nêu tên, chứng chỉ; nếu chưa có thì `[TBD]`) và **Bằng chứng kỹ thuật** (kết quả kiểm thử nội bộ, nói bằng ngôn ngữ nghiệp vụ, ghi rõ là kiểm thử nội bộ, không trình bày như bằng chứng khách hàng)
6b. Phạm vi hiện tại (nếu Preview): đã có / chưa có, không dùng thuật ngữ nội bộ
7. Mô hình triển khai/gói (1 dòng mỗi mô hình đã released; roadmap chỉ khi Luật 1.7 cho phép)
8. CTA

## 02_pitch_deck (10–15 slide)
Mỗi slide: **Action Title** (câu khẳng định), nội dung 3–5 ý, ghi chú diễn giả (speaker notes) ngắn, gợi ý hình ảnh/sơ đồ.
1. Tiêu đề + định vị
2. Bài toán của khách (Problem)
3. Cái giá của việc không đổi (Agitate)
4. Giải pháp tổng quan (sơ đồ)
5–9. Mỗi module một slide (FAB)
10. Khác biệt (cơ chế kỹ thuật cụ thể)
11. Kiến trúc & triển khai (SaaS vs Product)
12. Bảo mật & tích hợp (tóm tắt)
13. Case study / bằng chứng (hoặc `[TBD]`)
14. Gói & giá / mô hình license
15. Bước tiếp theo + CTA

## 03_product_catalog
1. Tổng quan hệ sinh thái + sơ đồ
2. Mỗi module: tên, mục đích, người dùng, 3–5 tính năng chính, module liên quan
3. Ma trận Nhu cầu × Module
4. Ma trận Module × Gói
5. Cách kết hợp module theo kịch bản điển hình
6. Liên hệ

## 04_datasheet
1. Thông tin sản phẩm (tên, phiên bản, mô hình triển khai)
2. Tính năng theo module (bảng)
3. Kiến trúc (tóm tắt)
4. Yêu cầu hạ tầng: bảng **SaaS** (trình duyệt, kết nối) và bảng **Product** (OS, CPU, RAM, ổ đĩa, DB, mạng, phần mềm đi kèm, air-gapped hay không)
5. Hiệu năng & giới hạn (kèm điều kiện đo)
6. Bảo mật (xác thực, phân quyền, mã hóa, audit)
7. Tích hợp & API
8. Ngôn ngữ, trình duyệt/thiết bị
9. Chứng chỉ & tuân thủ (từ `01`, không từ code)
10. Hỗ trợ & vòng đời phiên bản
Văn phong trung tính, không tính từ.

## 05_solution_proposal
1. Trang bìa (khách, ngày, phiên bản, mức bảo mật tài liệu)
2. Executive Summary (SCQA)
3. Hiện trạng & yêu cầu của khách
4. Phạm vi: In-scope / Out-of-scope (bảng)
5. Giải pháp đề xuất: ánh xạ yêu cầu → module/tính năng (bảng đối chiếu)
6. Kiến trúc đề xuất (theo SaaS hoặc Product)
7. Kế hoạch triển khai: khảo sát → cài đặt/onboarding → UAT → go-live → hỗ trợ (mốc & trách nhiệm hai bên)
8. SLA & hỗ trợ
9. Báo giá (license/subscription, triển khai, bảo trì hằng năm, điều kiện thanh toán, hiệu lực)
10. Giả định, ràng buộc, rủi ro
11. Phụ lục: datasheet rút gọn
Đầu tài liệu: `status: draft — cần Legal/Sales Lead duyệt`.

## 06_whitepaper
1. Tóm tắt điều hành (SCQA)
2. Bối cảnh ngành & thách thức (có trích dẫn nguồn do người dùng cung cấp)
3. Hệ quả của cách làm hiện tại
4. Mô hình/kiến trúc tham chiếu chuẩn (khách quan, không nhắc sản phẩm)
5. Tiêu chí đánh giá giải pháp (checklist cho người mua)
6. Cách một giải pháp như `<sản phẩm>` hiện thực hóa mô hình này (20–25%, từ kho tri thức)
7. Lộ trình áp dụng
8. Kết luận + CTA
9. Tài liệu tham khảo
