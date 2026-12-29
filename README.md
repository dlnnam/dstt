# Website Toán THPT (Jekyll)

## Cấu trúc
- nguon/ tài liệu TeX gốc
- tools/ chuyển đổi và kiểm tra
- bai-hoc/ 71 bài (sinh tự động, đừng sửa tay); assets/hinh/ hình SVG
- _layouts/, _includes/, _sass/, assets/ giao diện (kế thừa website gốc)
- chat-worker/ máy chủ trung gian cho gia sư AI (giữ API key)

## Chạy thử
    bundle install
    bundle exec jekyll serve
Mở http://localhost:4000/tailieu/

## Sửa nội dung (cần Python, pandoc, TeX Live XeLaTeX có tkz-euclide và tkz-tab, poppler, Node)
    python3 tools/convert.py
    sh tools/build_figures.sh
    npm i --prefix build katex@0.16.11 && node tools/check.js
    python3 tools/report.py
Bổ sung ảnh còn thiếu: đặt vào build/ rồi xoá dòng \renewcommand\includegraphics trong tools/convert.py.

## Triển khai
1. Sửa url, baseurl trong _config.yml cho đúng repository.
2. Đẩy lên GitHub, bật Pages.
3. Bật gia sư: xem chat-worker/HUONG-DAN.md.
