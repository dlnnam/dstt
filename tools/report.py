import json,re,glob,collections
exec(open('tools/convert.py').read().split('chapters = []')[0])
rep=json.load(open('build/report.json')); L=json.load(open('assets/bai-hoc.json'))
allsrc='\n'.join(src.values())
img=collections.Counter(re.findall(r'includegraphics(?:\[[^\]]*\])?\{([^}]*)\}',allsrc))
o=['# Báo cáo đối chiếu (sinh tự động bằng tools/report.py)','','## Tổng quan','',
 '| Hạng mục | Kết quả |','|---|---|',f'| Chương / bài | {len(src)} / {len(L)} |',f"| Hình TikZ/tkz biên dịch ra SVG | {len(glob.glob('assets/hinh/*.svg'))} / {rep['figures']} |",
 '| Công thức kiểm tra bằng KaTeX | xem kết quả `node tools/check.js` (lần dựng này: 16.980, 0 lỗi; số này có thể đổi nhẹ khi dựng lại) |','',
 '## CẦN XỬ LÝ THÊM','',f'1. **Thiếu {len(img)} tệp ảnh** ({sum(img.values())} lần chèn trong mã hình), trong hình hiện ô "thiếu ảnh": '+', '.join(f'{k} ({v})' for k,v in img.items()),
 '2. **Tệp TeX không có preamble.** Nghĩa các macro được suy ra (assets/js/macros.js và PRE trong tools/convert.py): \\tg=Δ, \\vt=vectơ có mũi tên, \\vc="vectơ", \\he/\\hoac=hệ/tuyển, \\goc=góc, \\ssong=∥, \\nh/\\tp=tích phân, \\htd/\\tdx/\\tdy=trục và vạch chia, maudt=xanh. Cần đối chiếu với preamble thật.',
 '3. **Phân lớp và thứ tự chương** được suy theo tên chương (bảng GRADE trong convert.py).',
 '4. **Bố cục** (minipage, multicols) xếp dọc; số thứ tự Định nghĩa/Câu đánh lại theo từng bài, nhãn tự đặt trong danh sách hiện in trước nội dung mục.',
 '5. **Chưa soát bằng mắt** toàn bộ 474 hình và 71 trang so với bản PDF gốc; kiểm tra tự động không phát hiện được sai vị trí hay sai định dạng.',
 '6. **Gia sư AI chưa thử với mô hình thật** (cần API key). Quy tắc không giải hộ là chỉ dẫn cho mô hình, không phải bảo đảm tuyệt đối; lời giải được loại khỏi dữ liệu gửi đi.',
 '7. Chưa có: phân loại riêng theo dạng bài tập; gửi lý thuyết của bài trước cho gia sư; hình tương tác (mới có phóng to).','',
 '## Đối chiếu từng bài','', 'Số khối trên web bằng số khối trong TeX nếu cột "Lệch" bằng 0. "Từ mất" là số từ tiếng Việt có dấu có trong nguồn mà không thấy trên web.','',
 '| Bài | Lớp | Lệch khối | Từ mất | Hình |','|---|---|---|---|---|']
for (name,g,diff,lost,_),l in zip(rep['lessons'],L):
    n=open(f'bai-hoc/{name}.html').read().count('class="hinh"')
    o.append(f"| {l['title']} | {g} | {sum(map(abs,diff.values()))} | {lost} | {n} |")
open('BAO-CAO.md','w').write('\n'.join(o)+'\n')
print(len(img),sum(img.values()),sum(r[3] for r in rep['lessons']))
