export const SYNC = '2026-12-04';
export const JPS = 'https://www.nenkin.go.jp/service/jukyu/seido/sonota-kyufu/dattai-ichiji/20150406.html';
export const NTA = 'https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180.htm';
const rates = [0,5,11,16,22,27,33,38,44,49,55];
export const monthLabels = ['4','5','6','7','8','9','10','11','12','1','2','3'];
export function nenkin({kind, period, months, average}) {
  if (!['kokumin','kosei'].includes(kind)) return {error:'Hãy chọn loại Nenkin.'};
  if (typeof period !== 'string' || !/^(2026-(0[4-9]|1[0-2])|2027-0[1-3])$/.test(period)) return {error:'Bản này chỉ tính cho mốc từ 04/2026 đến 03/2027.'};
  if (!Number.isFinite(months) || months < 0 || !Number.isInteger(months*4) || (kind==='kosei' && !Number.isInteger(months))) return {error:'Tháng Kōsei phải là số nguyên; Kokumin được nhập theo bước 0,25 tháng.'};
  if (months>=120) return {error:'Không ước tính: kiểm tra quyền hưởng lương hưu theo hồ sơ thực tế với JPS.'};
  if (months<6) return {error:'Chưa đủ mốc 6 tháng cho loại đã chọn. Nếu từng tham gia nhiều hệ thống, hãy hỏi JPS.'};
  if (kind==='kosei' && (!Number.isSafeInteger(average) || average <= 0 || average > 100000000)) return {error:'Cần nhập mức thù lao chuẩn bình quân (JPY nguyên), không phải lương thực nhận.'};
  const tier = Math.min(10, Math.floor(months/6));
  const gross = kind==='kokumin' ? 53760*tier : Math.round(average*rates[tier]/10);
  const withheld = kind==='kosei' ? Math.floor(gross*2042/10000) : 0;
  return {gross, withheld, net:gross-withheld, counted:tier*6, rate:kind==='kosei'?rates[tier]/10:null};
}
export function dependent({age, income, relation, livelihood, documents, exception, amount}) {
  if (!Number.isInteger(age) || age < 0 || age > 130) return {state:'check',why:'Nhập tuổi tại ngày 31/12/2026.'};
  if (relation==='spouse') return {state:'check',why:'Vợ/chồng thuộc nhóm giảm trừ riêng, nằm ngoài phạm vi công cụ này.'};
  if (relation==='no' || livelihood==='no') return {state:'no',why:'Không đạt điều kiện quan hệ hoặc cùng sinh kế trong diện đang xét.'};
  if (age<16) return {state:'no',why:'Dưới 16 tuổi không thuộc diện 扶養控除 thuế thu nhập quốc gia.'};
  if (income==='over') return {state:'no',why:'Vượt ngưỡng 620.000 ¥ theo quy tắc thu nhập 2026 của khoản 扶養控除 thông thường. Khoản đặc biệt cho một số người 19–22 tuổi không được xét ở đây.'};
  if (relation!=='yes' || livelihood!=='yes' || income!=='ok') return {state:'check',why:'Cần xác minh quan hệ, cùng sinh kế, không khai trùng và thu nhập tính theo quy tắc thuế Nhật.'};
  if (age>=30 && age<70 && !['study','disability'].includes(exception)) {
    if (!Number.isSafeInteger(amount) || amount<0) return {state:'check',why:'Cần tổng tiền mục đích sinh hoạt/học tập mà riêng người này nhận từ bạn trong năm.'};
    if (amount<380000) return {state:'no',why:'Nhóm 30–69 tuổi không thuộc ngoại lệ đã chọn cần ít nhất 380.000 ¥ cho riêng người này.'};
  }
  if (documents!=='yes') return {state:'check',why:'Chưa xác nhận đủ giấy tờ quan hệ và chuyển tiền cho từng người. Nếu áp dụng ngoại lệ du học, cần thêm giấy tờ theo NTA.'};
  return {state:'possible', deduction:age>=70 ? 480000 : age>=19 && age<=22 ? 630000 : 380000, why:'Có thể thuộc diện xét theo các lựa chọn đã nhập. Số bên dưới là khoản trừ khỏi thu nhập, không phải tiền thuế được hoàn.'};
}
