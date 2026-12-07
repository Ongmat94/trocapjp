import os, re, html, json
from urllib.parse import urlsplit
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
JPS='https://www.nenkin.go.jp/service/jukyu/seido/sonota-kyufu/dattai-ichiji/20150406.html'
JPSFORM='https://www.nenkin.go.jp/international/english/japanese-system/benefit/payment.files/I.pdf'
TAX='https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180.htm'
REV='https://www.nta.go.jp/users/gensen/2026kiso/index.htm'
SEND='https://www.nta.go.jp/publication/pamph/pdf/0022009-107_02.pdf'
WITH='https://www.nta.go.jp/english/taxes/individual/12005.htm'
base=os.getenv('SITE_URL','').strip().rstrip('/')
if base and not re.fullmatch(r'https://[a-zA-Z0-9.-]+(?::[0-9]+)?(?:/[a-zA-Z0-9._~-]+)*',base):
    raise SystemExit('SITE_URL phải là URL HTTPS tuyệt đối, không có query hoặc fragment.')
def remittance_offers():
 offers = json.loads(Path('affiliate.json').read_text(encoding='utf-8'))
 cards = []
 for offer in offers:
  url = offer['url'].strip()
  parsed = urlsplit(url)
  if parsed.scheme != 'https' or not parsed.hostname or parsed.username is not None:
   raise SystemExit('Mỗi liên kết tiếp thị cần một URL HTTPS hợp lệ.')
  name = html.escape(offer['name'])
  description = html.escape(offer['description'])
  cards.append(f'<div class="affiliate-offer"><h3>{name}</h3><p>{description}</p>'
               f'<a rel="sponsored" href="{html.escape(url, quote=True)}">Xem phí và điều kiện tại {name}</a></div>')
 if not cards:
  return ''
 return ('<section class="affiliate" aria-labelledby="affiliate-heading">'
         '<p class="affiliate-label">PR · Liên kết tiếp thị</p>'
         '<h2 id="affiliate-heading">Dịch vụ chuyển tiền để tham khảo</h2>'
         '<p>Trang có thể nhận hoa hồng khi bạn đăng ký hoặc giao dịch qua các liên kết bên dưới. '
         'Trước khi chọn, hãy kiểm tra phí, tỷ giá và loại chứng từ dịch vụ có thể cấp.</p>'
         + ''.join(cards) + '</section>')

PAGES={}
def put(slug,title,desc,label,body):PAGES[slug]=(title,desc,label,body)
def intro(name,msg,mini='Công cụ độc lập · Dành cho người Việt tại Nhật',style='hero compact'):
 return f'<header class="{style}"><div class="wrap"><p class="eyebrow">{mini}</p><h1>{name}</h1><p>{msg}</p></div></header>'
def article(name,msg,body):
 return intro(name,msg,'Hướng dẫn thực tế · Tiếng Việt')+'<article class="wrap section"><div class="box prose">'+body+'</div></article>'
def card(badge,h,p,url,label,tool=False):
 style = "card tool-card" if tool else "card"
 link = ' class="action"' if tool else ""
 return f'<article class="{style}"><span class="badge">{badge}</span><h3>{h}</h3><p>{p}</p><a href="{url}"{link}>{label} →</a></article>'
def sel(name,options):
 described = f' aria-describedby="{name}-help"' if name in {'period','relation','livelihood','income','documents'} else ''
 return f'<select id="{name}" name="{name}"{described}>'+''.join(f'<option value="{value}">{label}</option>' for value,label in options)+'</select>'
put('', 'Sổ Tay Việt Nhật | Công cụ Nenkin và thuế Nhật', 'Ước tính Nenkin một lần và tra điều kiện giảm trừ người thân ở Việt Nam. Công cụ không cần tài khoản, có nguồn chính thức Nhật Bản.', 'Trang chủ',
 intro('Tính Nenkin và kiểm tra giảm trừ thuế', 'Ước tính số tiền Nenkin khi rời Nhật hoặc kiểm tra điều kiện khai giảm trừ thuế cho người thân ở Việt Nam.',style='hero')+
 '<section class="wrap section"><h2>Chọn việc bạn đang cần làm</h2><div class="grid">'+
 card('Nenkin · 脱退一時金','Tính tiền Nenkin nhận một lần','Tách Kokumin và Kōsei. Xem mức ước tính trước thuế, phần giữ lại và số nhận ban đầu.','nenkin/','Mở công cụ Nenkin',tool=True)+
 card('Thuế 2026 · 扶養控除','Kiểm tra giảm trừ người thân','Xem điều kiện theo tuổi, hồ sơ gửi tiền và khoản giảm trừ thu nhập quốc gia.','giam-tru-nguoi-than/','Mở công cụ giảm trừ',tool=True)+
 '</div></section><section class="wrap section"><h2>Chuẩn bị trước khi nộp hồ sơ</h2><div class="grid">'+
 card('Checklist','Hồ sơ Nenkin một lần','Thời hạn hai năm, mẫu song ngữ và lưu ý nếu muốn quay lại Nhật.','ho-so-nenkin/','Xem hướng dẫn')+
 card('Thai sản &amp; Ikukyu','Quyền lợi khi sinh con ở Nhật','Tra các khoản hỗ trợ theo từng bước, từ trước ngày sinh đến khi đăng ký trợ cấp trẻ em.','thaisan-ikukyu/','Xem hướng dẫn')+
 card('Checklist','Giấy tờ gửi tiền nuôi người thân','Ai phải đạt mốc 380.000 ¥? Vì sao chứng từ phải thể hiện theo từng người?','gui-tien-nuoi-nguoi-than/','Xem hướng dẫn')+
 '</div></section><section class="wrap section"><div class="box prose"><h2>Con số đi cùng nguồn</h2><p>Không hứa mức hoàn thuế hoặc quyền nhận tiền. Bộ tính ghi rõ kỳ áp dụng và liên kết trực tiếp tới tài liệu Nhật Bản.</p><a href="phuong-phap/">Xem phương pháp và giới hạn</a></div></section>')
periods=[('', 'Chọn tháng')]+[(f'{2026 if i>=4 else 2027}-{i:02}',f'{i:02}/{2026 if i>=4 else 2027}') for i in [4,5,6,7,8,9,10,11,12,1,2,3]]
nf='''<form method="dialog" class="box" id="nenkin-form"><h2>Nhập thông tin đóng Nenkin</h2><p>Mở hồ sơ Nenkin để đối chiếu loại bảo hiểm, tháng làm mốc và số tháng đã đóng.</p><label for="kind">Loại Nenkin</label>'''+sel('kind',[('kosei','Kōsei · Qua công ty (厚生年金)'),('kokumin','Kokumin · Quốc dân (国民年金)')])+'''<label for="period">Tháng dùng để chọn bảng tính</label>'''+sel('period',periods).replace('<select ','<select required ')+'''
 <small id="period-help">Kokumin: chọn tháng cuối có đóng phí. Kōsei: nếu hồ sơ ghi mất tư cách tham gia (資格喪失) vào tháng 10/2026, chọn tháng 09/2026.</small>
 <label for="months">Bạn đã đóng loại Nenkin này bao nhiêu tháng?</label><input type="number" required min="0" max="119.75" step="1" id="months" name="months" aria-describedby="months-help" inputmode="decimal" placeholder="Ví dụ: 36">
 <small id="months-help">Ví dụ: đóng đủ 3 năm thì nhập 36. Với Kokumin, bỏ các tháng chưa nộp phí. Nếu được miễn một phần và đã đóng phần còn lại, <a href="#cach-tinh">xem cách quy đổi số tháng</a>.</small>
 <div id="average-wrap"><label for="average">Mức bình quân dùng để tính Kōsei (yên)</label><input type="number" required min="1" max="100000000" step="1" id="average" name="average" aria-describedby="average-help" inputmode="numeric" placeholder="Ví dụ: 300000">
 <small id="average-help">Dùng mức lương chuẩn (標準報酬月額) và thưởng chuẩn (標準賞与額) trong hồ sơ để tính bình quân. <a href="#cach-tinh">Xem cách tính</a>. Nếu mức bình quân là 30 man, nhập <strong>300000</strong>.</small></div>
 <div class="actions"><button class="action" type="submit" disabled>Tính ước lượng</button></div>
 <div class="result" id="result" tabindex="-1" role="status" aria-live="polite" hidden></div>
 </form>'''
put('nenkin','Tính Nenkin một lần 2026 | Sổ Tay Việt Nhật','Ước tính Nenkin một lần từ 04/2026 đến 03/2027 theo bảng JPS: Kokumin, Kōsei và 20,42% khấu trừ đối với Kōsei.','Nenkin',
 intro('Tính Nenkin nhận một lần','Bảng dùng cho mốc 04/2026 đến 03/2027. Đây là mô phỏng số tiền, không phải xác nhận quyền nhận.',style='page-header')+
 '<div class="wrap section"><noscript><p class="note">Máy tính cần JavaScript. Bạn vẫn có thể đọc công thức và nguồn ở dưới.</p></noscript><div class="layout">'+nf+f'''
 <aside class="box"><span class="badge">Đọc trước khi tính</span><h2>Không phải ai cũng nên rút</h2>
 <p>Điều kiện chính gồm không có quốc tịch Nhật, đã mất tư cách tham gia hệ thống công, không còn địa chỉ tại Nhật, đủ thời gian đóng và còn hạn nộp. Nếu đã có quyền hưởng lương hưu hoặc từng có quyền hưởng một số loại trợ cấp hưu trí, cần hỏi JPS.</p>
 <p>Khi đã nhận, thời gian tham gia trước khi yêu cầu sẽ không còn được tính vào hồ sơ Nenkin. Nếu định quay lại Nhật, đã gần đủ 10 năm, hoặc có hồ sơ nhiều hệ thống, hãy hỏi JPS trước.</p>
 <p><a href="{JPS}">日本年金機構 · Điều kiện và bảng mức</a><br><a href="../ho-so-nenkin/">Xem checklist hồ sơ</a></p></aside></div>
 <article class="box prose section"><h2 id="cach-tinh">Cách tính số tháng và mức bình quân</h2><p>Kokumin dùng bảng cố định theo kỳ và bậc tháng. Với miễn một phần đã đóng phần còn lại, hệ số số tháng tương ứng với mức miễn ¼, ½, ¾ là 0,75 / 0,5 / 0,25. Ví dụ: 24 tháng đủ điều kiện, kỳ trên, kết quả 215.040 ¥.</p>
 <p>Kōsei lấy thù lao chuẩn bình quân nhân hệ số. Với kỳ từ 04/2003, tổng các mức lương chuẩn và thưởng chuẩn chia cho tổng số tháng tham gia; kỳ trước đó có quy tắc khác, xem JPS. Ví dụ: 36 tháng và 300.000 ¥ cho 990.000 ¥ trước thuế, khoảng 787.842 ¥ nhận ban đầu. Kōsei bị giữ tại nguồn 20,42%; <a href="{WITH}">thủ tục khai quyết toán với NTA</a> là việc riêng, không bảo đảm được hoàn toàn bộ.</p>
 <p>Nếu khai ở thời điểm tương lai, kiểm tra lại quy định JPS trước khi dựa vào số này. Không áp dụng máy tính để cộng hai chế độ hoặc xác định quyền lợi theo hiệp định.</p></article></div>''')
yn=[('unknown','Chưa rõ'),('yes','Có / đã kiểm tra'),('no','Không')]
tf='''<form method="dialog" class="box" id="tax-form"><h2>Kiểm tra từng người thân</h2><p>Mỗi lượt kiểm tra một người. Với các câu chọn, dùng “Chưa rõ” hoặc “Chưa xác minh” nếu bạn chưa có đủ thông tin.</p>
 <label for="age">Người thân bao nhiêu tuổi vào ngày 31/12/2026?</label><input required type="number" min="0" max="130" step="1" name="age" id="age" inputmode="numeric">
 <label for="relation">Người này có quan hệ thế nào với bạn?</label>'''+sel('relation',[('unknown','Chưa rõ quan hệ có thuộc diện xét'),('yes','Thuộc nhóm thân nhân bên dưới'),('spouse','Là vợ/chồng'),('no','Ngoài nhóm thân nhân bên dưới')])+'''
 <small id="relation-help">Ví dụ thường gặp: cha mẹ, ông bà, con và anh chị em. Phạm vi gồm thân nhân cùng huyết thống trong 6 bậc hoặc thông gia trong 3 bậc. Vợ/chồng có mục khai riêng.</small>
 <label for="livelihood">Bạn có cùng sinh kế với người này và đủ điều kiện khai họ?</label>'''+sel('livelihood',yn)+'''
 <small id="livelihood-help">Chọn “Có” khi bạn đã xác nhận cả ba điểm: có cùng sinh kế (ví dụ bạn gửi tiền để hỗ trợ chi phí sinh hoạt), người này chưa được ai khác khai trùng và họ không thuộc diện nhân viên gia đình bị loại theo quy định thuế.</small>
 <label for="income">Thu nhập tính theo quy tắc thuế Nhật thuộc mức nào?</label>'''+sel('income',[('unknown','Chưa xác minh'),('ok','Không quá 620.000 ¥'),('over','Trên 620.000 ¥')])+'''
 <small id="income-help">Mức cần đối chiếu là tổng thu nhập theo quy tắc thuế Nhật (合計所得金額). Nếu bạn chỉ biết tổng lương ở Việt Nam, chọn “Chưa xác minh”.</small>
 <fieldset id="special" hidden><legend>Người thân từ 30 đến 69 tuổi</legend><label for="exception">Bạn xét theo tiền gửi hay theo diện ngoại lệ?</label>'''+sel('exception',[('none','Không dùng ngoại lệ; xét theo số tiền gửi'),('study','Rời Nhật để du học (đã xác nhận)'),('disability','Diện khuyết tật theo quy định (đã xác nhận)')])+'''
 <div id="amount-wrap"><label for="amount">Số tiền bạn gửi cho riêng người này trong năm (¥)</label><input type="number" min="0" step="1" id="amount" name="amount" aria-describedby="amount-help" inputmode="numeric"><small id="amount-help">Cộng các khoản có chứng từ gửi cho riêng người này để chi sinh hoạt hoặc học tập. Ví dụ: gửi 40 man yên thì nhập <strong>400000</strong>.</small></div></fieldset>
 <label for="documents">Đã có đủ chứng từ bắt buộc?</label>'''+sel('documents',yn)+'''
 <small id="documents-help">Đối chiếu giấy tờ chứng minh quan hệ, chứng từ chuyển tiền cho riêng người này và giấy tờ bổ sung theo diện khai. <a href="../gui-tien-nuoi-nguoi-than/">Xem hướng dẫn chứng từ</a>.</small>
 <div class="actions"><button class="action" type="submit" disabled>Kiểm tra điều kiện</button></div>
 <div class="result" id="result" tabindex="-1" role="status" aria-live="polite" hidden></div>
 </form>'''
put('giam-tru-nguoi-than','Giảm trừ người thân ở Việt Nam 2026 | Sổ Tay Việt Nhật','Kiểm tra 扶養控除 cho người thân ngoài Nhật: tuổi, điều kiện chuyển tiền 380.000 yên, chứng từ và số giảm trừ thu nhập năm 2026.','Giảm trừ',
 intro('Giảm trừ người thân ở Việt Nam','Chỉ kiểm tra khoản 扶養控除 thông thường của thuế thu nhập quốc gia Nhật cho năm 2026. Không tính thuế cư trú hay số tiền được hoàn.',style='page-header')+
 '<div class="wrap section"><noscript><p class="note">Máy kiểm tra cần JavaScript. Quy tắc và nguồn vẫn đọc được bên dưới.</p></noscript><div class="layout">'+tf+f'''
 <aside class="box"><span class="badge">Reiwa 8 · 令和8年</span><h2>380.000 ¥ có hai nghĩa</h2><p>Một là mức giảm trừ thu nhập của nhóm thông thường. Hai là mức tiền gửi tối thiểu cho một số người thân 30–69 tuổi ở ngoài Nhật. Đây là hai quy tắc khác nhau.</p>
 <p>Nhóm 16–29 hoặc từ 70 tuổi không dùng mốc tối thiểu chung 380.000 ¥ để qua điều kiện tuổi, nhưng vẫn cần xác minh các điều kiện khác và chứng từ.</p>
 <p><a href="{TAX}">国税庁 · Quy định 扶養控除</a><br><a href="{REV}">国税庁 · Sửa đổi năm 2026</a><br><a href="../gui-tien-nuoi-nguoi-than/">Xem hướng dẫn chứng từ</a></p></aside></div>
 <article class="box prose section"><h2>Ví dụ: gửi tiền cho mẹ 58 tuổi</h2><p>Nếu không có ngoại lệ, gửi có chứng từ 379.999 ¥ cho mẹ vẫn chưa đạt mốc; từ 380.000 ¥ mới đạt riêng điều kiện chuyển tiền. Cần kiểm tra tiếp thu nhập, quan hệ và hồ sơ. Nếu đủ điều kiện, khoản 380.000 ¥ là số giảm vào thu nhập để tính thuế, không phải số tiền được hoàn.</p>
 <p>Ví dụ người thân 21 tuổi đủ các điều kiện của 扶養控除 thông thường: mức 630.000 ¥; người từ 70 tuổi sống ở nước ngoài: 480.000 ¥. Công cụ không xét khoản giảm trừ cho vợ/chồng, khoản đặc biệt 19–22 tuổi hoặc hồ sơ năm có tử vong, đổi cư trú hay yếu tố đặc biệt.</p></article></div>''')
put('ho-so-nenkin','Hồ sơ nhận Nenkin một lần | Sổ Tay Việt Nhật','Checklist giấy tờ nhận Nenkin một lần, mốc hai năm, mẫu tiếng Việt của Japan Pension Service và điều cần kiểm tra trước khi rút.','Hồ sơ Nenkin',article('Hồ sơ Nenkin một lần','Chuẩn bị thông tin trước khi rời Nhật và đối chiếu biểu mẫu chính thức trước khi gửi.',f'''
<h2>1. Kiểm tra quyền lợi trước</h2><p>Xác định loại Nenkin và số tháng trong hồ sơ. Kiểm tra với JPS nếu có thời gian ở nhiều hệ thống, quay lại Nhật, gần mốc đủ điều kiện lương hưu, hoặc đã từng có quyền hưởng lương hưu. Nhận tiền một lần làm mất thời gian tham gia trước khi yêu cầu.</p>
<h2>2. Chuẩn bị hồ sơ</h2><ul><li>Tờ khai song ngữ và giấy tờ hộ chiếu theo danh sách đính kèm trong mẫu JPS.</li><li>Chứng từ về việc không còn địa chỉ ở Nhật nếu được yêu cầu. JPS có thể xác minh việc xóa đăng ký cư trú theo hồ sơ chuyển đi.</li><li>Thông tin tài khoản nhận đứng tên bạn và giấy tờ chứng minh tài khoản theo mẫu.</li><li>Giấy tờ thể hiện mã số Nenkin cơ bản. Không nhập những số này lên các máy tính online.</li></ul>
<h2>3. Xác định hạn và cách gửi</h2><p>Thông thường cần gửi trong vòng 2 năm: tính từ ngày mất tư cách tham gia, hoặc lần đầu không còn địa chỉ Nhật sau ngày đó nếu lúc mất tư cách bạn vẫn có địa chỉ Nhật. Đọc hướng dẫn JPS để kiểm tra ngày bắt đầu và hồ sơ của bạn.</p>
<h2>4. Sau khi nhận</h2><p>Giữ giấy thông báo quyết định chi trả. Nếu Kōsei bị khấu trừ, kiểm tra thủ tục khai với cơ quan thuế và người đại diện thuế tại Nhật. Đừng coi 20,42% là số chắc chắn hoàn lại.</p>
<p><a href="{JPSFORM}">Mẫu và hướng dẫn JPS tiếng Việt (PDF)</a> · <a href="{WITH}">NTA: quy trình thuế</a> · <a href="../nenkin/">Ước tính Nenkin</a></p>'''))
put('gui-tien-nuoi-nguoi-than','Chứng từ gửi tiền nuôi người thân ở Việt Nam | Sổ Tay Việt Nhật','Giải thích nhóm 30–69 tuổi, chứng từ theo từng người, phân biệt 380.000 yên gửi tiền với khoản giảm trừ thu nhập.','Chứng từ gửi tiền',article('Chứng từ gửi tiền nuôi người thân','Đừng chọn dịch vụ chuyển tiền trước khi biết mình cần loại bằng chứng nào.',f'''
<h2>Trước khi chuyển</h2><p>Lập một dòng hồ sơ cho mỗi người thân: tuổi cuối năm, quan hệ, mục đích và khoản tiền đã gửi. Nhóm 30–69 tuổi không thuộc ngoại lệ du học hoặc khuyết tật cần chứng minh đã nhận ít nhất 380.000 ¥ trong năm từ chính người khai để chi cho sinh hoạt hoặc học tập.</p>
<h2>Lưu gì?</h2><ul><li>Giấy tờ chứng minh quan hệ, kèm bản dịch tiếng Nhật nếu là tài liệu tiếng nước ngoài theo yêu cầu.</li><li>Chứng từ do bên chuyển tiền phát hành thể hiện người gửi, người nhận và giao dịch. Lưu theo từng người; không mặc định một khoản vào tài khoản đại diện đủ cho nhiều người.</li><li>Chứng từ bổ sung phù hợp nếu dùng ngoại lệ du học hoặc cần chứng minh ngưỡng 380.000 ¥.</li></ul>
<h2>Khi gửi tiền thường xuyên</h2><p>So sánh phí, tỷ giá, số tiền người nhận thực nhận và khả năng xuất chứng từ. Không nên chuyển thêm chỉ để đạt ngưỡng khi chưa đối chiếu quyền lợi thuế và nhu cầu thực tế của gia đình.</p>
<p><a href="{SEND}">Q&amp;A của NTA về người thân ở nước ngoài (PDF)</a> · <a href="../giam-tru-nguoi-than/">Kiểm tra giảm trừ</a></p>'''+remittance_offers()))
maternity_form = Path('thaisan-form.html').read_text(encoding='utf-8') + '<script type="module" src="../assets/thaisan.mjs"></script>'

put('thaisan-ikukyu','Thai sản, nghỉ chăm con và trợ cấp trẻ em | Sổ Tay Việt Nhật','Tra cứu tiền hỗ trợ sinh con, trợ cấp nghỉ thai sản, Mama/Papa Ikukyu và Jidō Teate tại Nhật.','Thai sản &amp; Ikukyu',
 intro('Thai sản và nghỉ chăm con ở Nhật','Xem khoản nào liên quan đến gia đình bạn, hỏi ai và cần chuẩn bị gì.',style='page-header')+maternity_form+'''<article class="wrap section maternity-v3"><div class="box maternity-guide">
<h2>Hướng dẫn theo từng giai đoạn</h2>
<section><h3>Trước ngày sinh</h3>
<h4>Tiền hỗ trợ chi phí sinh con (出産育児一時金)</h4>
<p>Hỏi bệnh viện và đơn vị bảo hiểm y tế về mức áp dụng và phương thức thanh toán trực tiếp. Khi dùng phương thức này, bảo hiểm thanh toán khoản hỗ trợ cho cơ sở y tế và gia đình xử lý phần chênh lệch theo hóa đơn.</p>
<p><a href="https://www.kyoukaikenpo.or.jp/benefit/childbirth/002/index.html">Kyōkai Kenpo · Hỗ trợ chi phí sinh con</a></p>
<h4>Trợ cấp nghỉ thai sản của mẹ (出産手当金)</h4>
<p>Nếu tham gia bảo hiểm y tế qua công việc, hỏi bộ phận nhân sự hoặc đơn vị bảo hiểm về thời gian nghỉ được tính, mức lương chuẩn và khoản lương công ty có trả trong thời gian nghỉ. Chuẩn bị ngày dự sinh và lịch nghỉ dự kiến.</p>
<p><a href="https://www.kyoukaikenpo.or.jp/benefit/childbirth/001/">Kyōkai Kenpo · Trợ cấp nghỉ thai sản</a></p>
</section>
<section><h3>Khi lên lịch nghỉ chăm con</h3>
<h4>Trợ cấp nghỉ chăm con (育児休業給付金)</h4>
<p>Cả bố và mẹ có thể hỏi nhân sự hoặc Hello Work về hồ sơ bảo hiểm việc làm và kỳ nghỉ của mình. Khi thử tính, chuẩn bị mức lương trước khi nghỉ, ngày bắt đầu và ngày kết thúc dự kiến của từng người.</p>
<h4>Nghỉ chăm con ngay sau sinh (産後パパ育休)</h4>
<p>Nếu bố muốn nghỉ sớm sau khi bé chào đời, hỏi công ty về lịch đăng ký và quyền lợi 出生時育児休業給付金. Ghi riêng ngày nghỉ của bố và ngày mẹ bắt đầu nghỉ chăm con để kiểm tra khoản hỗ trợ bổ sung 出生後休業支援給付金. Khoản bổ sung phụ thuộc vào thời gian nghỉ đủ điều kiện của từng người, tối đa 28 ngày.</p>
<p><a href="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000158500.html">MHLW · Hỏi đáp về nghỉ chăm con và trợ cấp</a></p>
</section>
<section><h3>Sau khi sinh</h3>
<h4>Trợ cấp trẻ em (児童手当)</h4>
<p>Hỏi chính quyền thành phố hoặc quận nơi bạn cư trú về hạn nộp, giấy tờ và cách tính thứ tự con. Nếu khai sinh ở địa phương khác, kiểm tra riêng thủ tục xin trợ cấp tại nơi cư trú.</p>
<p><a href="https://www.cfa.go.jp/policies/kokoseido/jidouteate">Cơ quan Trẻ em và Gia đình Nhật · Trợ cấp trẻ em</a></p>
</section>
<section><h3>Tham khảo cách tính chi tiết</h3>
<p><a class="action" href="https://shussan.ikukyu-simu.mhlw.go.jp/">Mở công cụ thử tính của Bộ Y tế, Lao động và Phúc lợi Nhật</a></p>
</section></div></article>''')
put('gioi-thieu','Giới thiệu dự án TroCapJP | Sổ Tay Việt Nhật','Mục đích, nguồn thông tin và mô hình duy trì dự án TroCapJP.','Giới thiệu',article(
 'Giới thiệu dự án TroCapJP','Sổ Tay Việt Nhật tập hợp công cụ và hướng dẫn tiếng Việt cho người Việt tại Nhật.','''
<h2>Bạn có thể làm gì trên trang?</h2>
<ul><li><a href="../nenkin/">Ước tính Nenkin nhận một lần</a> và chuẩn bị hồ sơ khi rời Nhật.</li>
<li><a href="../giam-tru-nguoi-than/">Kiểm tra giảm trừ người thân</a> và xem giấy tờ cần lưu khi gửi tiền.</li>
<li><a href="../thaisan-ikukyu/">Tra cứu thai sản và Ikukyu</a> trước khi trao đổi với công ty, bảo hiểm hoặc chính quyền địa phương.</li></ul>
<h2>Nguồn và phạm vi</h2><p>Các trang liên kết tới tài liệu của cơ quan phụ trách ở Nhật. Xem <a href="../phuong-phap/">phương pháp và phạm vi áp dụng</a> để biết bộ tính dùng kỳ nào và kết quả có ý nghĩa gì.</p>
<h2>Cách dự án duy trì hoạt động</h2><p>Công cụ được cung cấp miễn phí. Khi có liên kết tiếp thị, trang đặt nhãn PR và thông báo hoa hồng cạnh phần giới thiệu.</p>'''))
put('phuong-phap','Phương pháp và nguồn | Sổ Tay Việt Nhật','Nguồn Japan Pension Service và National Tax Agency, phạm vi năm và giới hạn của hai công cụ.','Phương pháp',article('Phương pháp và nguồn','Bản quy tắc được đối chiếu ngày 04/12/2026. Không phải trang của cơ quan nhà nước Nhật Bản.',f'''
<h2>Nenkin</h2><p><a href="{JPS}">Japan Pension Service: điều kiện và bảng chi trả</a>; <a href="{WITH}">National Tax Agency: thuế khấu trừ Kōsei</a>. Chỉ dùng cho mốc 04/2026–03/2027. Làm tròn số tiền ước tính đến yên, không cam kết khớp hồ sơ thực tế. Không dùng cho hồ sơ hợp nhất, sang năm chính sách chưa kiểm tra, hoặc tính hoàn thuế lần sau.</p>
<h2>Thuế thu nhập</h2><p><a href="{TAX}">NTA No.1180: 扶養控除</a>; <a href="{REV}">sửa đổi Reiwa 8</a>; <a href="{SEND}">Q&amp;A thân nhân ở ngoài Nhật</a>. Kiểm tra thuế thu nhập quốc gia năm 2026 đối với thân nhân không cư trú ở Nhật, không thay thế quyết toán hay tư vấn thuế.</p>
<h2>Quảng cáo</h2><p>Các liên kết tiếp thị, khi được bật, có nhãn PR và thông báo hoa hồng ngay cạnh phần giới thiệu. Công cụ và hướng dẫn hồ sơ được cung cấp độc lập với đối tác.</p>'''))
put('quyen-rieng-tu','Quyền riêng tư | Sổ Tay Việt Nhật','Cách công cụ xử lý dữ liệu nhập trong trình duyệt và cách lựa chọn Google Analytics.','Quyền riêng tư',article('Quyền riêng tư','Không cần tài khoản để tính. Đừng nhập thông tin định danh vào công cụ.','''
<h2>Dữ liệu bạn nhập</h2><p>Công cụ xử lý số tháng, mức thù lao và các câu trả lời ngay trên trình duyệt của bạn. Mã công cụ không gửi hay lưu giá trị của biểu mẫu. Nhà cung cấp hosting có thể xử lý nhật ký kỹ thuật khi tải trang theo chính sách của họ.</p>
<h2>Đo lường tùy chọn</h2><p>Nếu người vận hành cấu hình Google Analytics 4, khối lựa chọn sẽ xuất hiện cuối trang. Chỉ sau khi bạn đồng ý công cụ mới tải GA4. Sự kiện do trang gửi gồm đường dẫn không kèm chuỗi truy vấn hoặc định danh trong biểu mẫu, và việc hoàn thành công cụ nào. GA4 có thể dùng cookie và xử lý dữ liệu kỹ thuật theo <a href="https://policies.google.com/technologies/partner-sites">chính sách Google</a>. Có thể đổi lựa chọn ở cuối trang. Bản gốc không có ID GA4 nên không kích hoạt theo dõi.</p>
<h2>Liên kết ngoài</h2><p>Nguồn tham khảo và dịch vụ bên ngoài có chính sách riêng. Khi bạn mở liên kết tiếp thị, đối tác có thể ghi nhận lượt giới thiệu theo chính sách của họ. Trang không đính kèm dữ liệu biểu mẫu vào liên kết.</p>'''))
for slug,(title,desc,label,body) in PAGES.items():
 prefix='../' if slug else ''
 url=base+('/'+slug+'/' if slug else '/') if base else ''
 canonical=f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">' if url else ''
 nav=''.join(f'<a href="{prefix+k+"/" if k else prefix or "./"}"'+(' aria-current="page"' if k==slug else '')+'>'+PAGES[k][2]+'</a>' for k in ['','nenkin','giam-tru-nguoi-than','thaisan-ikukyu','gioi-thieu'])
 dest=Path(slug or '.');dest.mkdir(exist_ok=True)
 es=lambda s:html.escape(s,quote=True)
 dest.joinpath('index.html').write_text(f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{es(title)}</title><meta name="description" content="{es(desc)}"><meta name="color-scheme" content="light"><meta property="og:title" content="{es(title)}"><meta property="og:description" content="{es(desc)}"><meta property="og:type" content="website">{canonical}<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg"><link rel="stylesheet" href="{prefix}assets/site.css"><script defer src="{prefix}assets/config.js"></script><script defer src="{prefix}assets/analytics.js"></script><script type="module" src="{prefix}assets/app.mjs"></script></head><body><a class="skip" href="#main">Tới nội dung</a><header class="top"><div class="wrap"><a class="brand" href="{prefix or './'}"><span class="brand-icon"><img src="{prefix}assets/logo.svg" width="18" height="18" alt=""></span> TroCapJP</a><nav aria-label="Điều hướng chính">{nav}</nav></div></header><main id="main">{body}</main><footer class="foot"><div class="wrap"><strong>Sổ Tay Việt Nhật</strong><p class="muted">Nguồn chính thức, giải thích bằng tiếng Việt. Không phải cơ quan nhà nước hay dịch vụ tư vấn thuế.</p><div><a href="{prefix}gioi-thieu/">Giới thiệu</a><a href="{prefix}phuong-phap/">Phương pháp &amp; nguồn</a><a href="{prefix}quyen-rieng-tu/">Quyền riêng tư</a></div><div id="analytics-choice" hidden><span></span><button data-mode="yes">Đồng ý</button><button data-mode="no">Không / Tắt</button></div></div></footer></body></html>''',encoding='utf-8')
if base:
 locs=''.join(f'  <url><loc>{base}{"/"+s if s else ""}/</loc></url>\n' for s in PAGES)
 Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+locs+'</urlset>\n',encoding='utf-8')
 Path('robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n',encoding='utf-8')
else:
 Path('sitemap.xml').unlink(missing_ok=True)
 Path('robots.txt').write_text('User-agent: *\nAllow: /\n')
