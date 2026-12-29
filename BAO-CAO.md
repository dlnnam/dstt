# Báo cáo đối chiếu (sinh tự động bằng tools/report.py)

## Tổng quan

| Hạng mục | Kết quả |
|---|---|
| Chương / bài | 17 / 71 |
| Hình TikZ/tkz biên dịch ra SVG | 474 / 474 |
| Công thức kiểm tra bằng KaTeX | xem kết quả `node tools/check.js` (lần dựng này: 16.980, 0 lỗi; số này có thể đổi nhẹ khi dựng lại) |

## CẦN XỬ LÝ THÊM

1. **Thiếu 27 tệp ảnh** (47 lần chèn trong mã hình), trong hình hiện ô "thiếu ảnh": car (1), Traidat (7), chimboica (1), Leibniz (1), cargo (2), ship (1), cauca (1), nemdia (2), frontofplane (1), achilles (1), Zeno (1), turle (3), Tho (4), Tree (4), female (1), male (2), house (1), airplane2 (2), rada (1), captreo (1), laze (1), rada2 (1), city (1), city2 (1), airplane (3), light (1), Napier (1)
2. **Tệp TeX không có preamble.** Nghĩa các macro được suy ra (assets/js/macros.js và PRE trong tools/convert.py): \tg=Δ, \vt=vectơ có mũi tên, \vc="vectơ", \he/\hoac=hệ/tuyển, \goc=góc, \ssong=∥, \nh/\tp=tích phân, \htd/\tdx/\tdy=trục và vạch chia, maudt=xanh. Cần đối chiếu với preamble thật.
3. **Phân lớp và thứ tự chương** được suy theo tên chương (bảng GRADE trong convert.py).
4. **Bố cục** (minipage, multicols) xếp dọc; số thứ tự Định nghĩa/Câu đánh lại theo từng bài, nhãn tự đặt trong danh sách hiện in trước nội dung mục.
5. **Chưa soát bằng mắt** toàn bộ 474 hình và 71 trang so với bản PDF gốc; kiểm tra tự động không phát hiện được sai vị trí hay sai định dạng.
6. **Gia sư AI chưa thử với mô hình thật** (cần API key). Quy tắc không giải hộ là chỉ dẫn cho mô hình, không phải bảo đảm tuyệt đối; lời giải được loại khỏi dữ liệu gửi đi.
7. Chưa có: phân loại riêng theo dạng bài tập; gửi lý thuyết của bài trước cho gia sư; hình tương tác (mới có phóng to).

## Đối chiếu từng bài

Số khối trên web bằng số khối trong TeX nếu cột "Lệch" bằng 0. "Từ mất" là số từ tiếng Việt có dấu có trong nguồn mà không thấy trên web.

| Bài | Lớp | Lệch khối | Từ mất | Hình |
|---|---|---|---|---|
| Mệnh đề | 10 | 0 | 0 | 0 |
| Tập hợp - Phép toán trên tập hợp | 10 | 0 | 0 | 33 |
| Đại cương về hàm số - đồ thị | 10 | 0 | 0 | 5 |
| Hàm số bậc nhất y=ax+b (aneq0) | 10 | 0 | 0 | 2 |
| Bất phương trình bậc nhất hai ẩn | 10 | 0 | 0 | 2 |
| Hệ bất phương trình bậc nhất hai ẩn | 10 | 0 | 0 | 7 |
| Hàm số bậc hai y=ax°2+bx+c (aneq0) | 10 | 0 | 0 | 19 |
| Dấu của tam thức bậc hai | 10 | 0 | 0 | 13 |
| Phương trình quy về phương trình bậc hai | 10 | 0 | 0 | 0 |
| Giá trị lượng giác của góc từ 0° đến 180° | 10 | 0 | 0 | 2 |
| Hệ thức lượng trong tam giác | 10 | 0 | 0 | 12 |
| Khái niệm cơ bản về vectơ | 10 | 0 | 0 | 9 |
| Phép toán trên vectơ | 10 | 0 | 0 | 11 |
| Tích vectơ với một số | 10 | 0 | 0 | 7 |
| Tích vô hướng giữa hai vectơ | 10 | 0 | 0 | 11 |
| Vectơ trong mặt phẳng toạ độ | 10 | 0 | 0 | 4 |
| Phương trình đường thẳng trong mặt phẳng toạ độ | 10 | 0 | 0 | 3 |
| Vị trí tương đối, góc, khoảng cách | 10 | 0 | 0 | 9 |
| Đường tròn trong mặt phẳng toạ độ | 10 | 0 | 0 | 7 |
| Ba đường Conic | 10 | 0 | 0 | 13 |
| Lược sử về đại số tổ hợp | 10 | 0 | 0 | 0 |
| Quy tắc đếm | 10 | 0 | 0 | 0 |
| Hoán vị - Tổ hợp - Chỉnh hợp | 10 | 0 | 0 | 1 |
| Nhị thức Newton | 10 | 0 | 0 | 0 |
| Cung và góc lượng giác - Giá trị lượng giác của một cung | 11 | 0 | 0 | 17 |
| Một số công thức lượng giác | 11 | 0 | 0 | 5 |
| Hàm số lượng giác | 11 | 0 | 0 | 8 |
| Phương trình lượng giác cơ bản | 11 | 0 | 0 | 2 |
| Đại cương về đường thẳng và mặt phẳng | 11 | 0 | 0 | 13 |
| Hai đường thẳng song song trong không gian | 11 | 0 | 0 | 10 |
| Đường thẳng song song với mặt phẳng | 11 | 0 | 0 | 4 |
| Hai mặt phẳng song song | 11 | 0 | 0 | 7 |
| Phép chiếu song song trong không gian | 11 | 0 | 0 | 1 |
| Phương pháp quy nạp toán học | 11 | 0 | 0 | 0 |
| Dãy số | 11 | 0 | 0 | 3 |
| Cấp số cộng | 11 | 0 | 0 | 1 |
| Cấp số nhân | 11 | 0 | 0 | 3 |
| Dãy số Fibonacci | 11 | 0 | 0 | 2 |
| Hai đường thẳng vuông góc trong không gian | 11 | 0 | 0 | 4 |
| Đường thẳng vuông góc với mặt phẳng | 11 | 0 | 0 | 5 |
| Góc giữa đường thẳng và mặt phẳng | 11 | 0 | 0 | 6 |
| Hai mặt phẳng vuông góc | 11 | 0 | 0 | 11 |
| Khoảng cách trong không gian | 11 | 0 | 0 | 15 |
| Thể tích khối đa diện | 11 | 0 | 0 | 2 |
| Giới hạn của dãy số | 11 | 0 | 0 | 2 |
| Giới hạn của hàm số | 11 | 0 | 0 | 3 |
| Hàm số liên tục | 11 | 0 | 0 | 3 |
| Luỹ thừa và hàm số luỹ thừa | 11 | 0 | 0 | 1 |
| Logarit | 11 | 0 | 0 | 0 |
| Hàm số mũ và hàm số logarit | 11 | 0 | 0 | 16 |
| Phương trình mũ và phương trình logarit | 11 | 0 | 0 | 0 |
| Bất phương trình mũ và logarit | 11 | 0 | 0 | 0 |
| Lược sử về phép tính logarit | 11 | 0 | 0 | 1 |
| Khái niệm đạo hàm và ý nghĩa của đạo hàm | 11 | 0 | 0 | 3 |
| Các quy tắc đạo hàm - bảng đạo hàm cơ bản | 11 | 0 | 0 | 1 |
| Đạo hàm cấp hai | 11 | 0 | 0 | 0 |
| Ứng dụng của đạo hàm | 11 | 0 | 0 | 2 |
| Lược sử về phép đạo hàm | 11 | 0 | 0 | 1 |
| Tính đơn điệu của hàm số | 12 | 0 | 0 | 19 |
| Cực trị của hàm số | 12 | 0 | 0 | 22 |
| Giá trị lớn nhất - nhỏ nhất của hàm số | 12 | 0 | 0 | 10 |
| Đường tiệm cận của đồ thị hàm số | 12 | 0 | 0 | 2 |
| Khảo sát và vẽ đồ thị một số hàm số thường gặp | 12 | 0 | 0 | 22 |
| Nguyên hàm - Phương pháp xác định nguyên hàm | 12 | 0 | 0 | 3 |
| Tích phân và ứng dụng | 12 | 0 | 0 | 29 |
| Vectơ và các phép toán vectơ trong không gian | 12 | 0 | 0 | 14 |
| Hệ toạ độ trong không gian | 12 | 0 | 0 | 4 |
| Phương trình mặt phẳng | 12 | 0 | 0 | 7 |
| Vị trí tương đối giữa hai mặt phẳng | 12 | 0 | 0 | 5 |
| Phương trình đường thẳng | 12 | 0 | 0 | 9 |
| Phương trình mặt cầu | 12 | 0 | 0 | 6 |
