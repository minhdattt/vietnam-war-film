# Chiến tranh Việt Nam: bảng beat (bản nháp để duyệt)

14 câu, khoảng 60 giây, chưa có giọng đọc nên thời lượng sẽ được tính chính xác sau (make_beats.py chưa chạy trên thiết bị này; đã tự kiểm tra tay: không có chữ số trong lời đọc, không câu nào quá 22 từ, thời gian chỉ đi tiến sau đoạn mở đầu).

Hero = thứ duy nhất camera hướng vào (mọi thứ khác mờ đi). Typed = chữ vẽ bằng code.

| # | Narration | Hero trên màn hình | Typed |
|---|---|---|---|
| 1 | Ngày 30 tháng 4 năm 1975, xe tăng đâm sập cổng Dinh Độc Lập, ở Sài Gòn. | ngày tháng cỡ lớn, rồi ghim bản đồ Sài Gòn; ảnh Dinh Độc Lập (ghi rõ: ảnh hiện nay) | 30.4.1975 · SÀI GÒN |
| 2 | Gần ba mươi năm chiến tranh khép lại trong một buổi sáng. | bộ đếm lên 30 NĂM | 30 NĂM |
| 3 | Sáu mươi giây cho ba mươi năm lịch sử. | vòng bút đỏ quanh ảnh; tiêu đề | CHIẾN TRANH VIỆT NAM · 1945–1975 |
| 4 | Ba mươi năm trước, ngày 2 tháng 9 năm 1945, ông Hồ Chí Minh đọc Tuyên ngôn Độc lập ở Hà Nội. | dây đỏ lên Hà Nội; ảnh Ba Đình (câu lùi thời gian duy nhất) | HÀ NỘI · 2.9.1945 |
| 5 | Pháp quay trở lại, và cuộc kháng chiến kéo dài tám năm. | bộ đếm 8 NĂM | 8 NĂM |
| 6 | Năm 1954, quân Pháp thất bại ở Điện Biên Phủ. | camera bay lên tây bắc; ảnh tù binh; con dấu rơi trên chữ "thất bại" | 7.5.1954 |
| 7 | Hiệp định Genève chia đất nước thành hai miền, tại vĩ tuyến mười bảy. | đường kẻ ngang cắt bản đồ | 17°B |
| 8 | Năm 1965, thủy quân lục chiến Mỹ đổ bộ lên bãi biển Đà Nẵng. | camera trượt xuống Đà Nẵng; ảnh đổ bộ (NARA) | ĐÀ NẴNG |
| 9 | Chẳng bao lâu, hơn nửa triệu lính Mỹ có mặt ở miền Nam. | bộ đếm lên cao nhất | 543.000 |
| 10 | Đêm Tết Mậu Thân 1968, hàng chục đô thị bị tấn công gần như cùng lúc. | ảnh Đại sứ quán Mỹ; nhiều chấm đỏ nổ trên bản đồ | 31.1.1968 |
| 11 | Ngày 27 tháng 1 năm 1973, Hiệp định Paris được ký, và quân Mỹ rút đi. | ảnh lễ ký; đường lui ra khỏi bản đồ | PARIS · 27.1.1973 |
| 12 | Hai năm sau, xe tăng lại tiến vào Sài Gòn, và chiến tranh kết thúc. | camera quay lại Dinh Độc Lập (hoàn lại cảnh mở đầu) | -- |
| 13 | Ước tính hàng triệu người Việt Nam thiệt mạng, cùng hơn năm mươi tám nghìn lính Mỹ. | hai bộ đếm cạnh nhau | HÀNG TRIỆU NGƯỜI VIỆT · 58.000+ LÍNH MỸ |
| 14 | Đất nước thống nhất, nhưng những vết thương còn rất lâu mới lành. | kéo lùi toàn cảnh tường tư liệu | -- |

## Cần bạn duyệt

- Giọng điệu: trung lập, nêu sự kiện và con số, không nghiêng về bên nào. Muốn đổi cách gọi (ví dụ "kháng chiến", "chiến tranh Mỹ", "giải phóng") thì nói để mình sửa.
- Số thiệt hại người Việt dao động rất rộng giữa các nguồn nên chỉ ghi "ước tính hàng triệu".
- Ảnh: chưa tải, chưa xác minh giấy phép. Chưa có ảnh xe tăng ngày 30/4/1975 đã xác nhận miễn phí bản quyền, nên cảnh mở đầu dùng ảnh Dinh Độc Lập hiện nay và ghi rõ.
- Font: Bebas Neue không có đủ dấu tiếng Việt, cần thay bằng Oswald (đặt fonts/cond.ttf) trước khi render.
- Giọng đọc: espeak-ng có tiếng Việt (-v vi) để làm bản nháp; bản cuối nên dùng TTS tiếng Việt tốt hơn hoặc người thật.
