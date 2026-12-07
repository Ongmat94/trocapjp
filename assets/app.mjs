import { nenkin, dependent } from './rules.mjs';
const money=n=>new Intl.NumberFormat('vi-VN').format(n)+' ¥';
const field=(f,n)=>f.elements.namedItem(n)?.value??'';
const num=(f,n)=>field(f,n)===''?NaN:Number(field(f,n));
const nf=document.querySelector('#nenkin-form');
const tf=document.querySelector('#tax-form');
function output(form, header, lines){const box=document.querySelector('#result');const h=document.createElement('h2'); h.textContent=header;box.replaceChildren(h); for(const s of lines){const p=document.createElement('p');p.textContent=s;box.append(p);}box.hidden=false;box.focus();}
function addGuide(label, href) {
 const link = document.createElement('a');
 link.href = href;
 link.textContent = label;
 document.querySelector('#result').append(link);
}
if(nf){
 nf.querySelector("button[type=submit]").disabled=false;
 const refresh=()=>{const kok=field(nf,'kind')==='kokumin';const w=nf.querySelector('#average-wrap');w.hidden=kok;w.querySelector('input').disabled=kok;w.querySelector('input').required=!kok;nf.elements.months.step=kok?'0.25':'1';};
 nf.elements.kind.addEventListener('change',refresh);refresh();
 nf.addEventListener('submit',e=>{e.preventDefault();const v=nenkin({kind:field(nf,'kind'),period:field(nf,'period'),months:num(nf,'months'),average:num(nf,'average')});if(v.error)return output(nf,'Chưa có ước tính',[v.error]);
 output(nf,'Ước tính nhận ban đầu: '+money(v.net),['Trước thuế: '+money(v.gross)+' · Thuế khấu trừ ước tính: '+money(v.withheld),'Bậc tính: '+v.counted+' tháng'+(v.rate===null?'': ' · hệ số '+v.rate.toLocaleString('vi-VN'))+'.','Mô phỏng cho một hệ thống; không xác nhận đủ điều kiện và không tính khoản hoàn thuế lần sau.']);window.sotayMeasure?.('calculator_complete','nenkin');});
}
if(tf){
 tf.querySelector("button[type=submit]").disabled=false;
 const refresh=()=>{const age=num(tf,'age');const show=!Number.isNaN(age)&&age>=30&&age<=69;tf.querySelector('#special').hidden=!show;const need=show&&field(tf,'exception')==='none';tf.querySelector('#amount-wrap').hidden=!need;tf.elements.amount.disabled=!need;};
 tf.elements.age.addEventListener('input',refresh);tf.elements.exception.addEventListener('change',refresh);refresh();
 tf.addEventListener('submit',e=>{e.preventDefault();const get=n=>field(tf,n);const r=dependent({age:num(tf,'age'),income:get('income'),relation:get('relation'),livelihood:get('livelihood'),documents:get('documents'),exception:get('exception'),amount:num(tf,'amount')});
 output(tf, {possible:'Có thể thuộc diện xét',no:'Không đạt điều kiện đang kiểm tra',check:'Cần xác minh thêm'}[r.state],[r.why,...(r.deduction?['Khoản giảm trừ thu nhập: '+money(r.deduction)]:[])]);
 if(r.state!=='no') addGuide('Xem giấy tờ và cách lưu chứng từ gửi tiền','../gui-tien-nuoi-nguoi-than/');
 window.sotayMeasure?.('calculator_complete','dependent');});
}
for (const f of [nf,tf].filter(Boolean)) f.addEventListener('change',()=>{document.querySelector('#result').hidden=true;});
