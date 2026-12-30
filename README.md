# Đại số tuyến tính

## Chạy trên máy
Cần Ruby: `bundle install` rồi `bundle exec jekyll serve`, mở http://localhost:4000/tailieu/

## Đưa lên GitHub Pages
1. Đẩy toàn bộ thư mục này lên repo (nhánh `main`). Sửa `url`, `baseurl` trong `_config.yml` nếu đổi tên repo.
2. Settings → Pages → Deploy from a branch → `main` / root.

## Chatbot
Làm theo `chat-worker/HUONG-DAN.md`. API key chỉ đặt trong Cloudflare Worker.

## Sửa nội dung
Sửa tệp trong `tools/nguon/`, chạy `python3 tools/convert.py` (cần Python, XeLaTeX, pdftocairo), rồi `python3 tools/kiem-tra.py`.
Lưu ý: thư mục `tools/` vẫn xem được nếu repo công khai.

## Cấu trúc
`_bai/` 22 bài, `_data/chuong.json` 6 chương, `assets/` giao diện, script, hình và chỉ mục tìm kiếm, `chat-worker/` máy chủ chatbot, `tools/` nguồn TeX và script.
