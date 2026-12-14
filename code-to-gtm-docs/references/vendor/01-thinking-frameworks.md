# 01 · Bảy khung lập luận cho văn bản chuyên gia

Mục lục: Cách chọn khung · PREP · PAS · SCQA · What–So What–Now What · STAR · BAB · Story–Lesson–Application · Bảng đối chiếu nhanh · Lỗi chung của cả bảy khung.

Mỗi khung gồm: dùng khi nào · luồng bắt buộc · bản mẫu tiếng Việt · lỗi thường gặp · checklist trước khi giao.

Nguyên tắc chung: **khung là xương sống, không phải nhãn dán**. Bản cuối không in `[Kết luận]`, `**Point:**` hay `(Situation)`. Người đọc chỉ thấy văn xuôi chảy theo đúng thứ tự ấy.

---

## Cách chọn khung

Hỏi ba câu, theo thứ tự:

1. Người đọc phải **làm gì** sau khi đọc? (duyệt / chọn / hiểu / đổi cách làm / nhớ một nguyên tắc)
2. Trong tay mình có **gì mạnh nhất**? (một kết luận rõ / một nỗi đau / một bộ dữ kiện / một câu chuyện)
3. Văn bản này **đứng tên ai**? (công ty, một người, một nhóm)

Trả lời xong, tra bảng ở `SKILL.md`. Ba tình huống dễ chọn sai:

- *Báo cáo quý* không mặc định là SCQA. Nếu tin xấu và cần sếp quyết ngay, PAS mạnh hơn.
- *Bài blog* không mặc định là kể chuyện. Nếu mục đích là dạy một quy trình, BAB gọn hơn.
- *Post-mortem* không mặc định là STAR. Nếu bài phải chứng minh "chúng tôi đã đúng khi đổi hướng", PREP mạnh hơn.

---

## 1. PREP — Point · Reason · Example · Point

**Dùng khi:** bảo vệ một quan điểm, phản biện một đề xuất, chọn giữa hai phương án, trả lời "nên làm A hay B".

**Luồng bắt buộc**

| Bước | Nội dung | Độ dài mục tiêu |
| --- | --- | --- |
| P1 | Kết luận thành một câu khẳng định, có chủ thể và hành động | 15–35 từ, câu đầu tiên |
| R | Lý do gốc, không phải lý do phụ. Một lý do, tối đa hai | 1 đoạn |
| E | Bằng chứng: số, mốc thời gian, ca cụ thể, tên hệ thống | 1–2 đoạn, phải có ít nhất 1 dữ liệu |
| P2 | Chốt lại thành việc cần làm, kèm mốc hoặc người | 1–3 câu, không lặp câu P1 |

**Bản mẫu**

> Chúng tôi nên hoãn nâng cấp cổng thanh toán sang quý sau và xử lý lỗi timeout trước.
>
> Lý do không nằm ở chi phí hạ tầng mà ở chỗ lỗi timeout hiện chiếm 1,8% giao dịch, tức là phần lớn sự cố khách hàng báo trong tháng 11. Nâng cấp mà chưa xử lý lỗi gốc sẽ đẩy tỷ lệ này lên khi lưu lượng tăng.
>
> Ngày 12/03, đỉnh 2.400 giao dịch/phút làm 180.000 đơn hàng phải thử lại, p95 lên 37 giây. Đội 3 kỹ sư đã tái hiện được lỗi trong môi trường staging.
>
> Đề nghị chốt: dừng gói nâng cấp, dồn 3 kỹ sư xử lý timeout trong 6 tuần, mốc kiểm tra 15/05.

**Lỗi thường gặp**

- Câu 1 mở bằng bối cảnh ("Trong bối cảnh lưu lượng tăng…") — mất quyền lực của PREP.
- Lý do và bằng chứng trộn thành một khối: người đọc không phân biệt được đâu là suy luận, đâu là số.
- P2 lặp nguyên văn P1, không thêm mốc hành động.
- Bằng chứng là "nhiều khách hàng phản ánh" — không phải bằng chứng.

**Checklist:** câu 1 có phải khẳng định (không phải câu hỏi, không phải "có nhiều ý kiến") · có ít nhất một con số hoặc mốc thời gian · P2 có động từ hành động · không có nhãn `P/R/E`.

---

## 2. PAS — Problem · Agitate · Solution

**Dùng khi:** pitching thay đổi, bán giải pháp nội bộ, cảnh báo rủi ro, xin ngân sách cho việc chưa ai muốn làm.

**Luồng bắt buộc**

| Bước | Nội dung | Bẫy |
| --- | --- | --- |
| P | Vấn đề cụ thể, đo được, đang diễn ra | Nêu vấn đề cảm tính ("hiệu quả chưa cao") |
| A | Hệ quả nếu không làm: chi phí, rủi ro, cơ hội mất đi. Càng cụ thể càng mạnh | Kể lể cảm xúc thay vì quy ra tiền/thời gian |
| S | Giải pháp trúng đúng vấn đề đã nêu, có phạm vi và mốc | Giải pháp ôm đồm, không liên quan trực tiếp đến A |

**Bản mẫu**

> Mỗi tháng đội vận hành mất 62 giờ đối soát thủ công vì cổng thanh toán không trả về mã đối chiếu.
>
> Nếu giữ nguyên, đến quý 3 con số này thành 186 giờ, tương đương 1,2 nhân sự toàn thời gian, và chúng ta vẫn không có bằng chứng khi ngân hàng đối chiếu sai. Rủi ro lớn hơn: mỗi lần kiểm toán, đội phải dựng lại toàn bộ lịch sử bằng tay.
>
> Giải pháp là bổ sung mã đối chiếu vào payload, làm trong 3 sprint, phối hợp với đối tác VNP. Sau đó, đối soát chuyển sang tự động cho 92% giao dịch, phần còn lại do người xử lý trong ngày.

**Lỗi thường gặp**

- A kéo dài thành khổ tâm lý, không có số.
- P và S không khớp: vấn đề là đối soát, giải pháp là mua hệ thống CRM.
- S không có phạm vi: "cần chuyển đổi số toàn diện".

**Checklist:** A phải trả lời được "nếu không làm thì mất gì, trong bao lâu" · S phải dùng lại đúng từ khóa của P · có ít nhất một mốc thời gian ở S.

---

## 3. SCQA — Situation · Complication · Question · Answer

**Dùng khi:** báo cáo chiến lược, đề xuất dự án trình cấp quyết định, tài liệu cần sự đồng thuận trước khi bàn giải pháp. SCQA mạnh nhất khi người đọc đã đồng ý phần nền và cần thấy nút thắt mới.

**Luồng bắt buộc**

| Bước | Nội dung | Lưu ý |
| --- | --- | --- |
| S | Thực tế đã được cả hai bên thừa nhận, không gây tranh cãi | Không nhét đánh giá vào S |
| C | Cái mới làm S không còn đúng: sự cố, đối thủ, chính sách, chi phí | C là biến cố, không phải lời phàn nàn |
| Q | Câu hỏi trọng tâm, một câu, đúng thứ người đọc đang tự hỏi | Có thể không in dấu hỏi, nhưng phải là câu hỏi thật |
| A | Câu trả lời chiến lược, đủ cụ thể để hành động | Chỉ một hướng, không liệt kê 5 phương án |

**Bản mẫu**

> Năm 2025, hệ thống thanh toán nội bộ xử lý ổn định ở mức 1.200 giao dịch/phút, chi phí vận hành ổn định.
>
> Từ tháng 2, lượng giao dịch giờ cao điểm tăng lên 2.400 giao dịch/phút. Ngày 12/03, hệ thống vượt ngưỡng chịu tải và p95 lên 37 giây.
>
> Vậy làm sao giữ cam kết 99,95% khi lưu lượng còn tăng trong 6 tháng tới?
>
> Câu trả lời là tách luồng đối soát ra khỏi luồng thanh toán trong 2 giai đoạn, dùng lại hạ tầng hiện có và chỉ bổ sung 2 node. Tổng chi phí 4,2 tỷ đồng, thấp hơn 40% so với phương án thay cổng.

**Lỗi thường gặp**

- S dài 3 đoạn trong khi C chỉ một câu: mất cân bằng, người đọc chờ mãi mới tới vấn đề.
- Q bị bỏ qua, nhảy thẳng từ C sang A: người đọc không thấy mình được hỏi.
- A là danh sách 5 sáng kiến: đó là dàn ý, chưa phải câu trả lời.

**Checklist:** S không chứa từ đánh giá ("yếu", "kém") · C có mốc thời gian hoặc số · Q đúng một câu · A chỉ một hướng chính.

---

## 4. What–So What–Now What

**Dùng khi:** cập nhật tiến độ, phân tích xu hướng thị trường/công nghệ, bản tin nội bộ, phần "tình hình" trong báo cáo tháng.

**Luồng bắt buộc**

| Bước | Nội dung | Bẫy |
| --- | --- | --- |
| What | Dữ kiện khách quan: số, mốc, sự kiện. Không bình luận | Trộn nhận định vào phần số |
| So What | Ý nghĩa với doanh thu, chi phí, rủi ro, năng lực đội | Nhắc lại What bằng từ khác |
| Now What | Việc làm ngay: ai, làm gì, khi nào | "Cần theo dõi thêm" — không phải việc làm |

**Bản mẫu**

> Tuần 24, tỷ lệ lỗi thanh toán là 1,8%, tăng từ 0,6% ở tuần 21. Toàn bộ lỗi tập trung ở nhóm thẻ tín dụng của một đối tác.
>
> Với biên lợi nhuận hiện tại, 1,2 điểm phần trăm tăng thêm tương đương 4,2 tỷ đồng chi phí hoàn tiền mỗi năm nếu giữ nguyên. Khách hàng doanh nghiệp đã gửi 2 công văn hỏi về SLA.
>
> Việc cần làm: đội hạ tầng chủ trì rà soát cấu hình timeout trước thứ Sáu 19/06, đội CSKH gửi bản cập nhật cho 12 khách hàng bị ảnh hưởng trong tuần này.

**Lỗi thường gặp**

- So What chỉ là câu cảm thán: "điều này rất đáng lo ngại".
- Now What thiếu người hoặc thiếu mốc.
- What dùng số không nguồn, không mốc đo.

**Checklist:** What có ít nhất 2 dữ kiện · So What quy được ra tiền, thời gian hoặc rủi ro · Now What có chủ thể + hạn.

---

## 5. STAR — Situation · Task · Action · Result

**Dùng khi:** case study, post-mortem, báo cáo thành tích, phần "kết quả nổi bật" trong hồ sơ năng lực.

**Luồng bắt buộc**

| Bước | Nội dung | Bẫy |
| --- | --- | --- |
| S | Bối cảnh đủ để người ngoài hiểu, có mốc | Kể lịch sử công ty từ khi thành lập |
| T | Mục tiêu đo được, có ngưỡng | "Nâng cao chất lượng" |
| A | Việc đã làm, theo trình tự, có vai trò của mình | Ẩn chủ thể, dùng câu bị động |
| R | Kết quả trước/sau, cùng đơn vị đo | Chỉ nêu số tuyệt đối, không có mốc so sánh |

**Bản mẫu**

> Tháng 1/2026, cổng thanh toán nội bộ phục vụ 14 hệ thống, đỉnh 1.200 giao dịch/phút, chưa có cơ chế cảnh báo sớm.
>
> Mục tiêu đặt ra là giữ p95 dưới 2 giây ở mức 2.400 giao dịch/phút và đưa tỷ lệ lỗi về dưới 0,5% trước tháng 6.
>
> Đội 3 kỹ sư đã tách hàng đợi đối soát, thêm 2 node, dựng bảng cảnh báo p95 theo phút và tập diễn sự cố hai tuần một lần.
>
> Đến tháng 6/2026, p95 là 1,4 giây ở đỉnh 2.400 giao dịch/phút, tỷ lệ lỗi 0,4%, cam kết SLA 99,95% được giữ trong 6 tháng liên tiếp.

**Lỗi thường gặp**

- R kể hoạt động ("đã họp 12 buổi") thay vì kết quả.
- A không nêu vai trò: không ai biết phần nào là của người viết.
- S và T lẫn nhau, khiến phần A phải giải thích lại.

**Checklist:** T có ngưỡng số · R có mốc so sánh (trước/sau, kỳ trước, mục tiêu) · A chia được thành 3–5 việc.

---

## 6. BAB — Before · After · Bridge

**Dùng khi:** bài chuyển tư duy, tài liệu đào tạo, thông báo thay đổi quy trình nội bộ, nội dung enablement cho đội bán hàng.

**Luồng bắt buộc**

| Bước | Nội dung | Bẫy |
| --- | --- | --- |
| Before | Cảnh vật quen thuộc của người đọc, có chi tiết cụ thể | Miêu tả nỗi đau chung chung |
| After | Trạng thái sau khi đổi, mô tả bằng cảnh làm việc | Hứa hẹn không có mốc |
| Bridge | Phương pháp, công cụ, lộ trình — cầu phải ngắn và bước được | Nhảy từ After sang "hãy đổi đi" |

**Bản mẫu**

> Hiện tại, mỗi bản đề xuất phải chờ trưởng phòng đọc xong mới biết thiếu gì. Trung bình 4 ngày, có bản quay lại 3 lần.
>
> Sau khi đổi, người viết tự kiểm được trước khi gửi: một bảng 6 dòng, điền trong 10 phút, biết ngay chỗ nào chưa đủ. Thời gian duyệt xuống còn 1 ngày.
>
> Cầu nối gồm hai việc: dùng mẫu 6 dòng trong tuần này, và mỗi thứ Sáu dành 30 phút rà chung 3 bản gần nhất.

**Lỗi thường gặp**

- After là khẩu hiệu ("trở thành đội ngũ chủ động").
- Bridge dài hơn Before + After cộng lại — người đọc mất động lực.
- Không có mốc thời gian ở Bridge.

**Checklist:** Before có ít nhất một chi tiết đời thường · After có số hoặc trạng thái đo được · Bridge có bước đầu tiên làm được trong 7 ngày.

---

## 7. Story–Lesson–Application

**Dùng khi:** blog cá nhân, kịch bản podcast, bài thought-leadership đăng LinkedIn/Facebook, phần mở đầu hội thảo.

**Luồng bắt buộc**

| Bước | Nội dung | Bẫy |
| --- | --- | --- |
| Story | Một chuyện thật, có thời điểm, có người, có chi tiết bất ngờ | Chuyện chung chung kiểu "có lần tôi gặp một khách hàng" |
| Lesson | Một nguyên tắc, phát biểu được trong một câu | Rút ra 4 bài học |
| Application | Cách người đọc áp dụng, có bước cụ thể | Kết bằng lời động viên |

**Bản mẫu**

> Năm 2024, tôi viết một đề xuất 40 trang cho hội đồng. Tôi chuẩn bị ba tuần, in bìa cứng. Cuộc họp kéo dài 25 phút và câu hỏi đầu tiên là: "Vậy anh muốn chúng tôi quyết điều gì?"
>
> Tôi học được một điều: người ra quyết định không đọc để hiểu, họ đọc để tìm câu trả lời cho một câu hỏi họ đã có sẵn.
>
> Từ đó, mỗi văn bản tôi viết đều bắt đầu bằng một câu trả lời, và trang đầu tiên chỉ có một việc cần quyết. Nếu bạn đang chuẩn bị một đề xuất, thử viết câu đó trước, rồi mới viết phần còn lại.

**Lỗi thường gặp**

- Story không có chi tiết cụ thể: người đọc không tin.
- Lesson biến thành khẩu hiệu ("hãy luôn lắng nghe khách hàng").
- Application nói "hãy thử" mà không nói thử gì.

**Checklist:** Story có mốc thời gian + một chi tiết không ai đoán trước · Lesson một câu · Application có một việc làm được ngay.

---

## Bảng đối chiếu nhanh

| | Câu đầu tiên | Trọng tâm giữa bài | Câu cuối | Đơn vị mạnh nhất |
| --- | --- | --- | --- | --- |
| PREP | Kết luận | Bằng chứng | Việc cần làm | Số + ca |
| PAS | Vấn đề | Chi phí không hành động | Giải pháp có phạm vi | Chi phí cơ hội |
| SCQA | Bối cảnh | Nút thắt | Hướng chiến lược | Biến cố |
| W–SW–NW | Dữ kiện | Tác động | Việc làm ngay | Số + hệ quả |
| STAR | Bối cảnh | Cách làm | Kết quả | Trước/sau |
| BAB | Hiện trạng | Trạng thái đích | Phương pháp | Cảnh làm việc |
| S–L–A | Chuyện | Nguyên tắc | Cách áp dụng | Chi tiết thật |

## Lỗi chung của cả bảy khung

1. **In nhãn cấu trúc.** Bản cuối phải đọc như văn, không như biểu mẫu.
2. **Mở bằng định nghĩa.** "Chuyển đổi số là gì" chỉ phù hợp với tài liệu đào tạo, không phù hợp với người ra quyết định.
3. **Cân bằng giả.** Mỗi khung có phần nặng nhất (bằng chứng ở PREP, chi phí ở PAS). Chia đều số chữ cho các phần là dấu hiệu viết theo khuôn.
4. **Thiếu người chịu trách nhiệm.** Khung nào cũng phải trả lời được "ai làm, khi nào" ở cuối, trừ Story–Lesson–Application.
5. **Kết bằng động viên.** Bỏ "Hy vọng bài viết giúp ích". Kết bằng việc, bằng câu hỏi, hoặc bằng một câu chốt có nội dung.
