# 02 · Danh mục mẫu câu AI và cách viết lại

Dùng file này ở tầng câu. Đọc khi bản nháp còn nghe "đúng nhưng không ai nói thế", hoặc khi `scan_ai_voice.py` báo lỗi mà chưa biết sửa thế nào.

Mỗi mục gồm: dấu hiệu · ví dụ hỏng · vì sao hỏng · bản viết lại.

Nguyên tắc chung: **bỏ chữ không mang sự việc**. Một câu chỉ giữ lại những từ mà nếu xoá đi thì người đọc mất thông tin hoặc mất mức chắc chắn.

---

## 0. Cấm tuyệt đối

Không có ngoại lệ, không có "dùng một lần cho mượt".

| Nhóm | Câu cấm |
| --- | --- |
| Mở bài đà | *Trong bối cảnh hiện nay…*, *Trong kỷ nguyên số…*, *Trong thời đại 4.0…*, *Như chúng ta đã biết…* |
| Kết bài rỗng | *Hy vọng những thông tin trên sẽ hữu ích…*, *Hy vọng bài viết giúp bạn…*, *Tóm lại, …* |
| Dẫn dắt giả | *Nói một cách ngắn gọn:*, *Điều đáng chú ý là:*, *Quan trọng hơn cả:*, *Cần nhấn mạnh rằng:* |
| Filler chatbot | *Chắc chắn rồi!*, *Dưới đây là…*, *Nếu bạn cần thêm…*, *Hãy cho tôi biết nhé!* |
| Khẳng định rỗng | *Không thể phủ nhận rằng…*, *Ai cũng biết rằng…*, *Rõ ràng là…* |

Lý do chung: cả năm nhóm này đều **chiếm chỗ của thông tin**. Chúng không sai, chúng vô dụng, và người đọc chuyên nghiệp nhận ra ngay đó là câu do máy đệm vào.

---

## 1. Mở bài đà

**Ví dụ hỏng**

> Trong bối cảnh hiện nay, khi chuyển đổi số đang diễn ra mạnh mẽ trên toàn cầu, việc tối ưu hóa quy trình thanh toán đóng vai trò vô cùng quan trọng đối với sự phát triển bền vững của doanh nghiệp.

**Vì sao hỏng**

Ba tầng đệm trước khi vào việc: bối cảnh → xu hướng toàn cầu → tầm quan trọng. Người đọc phải đi qua 40 chữ để tới chữ đầu tiên có nội dung. Câu này đúng với mọi doanh nghiệp ở mọi thời điểm, nên nó không nói gì.

**Viết lại**

> Tỷ lệ lỗi thanh toán của chúng ta là 1,8%, gấp ba lần quý trước.

Hoặc khi cần giữ nhịp mở rộng:

> Quý 1, đội vận hành mất 62 giờ mỗi tháng để đối soát tay. Con số này sẽ thành 186 giờ vào quý 3.

**Quy tắc thay thế:** câu đầu tiên phải chứa một dữ kiện mà chỉ văn bản này mới nói. Nếu câu mở đầu đọc lên vẫn đúng khi dán vào báo cáo của công ty khác, xoá và viết lại.

---

## 2. Kết bài rỗng

**Ví dụ hỏng**

> Tóm lại, việc áp dụng các giải pháp trên sẽ góp phần nâng cao hiệu quả hoạt động và tạo đà phát triển bền vững cho doanh nghiệp trong tương lai.

**Vì sao hỏng**

"Góp phần", "tạo đà", "trong tương lai" — ba cụm làm mờ mọi thứ phía trước. Không ai biết mai làm gì.

**Viết lại**

> Chốt trong cuộc họp thứ Năm: dừng gói nâng cấp, dồn ba kỹ sư vào lỗi timeout, mốc kiểm tra 15/05.

**Các kiểu kết dùng được**

- Kết bằng việc: ai làm gì, khi nào, xong thì báo ai.
- Kết bằng một câu hỏi buộc người đọc trả lời: *Anh duyệt phương án tách luồng hay giữ nguyên và chấp nhận p95 ở mức 37 giây?*
- Kết bằng một câu chốt có nội dung, không có động từ khuyến khích: *Chi phí của việc chờ thêm một quý là 4,2 tỷ đồng.*

---

## 3. Dẫn dắt giả

**Ví dụ hỏng**

> Nói một cách ngắn gọn: chúng ta cần tối ưu. Điều đáng chú ý là: chi phí đang tăng. Quan trọng hơn cả: khách hàng đang mất niềm tin.

**Vì sao hỏng**

Người viết đã nói ngắn gọn được ngay từ đầu nhưng vẫn thêm câu báo hiệu. Ba câu này chỉ để trấn an người viết rằng mình đang có cấu trúc.

**Viết lại**

> Cần tối ưu. Chi phí tăng 18% trong hai quý. Hai khách hàng doanh nghiệp đã gửi công văn về SLA.

**Quy tắc:** nếu một câu chỉ có tác dụng báo rằng câu sau quan trọng, xoá nó. Câu sau tự chứng minh tầm quan trọng bằng nội dung.

---

## 4. Filler chatbot

**Ví dụ hỏng**

> Chắc chắn rồi! Dưới đây là bản đề xuất bạn yêu cầu. Nếu bạn cần thêm bất kỳ thông tin gì, đừng ngần ngại cho tôi biết nhé!

**Vì sao hỏng**

Văn bản đứng tên người dùng, gửi cho cấp trên. Ba câu này biến nó thành tin nhắn của trợ lý. Người nhận thấy ngay ai viết.

**Viết lại**

> Bỏ ba câu. Vào thẳng tiêu đề hoặc câu kết luận.

---

## 5. Thổi phồng

Danh sách theo dõi: *vô cùng*, *cực kỳ*, *tuyệt vời*, *hoàn hảo*, *đột phá*, *bứt phá*, *nâng tầm*, *chìa khóa thành công*, *mạnh mẽ*, *toàn diện*, *đáng kinh ngạc*, *không giới hạn*.

**Ví dụ hỏng**

> Giải pháp đột phá này sẽ nâng tầm toàn diện năng lực vận hành và tạo ra bước bứt phá mạnh mẽ.

**Vì sao hỏng**

Bốn tính từ, không có đơn vị đo. Người ra quyết định không mua tính từ; họ mua con số họ kiểm chứng được. Tính từ càng to, uy tín người viết càng nhỏ.

**Viết lại**

> Giải pháp rút thời gian đối soát từ 62 giờ xuống 6 giờ mỗi tháng.

**Mẹo:** mỗi lần định dùng một tính từ mạnh, thay bằng con số đứng sau nó. Không có con số thì sự thật là chưa đủ để nói mạnh.

---

## 6. Lặp cấu trúc

Đây là nhóm khó thấy nhất vì từng câu riêng lẻ đều ổn.

### 6.1. Tic tương phản

Khuôn: *Không phải X, mà là Y.* Giới hạn: **≤ 1 lần / 1.000 từ**.

**Ví dụ hỏng** (bốn lần trong một bài 400 từ)

> Đây không phải là vấn đề công nghệ, mà là vấn đề con người. Không phải chúng ta thiếu tiền, mà là thiếu thứ tự ưu tiên. Không phải khách hàng khó tính, mà là cam kết của chúng ta lỏng. Không phải do thị trường, mà là do nội tại.

**Vì sao hỏng**

Khuôn này tạo cảm giác sắc sảo giả. Dùng bốn lần liền thì người đọc thấy ngay cái máy đang gõ, và mỗi lần dùng lại làm câu yếu hơn lần trước.

**Viết lại — giữ một lần, phá ba lần**

> Vấn đề nằm ở con người, không ở công nghệ. Tiền có, thứ tự ưu tiên thì không. Khách hàng khó tính đúng như đã cam kết trong SLA. Và thị trường không phải nguyên nhân.

### 6.2. Bullet nhãn đậm

Khuôn: `- **Nhãn**: giải thích dài`. Giới hạn: **≤ 30% tổng số bullet**.

**Ví dụ hỏng**

> - **Tăng tốc độ**: rút ngắn thời gian xử lý đơn hàng.
> - **Giảm chi phí**: tiết kiệm chi phí vận hành.
> - **Nâng cao trải nghiệm**: cải thiện sự hài lòng của khách hàng.

**Vì sao hỏng**

Nhãn in đậm làm người viết tưởng mình đã có cấu trúc, nhưng phần sau dấu hai chấm chỉ là phần diễn giải lại nhãn. Ba dòng, không dòng nào có số.

**Viết lại**

> - Xử lý đơn từ 4,2 giờ xuống 50 phút.
> - Chi phí vận hành giảm 18% mỗi tháng, tương đương 620 triệu đồng một năm.
> - Số ticket hỏi trạng thái đơn giảm từ 1.400 xuống 210 mỗi tuần.

### 6.3. Mở câu trùng khuôn

Giới hạn: cùng một khuôn mở câu **≤ 2 lần / bài**.

**Ví dụ hỏng**

> Việc tối ưu quy trình giúp… Việc đào tạo nhân sự giúp… Việc đầu tư hạ tầng giúp…

**Viết lại**

> Tối ưu quy trình rút thời gian xử lý xuống 50 phút. Đào tạo nhân sự cắt 60% ticket lặp lại. Hạ tầng mới chịu được 2.400 giao dịch/phút.

### 6.4. Liệt kê ba cho đủ bộ

**Ví dụ hỏng**

> Yếu tố then chốt gồm: công nghệ, con người và quy trình.

**Vì sao hỏng**

Bộ ba là khuôn mặc định của máy. Nếu chỉ có hai yếu tố thật, viết hai. Nếu có năm, viết năm.

**Viết lại**

> Nút thắt nằm ở quy trình phê duyệt, không ở công nghệ.

---

## 7. Dấu câu kiểu máy dịch

| Dấu | Ngưỡng | Vấn đề |
| --- | --- | --- |
| Gạch ngang dài `—` | ≤ 2 / 1.000 từ | Tiếng Việt dùng dấu phẩy, chấm, hoặc ngoặc. Gạch ngang dày là dấu vết dịch máy. |
| Hai chấm `:` trong bullet | ≤ 1 / 5 bullet | Khuôn `Nhãn: giải thích` lặp lại thành biểu mẫu. |
| Chấm phẩy `;` nối mệnh đề | ≤ 2 / 1.000 từ | Người Việt viết tách câu. |
| Ngoặc kép Anh `"…"` | tuỳ ngữ cảnh | Trong văn bản tiếng Việt dùng `“…”` hoặc không dùng. |

**Chuyển hoá**

> Hệ thống mới — được thiết kế cho lưu lượng cao — giúp giảm độ trễ; đồng thời tăng độ ổn định.

> Hệ thống mới giảm độ trễ và tăng độ ổn định. Nó được thiết kế cho lưu lượng 2.400 giao dịch/phút.

---

## 8. Danh từ hoá và câu bị động

**Ví dụ hỏng**

> Việc thực hiện đánh giá lại toàn bộ quy trình đã được tiến hành bởi đội ngũ, qua đó góp phần vào việc nâng cao hiệu quả.

**Vì sao hỏng**

"Việc thực hiện đánh giá lại" — ba lớp danh từ cho một hành động. "Đã được tiến hành bởi" — giấu người làm. "Qua đó góp phần vào việc nâng cao" — không có kết quả.

**Viết lại**

> Đội vận hành rà lại quy trình trong hai tuần. Thời gian xử lý giảm từ 4,2 giờ xuống 50 phút.

**Quy tắc:** chủ thể thật phải đứng đầu câu. Nếu không tìm được chủ thể, đó là dấu hiệu mệnh đề chưa có thật.

---

## 9. Trạng từ đệm

*cơ bản*, *về cơ bản*, *thực sự*, *thực tế là*, *nhìn chung*, *có thể nói rằng*, *đáng lưu ý*.

**Ví dụ hỏng**

> Về cơ bản, có thể nói rằng giải pháp thực sự đã mang lại hiệu quả nhất định.

**Viết lại**

> Giải pháp rút thời gian xử lý xuống 50 phút.

**Phép thử:** xoá trạng từ. Nếu nghĩa không đổi, xoá luôn.

---

## 10. Nhịp câu đều

**Ví dụ hỏng**

> Chúng tôi phân tích dữ liệu. Chúng tôi xác định nguyên nhân. Chúng tôi đề xuất giải pháp. Chúng tôi triển khai thí điểm.

**Vì sao hỏng**

Bốn câu cùng độ dài, cùng chủ ngữ, cùng thì. Đọc lên như danh sách, không như lập luận. Văn người thật có câu dài câu ngắn theo trọng lượng thông tin.

**Viết lại**

> Chúng tôi phân tích dữ liệu ba tháng. Nguyên nhân lộ ra ở một chỗ: cổng thanh toán không trả mã đối chiếu. Thí điểm hai tuần trên 5% lưu lượng, tỷ lệ lỗi về 0,4%.

---

## 11. Được phép giữ

Đừng "làm sạch" những thứ sau, làm vậy là mất chất người viết:

- Thuật ngữ ngành đúng: *p95*, *SLA*, *churn*, *backlog*, *unit economics* khi bài viết cho người trong ngành.
- Từ Hán–Việt đúng ngữ cảnh quản trị, pháp lý, kỹ thuật: *thẩm quyền*, *phê duyệt*, *hiệu lực*, *đối soát*, *quy chuẩn*.
- Điệp ngữ có chủ ý để nhấn: *Không có dữ liệu. Không có quyết định.*
- Câu ngắn cụt có chủ ý: *Sai. Và sai từ tháng 2.*
- Giọng vùng miền đã có trong bản gốc.
- Từ nối tự nhiên khi cần chuyển ý dài: *nhưng*, *vì vậy*, *trong khi đó* — dùng ít, dùng đúng chỗ.

---

## 12. Quy trình sửa ba bước

1. **Xoá đệm.** Bỏ mọi câu không mang dữ kiện, mọi trạng từ đệm, mọi câu báo hiệu. Thường mất 15–25% số chữ mà không mất thông tin.
2. **Thay tính từ bằng số.** Mỗi tính từ mạnh phải có con số đứng sau, hoặc bị xoá.
3. **Phá nhịp.** Đọc to. Chỗ nào đọc đều đều như đọc bảng, tách một câu thành hai hoặc gộp hai câu thành một.

Kiểm lại bằng `python3 scripts/scan_ai_voice.py <file>`. Điểm dưới 15 là dùng được. Điểm dưới 10 là tốt.
