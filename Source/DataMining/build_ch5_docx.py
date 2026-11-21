"""Dựng file Word Chương 5 từ khung file Chương 4 (bìa, mục lục, style, đánh số đề mục)."""
import sys, re, copy
from xml.sax.saxutils import escape
from docx import Document
from docx.shared import Cm
from docx.oxml import parse_xml

TEMPLATE, FIGDIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
F = ('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
     'w:eastAsia="Times New Roman" w:cs="Times New Roman"/>')
COLOR = '<w:color w:val="254061"/>'

doc = Document(TEMPLATE)
body = doc.element.body
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
text_of = lambda el: ''.join(t.text or '' for t in el.iter(W + 't'))

# ---------- inline runs: **đậm**, *nghiêng*, `code` ----------
def runs(s, sz=26, bold=False):
    out = []
    for part in re.split(r'(\*\*.+?\*\*|\*.+?\*|`.+?`)', s):
        if not part:
            continue
        b, i, mono = bold, False, False
        if part.startswith('**'):
            part, b = part[2:-2], True
        elif part.startswith('`'):
            part, mono = part[1:-1], True
        elif part.startswith('*'):
            part, i = part[1:-1], True
        font = ('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>' if mono else F)
        out.append(f'<w:r><w:rPr>{font}{"<w:b/>" if b else ""}{"<w:i/>" if i else ""}{COLOR}'
                   f'<w:sz w:val="{sz - 2 if mono else sz}"/></w:rPr>'
                   f'<w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return ''.join(out)

new = []  # phần tử body mới, theo thứ tự
def add(xml):
    el = parse_xml(xml.replace('<w:p>', f'<w:p {NS}>', 1) if xml.startswith('<w:p>') else
                   xml.replace('<w:tbl>', f'<w:tbl {NS}>', 1))
    new.append(el)
    return el

def P(s, first=True, jc='both', after=120):
    ind = '<w:ind w:firstLine="567"/>' if first else ''
    add(f'<w:p><w:pPr><w:spacing w:before="0" w:after="{after}" w:line="360" w:lineRule="auto"/>{ind}'
        f'<w:jc w:val="{jc}"/></w:pPr>{runs(s)}</w:p>')

def B(s):  # gạch đầu dòng
    add(f'<w:p><w:pPr><w:spacing w:before="0" w:after="60" w:line="360" w:lineRule="auto"/>'
        f'<w:ind w:left="851" w:hanging="284"/><w:jc w:val="both"/></w:pPr>{runs("–")}'
        f'<w:r><w:tab/></w:r>{runs(s)}</w:p>')

bm = [900]
def H(level, s):
    style, sz = {1: ('2', ''), 2: ('3', '<w:sz w:val="26"/>'), 3: ('4', '<w:sz w:val="26"/>'),
                 4: ('5', '<w:sz w:val="26"/>')}[level]
    bm[0] += 1
    before = '0' if level == 1 else '120'
    add(f'<w:p><w:pPr><w:pStyle w:val="{style}"/><w:numPr><w:ilvl w:val="{level - 1}"/><w:numId w:val="3"/></w:numPr>'
        f'<w:spacing w:before="{before}" w:after="120" w:line="360" w:lineRule="auto"/></w:pPr>'
        f'<w:bookmarkStart w:id="{bm[0]}" w:name="_TocCh5_{bm[0]}"/>'
        f'<w:r><w:rPr>{F}{COLOR}{sz}</w:rPr><w:t xml:space="preserve">{escape(s)}</w:t></w:r>'
        f'<w:bookmarkEnd w:id="{bm[0]}"/></w:p>')

seq = {'Hình': 0, 'Bảng': 0}
def CAP(kind, s, keep_next=False):
    seq[kind] += 1
    rp = f'<w:rPr>{F}{COLOR}<w:sz w:val="26"/></w:rPr>'
    r = lambda inner: f'<w:r>{rp}{inner}</w:r>'
    fld = lambda instr, val: (r('<w:fldChar w:fldCharType="begin"/>') +
                              r(f'<w:instrText xml:space="preserve"> {instr} </w:instrText>') +
                              r('<w:fldChar w:fldCharType="separate"/>') + r(f'<w:t>{val}</w:t>') +
                              r('<w:fldChar w:fldCharType="end"/>'))
    add(f'<w:p><w:pPr><w:pStyle w:val="9"/>{"<w:keepNext/>" if keep_next else ""}'
        f'<w:spacing w:before="0" w:after="200" w:line="360" w:lineRule="auto"/></w:pPr>'
        + r(f'<w:t xml:space="preserve">{kind} </w:t>') + fld('STYLEREF 1 \\s', 5) + r('<w:t>.</w:t>')
        + fld(f'SEQ {kind} \\* ARABIC \\s 1', seq[kind])
        + r(f'<w:t xml:space="preserve">: {escape(s)}</w:t>') + '</w:p>')
    return f'{kind} 5.{seq[kind]}'

def IMG(name, caption, width_cm=15.5):
    el = add('<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="60" w:line="240" w:lineRule="auto"/>'
             '<w:jc w:val="center"/></w:pPr></w:p>')
    from docx.text.paragraph import Paragraph
    Paragraph(el, doc._body).add_run().add_picture(f'{FIGDIR}/{name}', width=Cm(width_cm))
    return CAP('Hình', caption)

def TBL(caption, header, rows, widths, align=None, sz=24):
    CAP('Bảng', caption, keep_next=True)
    align = align or ['left'] * len(header)
    border = ''.join(f'<w:{k} w:val="single" w:color="000000" w:sz="8" w:space="0"/>'
                     for k in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    def cell(s, w, al, head=False, keep=True):
        shd = '<w:shd w:val="clear" w:color="auto" w:fill="DCE6F2"/>' if head else ''
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}</w:tcPr><w:p><w:pPr>{"<w:keepNext/>" if keep else ""}'
                f'<w:spacing w:before="0" w:after="0" w:line="276" w:lineRule="auto"/>'
                f'<w:jc w:val="{"center" if head else al}"/></w:pPr>{runs(s, sz, head)}</w:p></w:tc>')
    xml = (f'<w:tbl><w:tblPr><w:tblStyle w:val="13"/><w:tblW w:w="{sum(widths)}" w:type="dxa"/>'
           f'<w:jc w:val="center"/><w:tblBorders>{border}</w:tblBorders><w:tblLayout w:type="fixed"/>'
           '<w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="60" w:type="dxa"/>'
           '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="60" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>'
           '<w:tr><w:trPr><w:tblHeader/><w:jc w:val="center"/></w:trPr>'
           + ''.join(cell(h, w, 'center', True) for h, w in zip(header, widths)) + '</w:tr>'
           + ''.join('<w:tr><w:trPr><w:cantSplit/><w:jc w:val="center"/></w:trPr>'
                     + ''.join(cell(c, w, a, keep=n < len(rows) - 1) for c, w, a in zip(row, widths, align)) + '</w:tr>'
                     for n, row in enumerate(rows)) + '</w:tbl>')
    add(xml)
    add('<w:p><w:pPr><w:spacing w:before="0" w:after="120"/></w:pPr></w:p>')

def CODE(lines):
    for k, line in enumerate(lines):
        keep = '<w:keepNext/><w:keepLines/>' if k < len(lines) - 1 else '<w:keepLines/>'
        add(f'<w:p><w:pPr>{keep}<w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>'
            f'<w:spacing w:before="{120 if k == 0 else 0}" w:after="{120 if k == len(lines) - 1 else 0}" '
            f'w:line="240" w:lineRule="auto"/><w:ind w:left="284"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
            f'<w:sz w:val="19"/></w:rPr><w:t xml:space="preserve">{escape(line)}</w:t></w:r></w:p>')

# =====================================================================
#                              NỘI DUNG
# =====================================================================
H(1, 'QUÁ TRÌNH KHAI THÁC DỮ LIỆU (DATA MINING)')
P('Các chương trước đã xây dựng kho dữ liệu StartupSurvival_DW (Chương 2), khối dữ liệu Startup Cube (Chương 3) '
  'và các báo biểu phân tích (Chương 4). Báo biểu trả lời câu hỏi "nhóm startup nào thất bại nhiều"; chương này đi tiếp '
  'một bước: dùng kỹ thuật khai phá dữ liệu trên chính kho dữ liệu để **ước lượng rủi ro thất bại của từng startup**, '
  'hỗ trợ nhà đầu tư và vườn ươm ra quyết định sàng lọc.')
P('Nội dung chương gồm năm phần theo đúng quy trình khai phá: mô tả và khám phá bộ dữ liệu (5.1), lựa chọn thuộc tính (5.2), '
  'xác định cấu trúc khai phá và phân chia dữ liệu (5.3), xây dựng ba mô hình phân loại (5.4) và đánh giá, so sánh để '
  'chọn mô hình phù hợp với bài toán kinh doanh (5.5). Toàn bộ mô hình được cài đặt bằng Python (thư viện scikit-learn) '
  'với `random_state = 42` để kết quả tái lập được.')

H(2, 'Mô tả bộ dữ liệu')
H(3, 'Tổng quan dữ liệu')
P('**Bài toán kinh doanh.** Nhà đầu tư và vườn ươm khởi nghiệp nhận nhiều hồ sơ startup nhưng chỉ có nguồn lực thẩm định sâu '
  'một phần trong số đó. Nhóm đặt bài toán: từ các đặc điểm biết được ở giai đoạn đầu (đội ngũ sáng lập, vốn, cách thực thi), '
  'dự đoán startup có thất bại hay không và với xác suất bao nhiêu, để ưu tiên thẩm định hoặc hỗ trợ các startup rủi ro cao. '
  'Đây là bài toán **phân loại nhị phân có giám sát**.')
P('**Nguồn dữ liệu là kho dữ liệu.** Dữ liệu khai phá không đọc lại file CSV gốc mà được truy vấn trực tiếp từ '
  'StartupSurvival_DW. Truy vấn chỉ đọc nối bảng Fact_Startup với năm bảng chiều Dim_Industry, Dim_Time, Dim_Funding, '
  'Dim_Founder và Dim_Execution qua khóa thay thế, trả về mỗi startup một dòng. Bảng Dim_Outcome không được nối vì chỉ chứa '
  'kết cục của startup (biết sau khi sự việc xảy ra). Kết quả gồm **48.000 dòng, 20 thuộc tính đầu vào và 1 biến mục tiêu**.')
CODE(['SELECT f.startup_id, i.industry, t.founding_year, fu.funding_path,',
      '       fo.founder_prior_exits, fo.prior_failures, ...,',
      '       f.product_market_fit_score, f.cofounder_conflict, f.failed',
      'FROM   Fact_Startup f',
      'JOIN   Dim_Industry  i  ON f.industry_key  = i.industry_key',
      'JOIN   Dim_Time      t  ON f.time_key      = t.time_key',
      'JOIN   Dim_Funding   fu ON f.funding_key   = fu.funding_key',
      'JOIN   Dim_Founder   fo ON f.founder_key   = fo.founder_key',
      'JOIN   Dim_Execution e  ON f.execution_key = e.execution_key;'])
P('Để chắc chắn dữ liệu lấy từ kho trung thực với nguồn, nhóm đối chiếu kết quả truy vấn với file dữ liệu đã làm sạch ở '
  'Chương 1: 48.000/48.000 mã startup khớp nhau và không có sai khác giá trị ở cả 20 thuộc tính.')
TBL('Các thuộc tính lấy từ kho dữ liệu cho bài toán khai phá',
    ['Bảng', 'Thuộc tính sử dụng', 'Nhóm yếu tố'],
    [['Fact_Startup', 'total_raised_usd, monthly_burn_rate, runway_months', 'Tài chính'],
     ['Fact_Startup', 'n_cofounders, cofounder_conflict, team_completeness', 'Đội ngũ'],
     ['Fact_Startup', 'product_market_fit_score, unit_economics_score, marketing_effectiveness, pivots', 'Thực thi'],
     ['Fact_Startup', '**failed** (biến mục tiêu)', 'Kết cục'],
     ['Dim_Industry / Dim_Time / Dim_Funding', 'industry (11 ngành), founding_year (2008–2021), funding_path (4 nhóm)', 'Bối cảnh'],
     ['Dim_Founder', 'founder_prior_exits, prior_failures, domain_experience_years, technical_cofounder, age_of_founder', 'Nhà sáng lập'],
     ['Dim_Execution', 'did_customer_validation, premature_scaling', 'Thực thi']],
    [2300, 4787, 1700])
P('**Chọn biến mục tiêu.** Nhóm dùng `failed` (1 = thất bại; 0 = được mua lại, IPO hoặc còn hoạt động) vì nhãn này nhất quán '
  'tuyệt đối với cột kết cục `outcome`. Biến `survived_5y` không được chọn vì nhãn mơ hồ: 7.921 startup có `survived_5y = 1` '
  'nhưng vẫn thất bại sau năm thứ năm. Biến `outcome` nhiều lớp cũng không phù hợp vì lớp IPO chỉ có 10 dòng, không đủ để học.')

H(3, 'Tiền xử lý dữ liệu')
P('Dữ liệu đã được làm sạch ở Chương 1 và nạp vào kho qua SSIS ở Chương 2, nên bước tiền xử lý trong chương này tập trung '
  'kiểm tra lại chất lượng và biến đổi dữ liệu cho phù hợp từng thuật toán. Kết quả kiểm tra và cách xử lý tóm tắt ở bảng sau.')
TBL('Kết quả kiểm tra và tiền xử lý dữ liệu',
    ['Kiểm tra', 'Kết quả', 'Cách xử lý'],
    [['Giá trị thiếu', '0 giá trị NULL ở mọi cột', 'Không cần điền khuyết; vẫn đặt bước điền trung vị trong pipeline phòng các lần nạp sau'],
     ['Trùng khóa', '48.000 startup_id duy nhất', 'Giữ nguyên mỗi startup một dòng'],
     ['Miền giá trị', 'Các điểm số trong 0–10, năm thành lập 2008–2021', 'Không có giá trị ngoài miền'],
     ['Biến phân loại', 'industry, funding_path', 'Mã hóa One-Hot'],
     ['Thang đo', 'Tiền tệ (USD) và điểm số khác thang; vốn và chi tiêu lệch phải mạnh', 'Chuẩn hóa StandardScaler cho Logistic Regression; mô hình cây không cần'],
     ['Rò rỉ đáp án', 'outcome, failure_reason, years_to_outcome, survived_5y chỉ biết sau kết cục', 'Loại khỏi đầu vào (mục 5.2)']],
    [1800, 3400, 3587])
P('Mọi bước biến đổi được đặt trong một `Pipeline` của scikit-learn và **chỉ học (fit) trên tập huấn luyện**, sau đó mới áp '
  'dụng cho tập kiểm thử. Cách làm này tránh để thông tin của tập kiểm thử lọt vào quá trình huấn luyện.')

H(3, 'Thống kê mô tả')
P('Biến mục tiêu lệch về lớp thất bại: **31.587 startup thất bại (65,81%)** và 16.413 startup không thất bại (34,19%). '
  'Một mô hình "đoán tất cả đều thất bại" đã đạt độ chính xác (Accuracy) 65,8%, vì vậy Accuracy không đủ để đánh giá mô hình; '
  'mục 5.5 dùng thêm ROC-AUC và các độ đo theo từng lớp.')
P('Hệ số tương quan giữa từng thuộc tính số với `failed` cho thấy các yếu tố liên hệ mạnh nhất là: điểm phù hợp sản phẩm – '
  'thị trường PMF (−0,205), chi tiêu hằng tháng (+0,151), tổng vốn huy động (+0,143), số tháng runway (−0,140), điểm unit '
  'economics (−0,123) và mức xung đột giữa các nhà đồng sáng lập (+0,105). Các thuộc tính như năm thành lập, số lần thất bại '
  'trước đó, tuổi nhà sáng lập, số nhà đồng sáng lập có tương quan gần 0. Giữa các thuộc tính đầu vào, vốn huy động và chi '
  'tiêu hằng tháng tương quan rất cao (0,851).')
P('Tỷ lệ thất bại theo nhóm khớp với kết quả báo biểu ở Chương 4: nhóm PMF 0–<2 thất bại 80,63% so với 46,66% ở nhóm '
  'PMF 8–10; nhóm runway dưới 6 tháng thất bại 77,65% so với 63,42% ở nhóm trên 12 tháng.')

H(3, 'Trực quan hóa dữ liệu')
P('Các biểu đồ dưới đây được vẽ từ dữ liệu truy vấn từ kho. Vì dữ liệu là mô phỏng, các nhận xét chỉ mô tả mối liên hệ '
  'trong mẫu, không khẳng định quan hệ nhân quả.')
f1 = IMG('H5_01_phan_bo_nhan.png', 'Phân bố biến mục tiêu failed', 11)
P(f'{f1} cho thấy lớp thất bại chiếm gần hai phần ba dữ liệu. Đây là lý do mục 5.3 chia dữ liệu theo kiểu phân tầng và '
  'mục 5.4 thử thêm cấu hình cân bằng trọng số lớp.')
f2 = IMG('H5_02_phan_phoi_theo_ket_cuc.png', 'Phân phối PMF, runway, unit economics và xung đột theo kết cục')
P(f'Ở {f2}, phân phối của nhóm thất bại lệch về phía PMF thấp, runway ngắn, unit economics thấp và xung đột cao hơn nhóm '
  'không thất bại; tuy vậy hai phân phối chồng lấn nhiều, nên không thuộc tính nào tách được hai nhóm một mình.')
f3 = IMG('H5_03_von_va_chi_tieu.png', 'Vốn huy động và chi tiêu hằng tháng (thang log) theo kết cục')
P(f'{f3} cho thấy nhóm thất bại có trung vị chi tiêu và vốn huy động cao hơn: startup gọi nhiều vốn thường cũng chi tiêu nhanh.')
f4 = IMG('H5_04_ma_tran_tuong_quan.png', 'Ma trận tương quan giữa các thuộc tính số và biến mục tiêu', 14)
P(f'Ma trận tương quan ở {f4} xác nhận cặp vốn – chi tiêu tương quan cao (0,85) và PMF là thuộc tính tương quan âm mạnh nhất với '
  '`failed` (−0,20).')
f5 = IMG('H5_05_ty_le_theo_nganh_nguon_von.png', 'Tỷ lệ thất bại theo ngành và nguồn vốn')
P(f'Theo {f5}, thương mại điện tử có tỷ lệ thất bại cao nhất (69,94%), nông nghiệp thấp nhất (59,59%); nhóm gọi vốn VC từ '
  'Series A trở lên thất bại 82,84%, cao hơn hẳn nhóm tự thân vận động (58,50%).')
f6 = IMG('H5_06_pmf_va_mo_rong_som.png', 'Tỷ lệ thất bại theo dải PMF và việc mở rộng sớm', 13)
P(f'{f6} cho thấy tỷ lệ thất bại giảm dần khi PMF tăng, ở cả nhóm có và không mở rộng sớm: nhóm PMF 0–<2 thất bại trên 80%, '
  'nhóm PMF 8–10 khoảng 44–49%, khớp với báo biểu PBI02.')

H(2, 'Lựa chọn thuộc tính')
P('Nhóm chọn thuộc tính theo hai nguyên tắc: (1) thuộc tính phải **biết được tại thời điểm sàng lọc**, tức trước khi có kết '
  'cục; (2) thuộc tính phải mang thông tin về startup chứ không chỉ là mã định danh.')
TBL('Các cột bị loại khỏi đầu vào mô hình',
    ['Cột', 'Lý do loại'],
    [['startup_id', 'Mã định danh, không mang thông tin dự báo'],
     ['outcome, failure_reason', 'Rò rỉ đáp án: xác định trực tiếp giá trị failed'],
     ['years_to_outcome, survived_5y', 'Chỉ biết sau kết cục; dùng sẽ cho kết quả ảo, không áp dụng được khi sàng lọc'],
     ['Các khóa thay thế *_key', 'Chỉ dùng để nối bảng; đã thay bằng thuộc tính mô tả của bảng chiều']],
    [3200, 5587])
P('**20 thuộc tính được giữ lại** (Bảng 5.1) thuộc bốn nhóm yếu tố mà đề tài phân tích xuyên suốt các chương trước: bối cảnh '
  '(ngành, năm thành lập, nguồn vốn), nhà sáng lập và đội ngũ, tài chính, và thực thi. Nhóm không loại các thuộc tính có '
  'tương quan đơn biến gần 0, vì mô hình cây có thể khai thác tương tác giữa chúng với thuộc tính khác. Cặp vốn huy động – chi '
  'tiêu hằng tháng tương quan cao được giữ cả hai; riêng với Logistic Regression, hệ số của hai cột này không nên đọc riêng lẻ.')

H(2, 'Cấu trúc khai phá và phân chia tập dữ liệu')
P('Cấu trúc khai phá xác định kỹ thuật, đầu vào, đầu ra và cách chia dữ liệu huấn luyện – kiểm thử như sau.')
TBL('Cấu trúc khai phá dữ liệu',
    ['Thành phần', 'Thiết lập'],
    [['Kỹ thuật', 'Phân loại nhị phân có giám sát (supervised classification)'],
     ['Khóa (case)', 'startup_id – mỗi dòng là một startup'],
     ['Đầu vào (input)', '20 thuộc tính: 2 thuộc tính phân loại (mã hóa One-Hot) và 18 thuộc tính số'],
     ['Đầu ra (predict)', 'failed ∈ {0, 1} và xác suất P(failed = 1)'],
     ['Chia dữ liệu', '80% huấn luyện / 20% kiểm thử, phân tầng theo failed, random_state = 42 → 38.400 / 9.600 dòng'],
     ['Chọn tham số', 'Kiểm định chéo 5 phần phân tầng (Stratified 5-fold CV) chỉ trên tập huấn luyện, độ đo ROC-AUC'],
     ['Công cụ', 'Python 3.13, scikit-learn; dữ liệu truy vấn từ SQL Server (StartupSurvival_DW)']],
    [2400, 6387])
CODE(['from sklearn.model_selection import train_test_split, StratifiedKFold',
      'X_train, X_test, y_train, y_test = train_test_split(',
      '    X, y, test_size=0.2, stratify=y, random_state=42)',
      'cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)'])
P('Lý do chọn cách chia: chia **phân tầng** giúp tỷ lệ thất bại ở cả tập huấn luyện và tập kiểm thử đều xấp xỉ 65,8% như toàn '
  'bộ dữ liệu; cố định `random_state` để mọi lần chạy cho cùng kết quả. Tập kiểm thử chỉ dùng **một lần** ở bước đánh giá cuối; '
  'việc chọn tham số dùng kiểm định chéo trên tập huấn luyện để mô hình không "nhìn thấy" dữ liệu kiểm thử trước.')

H(2, 'Ứng dụng mô hình thuật toán')
P('Nhóm triển khai ba mô hình đại diện cho ba cách tiếp cận khác nhau: **Logistic Regression** (mô hình tuyến tính, dễ giải '
  'thích), **Decision Tree** (sinh luật IF–THEN) và **Gradient Boosting dạng histogram** (mô hình tổ hợp nhiều cây, cùng họ '
  'thuật toán với LightGBM). Mỗi mô hình được trình bày theo bốn phần: cơ sở lý thuyết, xây dựng mô hình, kết quả và mức độ '
  'quan trọng của thuộc tính.')

H(3, 'Mô hình Logistic Regression')
H(4, 'Cơ sở lý thuyết')
P('Logistic Regression ước lượng xác suất một mẫu thuộc lớp dương bằng hàm sigmoid áp lên tổ hợp tuyến tính của các thuộc '
  'tính: P(failed = 1) = σ(β₀ + β₁x₁ + … + βₙxₙ), với σ(z) = 1 / (1 + e^(−z)). Các hệ số β được tìm bằng cách cực tiểu hàm '
  'mất mát log-loss, kèm thành phần điều chuẩn L2 để tránh quá khớp. Mỗi hệ số cho biết log-odds thất bại thay đổi bao nhiêu '
  'khi thuộc tính tăng một đơn vị (sau chuẩn hóa là một độ lệch chuẩn); e^β là tỷ số odds (odds ratio).')
P('Ưu điểm: nhanh, ổn định, xác suất đầu ra có ý nghĩa và hệ số dễ giải thích cho người ra quyết định. Hạn chế: chỉ biểu diễn '
  'được quan hệ tuyến tính trên log-odds, không tự học tương tác giữa các thuộc tính.')
H(4, 'Xây dựng mô hình')
P('Pipeline gồm mã hóa One-Hot cho hai thuộc tính phân loại, chuẩn hóa StandardScaler cho 18 thuộc tính số, sau đó là bộ phân '
  'loại Logistic Regression với điều chuẩn L2, C = 1. Do lớp thất bại chiếm đa số, nhóm chạy thêm cấu hình '
  '`class_weight = "balanced"` để tăng trọng số cho lớp không thất bại.')
CODE(["pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), CAT),",
      "                         ('num', StandardScaler(), NUM)])",
      "lr = Pipeline([('p', pre), ('m', LogisticRegression(C=1.0, max_iter=2000))])",
      "lr.fit(X_train, y_train)"])
H(4, 'Kết quả và biểu đồ')
P('Trên kiểm định chéo 5 phần, ROC-AUC trung bình là 0,7310. Trên tập kiểm thử, mô hình đạt **ROC-AUC 0,7233**, Accuracy '
  '70,27%, Precision 72,88%, Recall 87,32% và F1 79,45% cho lớp thất bại. Kết quả CV và kiểm thử gần nhau cho thấy mô hình ổn định, '
  'không quá khớp.')
f7 = IMG('H5_08_ma_tran_nham_lan.png', 'Ma trận nhầm lẫn của Logistic Regression (ngưỡng 0,5)')
P(f'Ma trận nhầm lẫn ở {f7} cho thấy với cấu hình mặc định, mô hình nhận đúng 5.516/6.317 startup thất bại nhưng chỉ nhận đúng '
  '1.230/3.283 startup không thất bại (37,5%), do bị lớp đa số kéo về. Khi bật `class_weight = "balanced"`, tỷ lệ nhận đúng '
  'startup không thất bại tăng lên 68,1% và tỷ lệ nhận đúng startup thất bại còn 64,3%, trong khi ROC-AUC gần như không đổi '
  '(0,7234). Như vậy cân bằng trọng số chỉ dịch ngưỡng quyết định, không làm thay đổi khả năng xếp hạng rủi ro.')
H(4, 'Mức độ quan trọng của thuộc tính')
f8 = IMG('H5_09_he_so_logistic.png', 'Các hệ số lớn nhất của Logistic Regression (thuộc tính đã chuẩn hóa)', 14)
P(f'{f8} trình bày các hệ số chuẩn hóa có trị tuyệt đối lớn nhất; hệ số dương làm tăng, hệ số âm làm giảm rủi ro thất bại. '
  'Đứng đầu là PMF (−0,486), chi tiêu hằng tháng (+0,467), nguồn vốn VC Series A trở lên (+0,396), runway (−0,371), ngành '
  'thương mại điện tử (+0,315), xung đột đồng sáng lập (+0,264), ngành nông nghiệp (−0,254) và unit economics (−0,241). '
  'Ví dụ, PMF tăng một độ lệch chuẩn thì odds thất bại nhân với e^(−0,486) ≈ 0,62, tức giảm khoảng 38%.')

H(3, 'Mô hình Decision Tree')
H(4, 'Cơ sở lý thuyết')
P('Cây quyết định chia đệ quy không gian thuộc tính: tại mỗi nút, thuật toán chọn thuộc tính và ngưỡng làm giảm nhiều nhất độ '
  'không thuần khiết Gini, Gini = 1 − Σpₖ², với pₖ là tỷ lệ lớp k trong nút. Mỗi đường đi từ gốc đến lá là một luật IF–THEN, '
  'nên cây rất dễ giải thích. Cây sâu dễ quá khớp, vì vậy cần giới hạn độ sâu tối đa (`max_depth`) và số mẫu tối thiểu ở mỗi lá '
  '(`min_samples_leaf`).')
H(4, 'Xây dựng mô hình')
P('Nhóm dùng GridSearchCV với kiểm định chéo 5 phần trên tập huấn luyện để chọn tham số trong lưới `max_depth` ∈ {3, 4, 5, 6, 8} '
  'và `min_samples_leaf` ∈ {50, 200}. Bộ tham số tốt nhất là `max_depth = 8`, `min_samples_leaf = 200` với ROC-AUC CV 0,6824. '
  'Để rút luật dễ đọc, nhóm vẽ thêm một cây nông độ sâu 3 trên cùng tập huấn luyện.')
CODE(["grid = {'m__max_depth': [3, 4, 5, 6, 8], 'm__min_samples_leaf': [50, 200]}",
      "dt = GridSearchCV(Pipeline([('p', pre_tree), ('m', DecisionTreeClassifier(random_state=42))]),",
      "                  grid, cv=cv, scoring='roc_auc')",
      "dt.fit(X_train, y_train)   # best: max_depth=8, min_samples_leaf=200"])
H(4, 'Kết quả và biểu đồ')
P('Trên tập kiểm thử, cây tốt nhất đạt ROC-AUC 0,6747, Accuracy 67,33%, Precision 70,38%, Recall 86,96% và F1 77,79% – thấp nhất '
  'trong ba mô hình. Tuy vậy, giá trị chính của cây nằm ở các luật sàng lọc dễ hiểu.')
f9 = IMG('H5_11_cay_quyet_dinh.png', 'Cây quyết định độ sâu 3 dùng để rút luật sàng lọc')
P(f'Từ cây ở {f9}, nhóm rút ra các luật tiêu biểu sau (tỷ lệ thất bại tính trên tập huấn luyện ở mỗi lá; dùng để giải thích, '
  'không phải độ chính xác của mô hình).')
TBL('Một số luật rút từ cây quyết định độ sâu 3',
    ['Luật', 'Số startup', 'Tỷ lệ thất bại'],
    [['PMF ≤ 4,65 và chi tiêu > 243.550 USD/tháng', '2.055', '91,8%'],
     ['PMF > 4,65 và chi tiêu > 509.500 USD/tháng', '1.001', '89,8%'],
     ['PMF ≤ 4,65, chi tiêu ≤ 103.750 USD/tháng, runway ≤ 20,55 tháng', '9.075', '75,2%'],
     ['PMF > 4,65, chi tiêu ≤ 175.500 USD/tháng, xung đột > 5,25', '4.881', '63,1%'],
     ['PMF > 4,65, chi tiêu ≤ 175.500 USD/tháng, xung đột ≤ 5,25', '11.423', '50,7%']],
    [5587, 1600, 1600], ['left', 'right', 'right'])
P('Các luật cho thấy tổ hợp "PMF thấp và chi tiêu cao" gắn với tỷ lệ thất bại trên 90%, còn nhóm PMF khá, chi tiêu vừa phải và '
  'ít xung đột là nhóm rủi ro thấp nhất (50,7%).')
H(4, 'Mức độ quan trọng của thuộc tính')
f10 = IMG('H5_12_do_quan_trong_cay.png', 'Độ quan trọng thuộc tính của Decision Tree (độ sâu 8)', 14)
P(f'Độ quan trọng Gini ở {f10} đo mức giảm độ không thuần khiết mà mỗi thuộc tính đóng góp trên toàn cây: PMF 0,330; chi tiêu '
  'hằng tháng 0,266; runway 0,128; xung đột 0,099; unit economics 0,081; độ đầy đủ đội ngũ 0,039. Năm thuộc tính đầu chiếm hơn '
  '90% tổng độ quan trọng.')

H(3, 'Mô hình Gradient Boosting dạng histogram (họ LightGBM)')
H(4, 'Cơ sở lý thuyết')
P('Gradient Boosting xây dựng tuần tự nhiều cây nông; cây sau học phần sai số (gradient của hàm mất mát) mà tổ hợp các cây trước '
  'còn mắc phải, và dự đoán cuối là tổng có trọng số (tốc độ học) của tất cả các cây. Biến thể dạng histogram – ý tưởng cốt lõi '
  'của LightGBM – gom giá trị liên tục của mỗi thuộc tính vào tối đa 255 khoảng (bin) trước khi tìm điểm chia, giúp huấn luyện '
  'nhanh trên dữ liệu lớn. Mô hình học được quan hệ phi tuyến và tương tác giữa các thuộc tính; dừng sớm (early stopping) giúp '
  'hạn chế quá khớp.')
H(4, 'Xây dựng mô hình')
P('Nhóm dùng `HistGradientBoostingClassifier` của scikit-learn với tốc độ học 0,05, tối đa 400 vòng boosting và dừng sớm khi '
  'điểm trên 10% dữ liệu huấn luyện tách riêng không còn cải thiện. Mô hình cây không cần chuẩn hóa thuộc tính số.')
CODE(["hgb = Pipeline([('p', pre_tree), ('m', HistGradientBoostingClassifier(",
      "    learning_rate=0.05, max_iter=400, early_stopping=True, random_state=42))])",
      "hgb.fit(X_train, y_train)"])
H(4, 'Kết quả và biểu đồ')
P('ROC-AUC kiểm định chéo đạt 0,7223; trên tập kiểm thử đạt ROC-AUC 0,7144, Accuracy 69,80%, Precision 72,29%, Recall 87,75% và '
  'F1 79,27%. Dù là mô hình phức tạp nhất, Gradient Boosting không vượt Logistic Regression; đường ROC của cả ba mô hình được so '
  'sánh trực tiếp ở mục 5.5.')
H(4, 'Mức độ quan trọng của thuộc tính')
f11 = IMG('H5_10_do_quan_trong_thuoc_tinh.png', 'Độ quan trọng thuộc tính của Gradient Boosting (permutation importance)', 14)
P(f'Với mô hình tổ hợp, nhóm dùng permutation importance: xáo trộn ngẫu nhiên từng thuộc tính trên tập kiểm thử và đo mức giảm '
  f'ROC-AUC. Kết quả ở {f11}: PMF làm giảm 0,066; chi tiêu hằng tháng 0,037; runway 0,034; xung đột 0,017; unit economics 0,013; '
  'nguồn vốn 0,009; độ đầy đủ đội ngũ 0,008. Thứ tự này trùng với hai mô hình trước.')

H(2, 'Đánh giá và so sánh các mô hình')
H(3, 'Các độ đo đánh giá')
P('Lớp dương là `failed = 1`. Từ ma trận nhầm lẫn gồm TP (dự đoán đúng thất bại), FP, TN và FN, nhóm dùng các độ đo sau:')
B('**Accuracy** = (TP + TN) / tổng: tỷ lệ dự đoán đúng. Chỉ dùng tham khảo vì đoán toàn "thất bại" đã đạt 65,8%.')
B('**Precision** = TP / (TP + FP): trong các startup bị cảnh báo thất bại, bao nhiêu phần trăm thật sự thất bại.')
B('**Recall** = TP / (TP + FN): trong các startup thật sự thất bại, mô hình phát hiện được bao nhiêu phần trăm.')
B('**F1** = 2 · Precision · Recall / (Precision + Recall): trung bình điều hòa của Precision và Recall.')
B('**ROC-AUC**: diện tích dưới đường ROC (tỷ lệ dương tính thật theo tỷ lệ dương tính giả khi thay đổi ngưỡng). Đo khả năng '
  'xếp hạng startup rủi ro cao trên startup rủi ro thấp, không phụ thuộc ngưỡng và ít bị ảnh hưởng bởi lệch lớp. Đây là **độ đo '
  'chính** để chọn mô hình.')
H(3, 'So sánh kết quả các mô hình')
TBL('So sánh ba mô hình trên tập kiểm thử (9.600 startup, ngưỡng 0,5)',
    ['Mô hình', 'CV ROC-AUC', 'Test ROC-AUC', 'Accuracy', 'Precision', 'Recall', 'F1'],
    [['Đoán đa số (mốc so sánh)', '0,5000', '0,5000', '65,80%', '65,80%', '100%', '79,37%'],
     ['**Logistic Regression**', '0,7310', '**0,7233**', '70,27%', '72,88%', '87,32%', '79,45%'],
     ['Decision Tree', '0,6824', '0,6747', '67,33%', '70,38%', '86,96%', '77,79%'],
     ['Gradient Boosting (histogram)', '0,7223', '0,7144', '69,80%', '72,29%', '87,75%', '79,27%']],
    [2287, 1050, 1050, 1100, 1100, 1100, 1100], ['left'] + ['right'] * 6, sz=22)
f12 = IMG('H5_07_roc_pr.png', 'Đường ROC và Precision–Recall của ba mô hình trên tập kiểm thử')
P(f'Từ bảng so sánh và {f12}, nhóm rút ra các nhận xét:')
B('Cả ba mô hình đều vượt rõ mốc đoán đa số (ROC-AUC 0,67–0,72 so với 0,50). Mức phân tách này ở mức **khá**, phù hợp với dữ '
  'liệu mô phỏng có thành phần ngẫu nhiên.')
B('F1 của ba mô hình gần như bằng nhau (0,78–0,79) vì lớp thất bại chiếm đa số; chỉ ROC-AUC mới phân biệt rõ chất lượng xếp hạng.')
B('Đường ROC của Logistic Regression và Gradient Boosting gần trùng nhau và luôn nằm trên Decision Tree. Mô hình phức tạp hơn '
  'không tốt hơn, cho thấy quan hệ giữa các thuộc tính và rủi ro gần tuyến tính, đơn điệu.')
B('Cả ba mô hình cùng xếp PMF, chi tiêu hằng tháng và runway là ba thuộc tính quan trọng nhất, nhất quán với các báo biểu PBI02 '
  'và PBI03 ở Chương 4: kết quả khai phá và kết quả phân tích OLAP bổ trợ cho nhau.')
H(3, 'Kết luận và lựa chọn mô hình')
P('Nhóm **chọn Logistic Regression** làm mô hình sàng lọc rủi ro vì: ROC-AUC trên tập kiểm thử cao nhất (0,7233); kết quả ổn định '
  'giữa kiểm định chéo và kiểm thử; huấn luyện nhanh; và mỗi hệ số giải thích được bằng tỷ số odds cho nhà đầu tư. Khi đưa vào '
  'sàng lọc, nên bật `class_weight = "balanced"` để không bỏ sót quá nhiều startup tốt.')
P('**Decision Tree được dùng để giải thích**: các luật như "PMF ≤ 4,65 và chi tiêu trên 243.550 USD/tháng → 91,8% thất bại" có '
  'thể dùng làm danh mục kiểm tra nhanh cho người thẩm định, dù cây không phải mô hình dự báo chính.')
P('**Ứng dụng hỗ trợ ra quyết định:** mỗi startup mới được nạp vào kho dữ liệu sẽ được chấm điểm P(failed), xếp hạng theo rủi ro, '
  'rồi xem kèm báo biểu PBI02/PBI03 để biết startup đó thuộc nhóm PMF và runway nào. **Giới hạn:** dữ liệu là mô phỏng nên kết '
  'quả chỉ thể hiện mối liên hệ, không phải quan hệ nhân quả; kho dữ liệu hiện chưa có các biến bối cảnh vĩ mô (môi trường vĩ mô, '
  'quy mô thị trường, mức độ cạnh tranh), việc bổ sung các biến này là hướng phát triển được nêu ở Chương 6.')

# =====================================================================
#                    GHÉP VÀO KHUNG FILE CHƯƠNG 4
# =====================================================================
children = list(body)
sect = children[-1]
first_heading = next(i for i, el in enumerate(children)
                     if el.tag == W + 'p' and el.find(f'.//{W}pStyle[@{W}val="2"]') is not None
                     and el.find(f'.//{W}numPr') is not None)
for el in children[first_heading:-1]:
    body.remove(el)
for el in new:
    sect.addprevious(el)

# Bìa
for el in body.iter(W + 't'):
    if el.text and el.text.strip() == 'QUÁ TRÌNH LẬP BÁO BIỂU':
        el.text = 'QUÁ TRÌNH KHAI THÁC DỮ LIỆU'
        break

# Mục lục, danh mục hình/bảng: xóa nội dung cũ, để Word cập nhật khi mở
children = list(body)
i = 0
while i < len(children):
    el = children[i]
    instr = [t.text for t in el.iter(W + 'instrText') if t.text and t.text.strip().startswith('TOC')]
    if not instr:
        i += 1
        continue
    j = i
    while not (children[j] is not el and [f for f in children[j].iter(W + 'fldChar')]
               and not [t for t in children[j].iter(W + 't') if t.text and t.text.strip()]
               and children[j].find(f'.//{W}instrText') is None):
        j += 1
    style = el.find(f'.//{W}pStyle').get(W + 'val')
    field = parse_xml(
        f'<w:p {NS}><w:pPr><w:pStyle w:val="{style}"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="8787"/></w:tabs></w:pPr>'
        f'<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
        f'<w:r><w:instrText xml:space="preserve">{escape(instr[0])}</w:instrText></w:r>'
        f'<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        f'<w:r><w:t>Nhấn chuột phải, chọn Update Field để cập nhật.</w:t></w:r>'
        f'<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
    el.addprevious(field)
    for k in range(i, j + 1):
        body.remove(children[k])
    children = list(body)
    i = children.index(field) + 1

# Danh mục từ viết tắt
ABBR = [('AUC', 'Area Under the Curve – Diện tích dưới đường cong'),
        ('CV', 'Cross-Validation – Kiểm định chéo'),
        ('DW', 'Data Warehouse – Kho dữ liệu'),
        ('FN / FP', 'False Negative / False Positive – Âm tính giả / Dương tính giả'),
        ('OLAP', 'Online Analytical Processing – Xử lý phân tích trực tuyến'),
        ('PMF', 'Product–Market Fit – Mức độ phù hợp sản phẩm – thị trường'),
        ('PR', 'Precision–Recall'),
        ('ROC', 'Receiver Operating Characteristic – Đường đặc trưng hoạt động'),
        ('SSAS', 'SQL Server Analysis Services'),
        ('SSIS', 'SQL Server Integration Services'),
        ('TP / TN', 'True Positive / True Negative – Dương tính thật / Âm tính thật')]
children = list(body)
start = next(i for i, el in enumerate(children) if text_of(el).strip() == 'DANH MỤC TỪ VIẾT TẮT')
end = next(i for i in range(start + 1, len(children)) if children[i].find(f'.//{W}sectPr') is not None)
tmpl = children[start + 1]
for el in children[start + 1:end]:
    if el.find(f'.//{W}tab') is not None:
        body.remove(el)
anchor = children[start]
for k, (a, d) in enumerate(ABBR):
    el = copy.deepcopy(tmpl)
    ts = [t for t in el.iter(W + 't')]
    ts[0].text, ts[1].text = a, d
    anchor.addnext(el)
    anchor = el

# Đánh số đề mục bắt đầu từ Chương 5
num = doc.part.numbering_part.element
for so in num.iter(W + 'startOverride'):
    if so.getparent().getparent().get(W + 'numId') == '3':
        so.set(W + 'val', '5')

# Word tự cập nhật trường (mục lục, số hình) khi mở
settings = doc.settings.element
if settings.find(W + 'updateFields') is None:
    settings.append(parse_xml(f'<w:updateFields {NS} w:val="true"/>'))

# Bỏ ảnh của Chương 4 không còn dùng
used = set(re.findall(r'r:embed="([^"]+)"', body.xml))
for rid, rel in list(doc.part.rels.items()):
    if rel.reltype.endswith('/image') and rid not in used:
        doc.part.drop_rel(rid)

doc.core_properties.title = 'Chương 5. Quá trình khai thác dữ liệu (Data Mining)'
doc.save(OUT)
print('saved', OUT, 'figures', seq['Hình'], 'tables', seq['Bảng'])
