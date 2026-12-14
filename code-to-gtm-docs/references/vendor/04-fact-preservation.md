# 04 · Khóa dữ kiện khi biên tập

Biên tập được phép đổi câu, đổi trật tự, đổi cách viết số cho đẹp. Không được đổi **giá trị** và không được đổi **mức chắc chắn**.

Một con số sai làm mất cả văn bản. Một chữ *chưa* bị bỏ làm người đọc hiểu ngược. Đây là tầng không được phép sáng tạo.

---

## 1. Danh sách khóa

### Khóa tuyệt đối (không đổi dù một ký tự)

| Loại | Ví dụ | Ghi chú |
| --- | --- | --- |
| Số, phần trăm | 1,8% · 62 giờ · 180.000 đơn | Được đổi dấu thập phân cho nhất quán, không đổi giá trị |
| Đơn vị | giao dịch/phút · tỷ đồng · điểm phần trăm | Không tự đổi đơn vị để "dễ đọc" |
| Mốc thời gian | 12/03 · tháng 6/2026 · quý 3 · tuần 24 | Không làm tròn, không đổi định dạng ngày/tháng |
| Tên riêng | Nguyễn Văn A · VNP · Techcombank | Viết đúng như nguồn |
| Tên sản phẩm, hệ thống | Cổng thanh toán nội bộ · POS Gateway | Không dịch, không viết tắt tự do |
| Chức danh | Giám đốc Công nghệ | Không nâng/hạ |
| Số hiệu văn bản, mã hợp đồng | 12/QĐ-UBND · HĐ-2026-014 | Tuyệt đối nguyên văn |
| Trích dẫn | Câu trong ngoặc kép | Không sửa chính tả trong trích dẫn |

### Khóa nghĩa (dễ bị bỏ nhất)

Nhóm này không phải số nên khi biên tập rất dễ rơi. Bỏ một chữ là đổi nghĩa cả câu.

| Từ | Nếu bỏ, người đọc hiểu thành |
| --- | --- |
| *chưa* | đã làm |
| *không*, *chẳng* | có |
| *trừ*, *ngoại trừ*, *không bao gồm* | bao gồm tất cả |
| *chỉ*, *duy nhất* | nhiều hơn |
| *tối đa*, *không quá* | không giới hạn |
| *tối thiểu*, *ít nhất* | tuỳ ý |
| *một phần* | toàn bộ |
| *dự kiến* | đã xảy ra |

Phép thử: đọc câu đã sửa, hỏi *câu này có khẳng định nhiều hơn bản gốc không?* Nếu có, đã bỏ mất một từ khóa.

---

## 2. Bậc chắc chắn

Bảy mức, từ chắc nhất xuống. Không được nhảy bậc.

| Bậc | Từ | Nghĩa |
| --- | --- | --- |
| 1 | *đã*, *đang* | xảy ra rồi / đang xảy ra |
| 2 | *sẽ* | cam kết, có quyết định |
| 3 | *phải* | bắt buộc |
| 4 | *dự kiến*, *kế hoạch* | có chủ đích, chưa chốt |
| 5 | *đề xuất*, *kiến nghị* | chờ duyệt |
| 6 | *có thể*, *khả năng* | chưa quyết |
| 7 | *ước tính*, *sơ bộ* | chưa kiểm chứng |

**Sai thường gặp khi biên tập**

| Bản gốc | Bản sửa sai | Vì sao sai |
| --- | --- | --- |
| *Đề xuất triển khai trong quý 3* | *Triển khai trong quý 3* | Bậc 5 → bậc 2: biến đề nghị thành quyết định |
| *Dự kiến tiết kiệm 4,2 tỷ* | *Tiết kiệm 4,2 tỷ* | Bậc 4 → bậc 1: biến dự báo thành kết quả |
| *Có thể giảm 18%* | *Giảm 18%* | Bậc 6 → bậc 1 |
| *Chưa kiểm thử trên production* | *Đã kiểm thử trên staging* | Đổi cả phủ định và đối tượng |

Được phép **hạ** bậc khi người dùng xác nhận. Không bao giờ tự **nâng** bậc.

---

## 3. Được phép làm gì

Được:

- Đổi cách viết số cho nhất quán toàn bài: *1.8%* → *1,8%* nếu bài dùng dấu phẩy thập phân.
- Đổi *180000* → *180.000* (thêm phân cách nghìn).
- Viết *4,2 tỷ đồng* thành *4,2 tỷ* nếu đơn vị đã rõ trong ngữ cảnh đoạn.
- Tách một câu dài thành hai, gộp hai câu ngắn thành một.
- Đổi trật tự ý trong cùng một đoạn, miễn quan hệ nhân quả không đảo.
- Đổi *tháng 6* thành *tháng 6/2026* nếu năm đã được xác lập ở đoạn trước.
- Bỏ từ đệm, từ thổi phồng, từ lặp.
- Đổi danh từ hoá thành động từ: *việc thực hiện đánh giá* → *đánh giá*.

Không được:

- Làm tròn số. *1,8%* không thành *2%*. *62 giờ* không thành *60 giờ*.
- Đổi đơn vị. *62 giờ* không thành *8 ngày* dù tương đương.
- Gộp hai số thành một tổng nếu nguồn không có tổng đó.
- Tính toán thêm. Nguồn có 62 giờ/tháng, tự nhân ra 744 giờ/năm là bịa.
- Đổi *tỷ* thành *triệu*, đổi VND sang USD.
- Thêm số để "câu văn chắc hơn".

---

## 4. Khi thiếu số liệu

Khung PREP cần bằng chứng ở mục Example. Khung STAR cần kết quả đo được ở mục Result. Thiếu số thì **không được viết số**.

Ba cách xử lý, theo thứ tự ưu tiên:

1. **Hỏi.** Một câu, gộp nhiều chỗ thiếu: *Mục bằng chứng cần một con số về tỷ lệ lỗi và một mốc thời gian — anh có sẵn chưa?*
2. **Để placeholder rõ ràng.** `[Điền số liệu thực tế]` hoặc `[Điền tỷ lệ lỗi quý 1]`. Placeholder phải nói cần điền gì, không chỉ nói "cần số".
3. **Đổi khung.** Nếu không có số nào, PREP mất chỗ dựa. Chuyển sang Story–Lesson–Application hoặc BAB, hai khung không bắt buộc số.

Không được: viết *khoảng 2%*, *gần 200.000 đơn*, *tăng đáng kể*. Ba cụm này tạo cảm giác có dữ liệu mà không có dữ liệu.

---

## 5. Khi nguồn tự mâu thuẫn

Ví dụ nguồn ghi *tỷ lệ lỗi 1,8%* ở phần mở và *1,6%* ở phần kết luận.

Không được tự chọn một số. Xử lý:

1. Ghi cả hai, kèm vị trí: *Nguồn ghi 1,8% ở phần 2 và 1,6% ở phần 5 — cần xác nhận.*
2. Nếu phải giao ngay, dùng số xuất hiện sau (thường là số đã cập nhật) và ghi chú một dòng cho người dùng.
3. Không lấy trung bình. Không chọn số "có lợi hơn cho lập luận".

---

## 6. Quy trình kiểm

```
1. Trích từ nguồn: mọi số, ngày, tên riêng, từ phủ định.
2. So với bản viết: đủ chưa, khớp chưa.
3. Kiểm thêm: bản viết có số nào không có trong nguồn không?
```

Tự động hoá:

```bash
python3 scripts/verify_facts.py <nguồn> <bản-viết>
```

Script trả `PASS` hoặc `MISMATCH` kèm danh sách lệch: số thiếu, số mới xuất hiện, từ phủ định bị mất.

Đọc kết quả theo ba nhóm:

- **Thiếu số** — có thể do cắt câu quá tay. Kiểm xem số đó có cần cho lập luận không.
- **Số mới** — luôn là lỗi. Số không có trong nguồn là số do máy tạo.
- **Mất phủ định** — lỗi nặng nhất. Sửa trước mọi lỗi khác.

---

## 7. Ví dụ diff

**Nguồn (ghi chú thô của người dùng)**

> quý 1 lỗi timeout 1,8% tổng giao dịch, quý 4 là 0,6%. đỉnh 2.400 giao dịch/phút hôm 12/03, 180.000 đơn phải thử lại, p95 37s. 3 kỹ sư, cần 6 tuần. mốc kiểm tra 15/05. chưa kiểm thử trên production. đối tác VNP chưa trả mã đối chiếu.

**Bản viết đúng**

> Tỷ lệ lỗi timeout quý 1 là 1,8%, tăng từ 0,6% ở quý 4. Ngày 12/03, đỉnh 2.400 giao dịch/phút làm 180.000 đơn phải thử lại, p95 lên 37 giây. Ba kỹ sư cần 6 tuần để xử lý, mốc kiểm tra 15/05. Lỗi chưa được kiểm thử trên production, và đối tác VNP chưa trả mã đối chiếu.

Giữ đủ: 1,8 · 0,6 · 2.400 · 12/03 · 180.000 · 37 · 3 · 6 · 15/05 · hai chữ *chưa*.

**Bản viết sai (dễ mắc nhất)**

> Lỗi timeout quý 1 ở mức 2%, tăng mạnh so với quý 4. Đỉnh 2.400 giao dịch/phút hôm 12/03 khiến gần 200.000 đơn phải thử lại, p95 lên 37 giây. Ba kỹ sư mất khoảng một tháng rưỡi, kiểm tra giữa tháng 5. Lỗi đã được kiểm thử trên production, đối tác VNP đang hoàn thiện mã đối chiếu.

Sáu lỗi trong hai câu: làm tròn 1,8 → 2; "gần 200.000" thay 180.000; "một tháng rưỡi" thay 6 tuần; "giữa tháng 5" thay 15/05; "đã được kiểm thử" thay "chưa"; "đang hoàn thiện" thay "chưa trả". Bản này đọc mượt hơn bản đúng, và đó chính là lý do nó nguy hiểm.

---

## 8. Checklist giao bài

- Mọi số trong bản viết đều có trong nguồn.
- Không có số nào bị làm tròn.
- Đơn vị không đổi.
- Mọi từ phủ định của nguồn còn nguyên.
- Không có bậc chắc chắn nào bị nâng.
- Không có cụm *khoảng*, *gần*, *đáng kể* thay cho số thật.
- `verify_facts.py` trả `PASS`.
- Nếu có placeholder, placeholder nói rõ cần điền gì.
