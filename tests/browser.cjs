const { chromium }=require('playwright');
const assert=require('node:assert/strict');
const {spawn}=require('node:child_process');
const port=18743;
const base='http://127.0.0.1:'+port+'/';
const server=spawn('python3',['-m','http.server',String(port),'--bind','127.0.0.1'],{stdio:'ignore'});
async function main(){
 for(let i=0;i<50;i++){try{const res=await fetch(base);if(res.ok)break;}catch{} await new Promise(r=>setTimeout(r,100));}
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox']});
 try{
 const page=await browser.newPage({viewport:{width:390,height:850}});
 const failures=[];const outside=[];
 page.on('pageerror',x=>failures.push(x.message));
 page.on('request',r=>{if(!r.url().startsWith(base))outside.push(r.url())});
 await page.goto(base);
 await page.getByRole('link',{name:'Tính Nenkin',exact:true}).click();
 await page.selectOption('#period','2026-12');
 await page.fill('#months','36');await page.fill('#average','300000');
 await page.getByRole('button',{name:'Tính ước lượng'}).click();
 await page.getByText('Ước tính nhận ban đầu: 787.842 ¥',{exact:true}).waitFor();
 await page.selectOption('#kind','kokumin');await page.fill('#months','24');
 await page.getByRole('button',{name:'Tính ước lượng'}).click();
 await page.getByText('Ước tính nhận ban đầu: 215.040 ¥',{exact:true}).waitFor();
 await page.getByRole('navigation').getByRole('link',{name:'Giảm trừ'}).click();
 await page.fill('#age','58'); await page.selectOption('#relation','yes'); await page.selectOption('#livelihood','yes');
 await page.selectOption('#income','ok'); await page.selectOption('#documents','yes'); await page.fill('#amount','379999');
 await page.getByRole('button',{name:'Kiểm tra điều kiện'}).click();
 await page.getByText('Không đạt điều kiện đang kiểm tra',{exact:true}).waitFor();
 await page.fill('#amount','380000');await page.getByRole('button',{name:'Kiểm tra điều kiện'}).click();
 await page.getByText('Khoản giảm trừ thu nhập: 380.000 ¥',{exact:true}).waitFor();
 for(const w of [360,390,768,1280]){
  await page.setViewportSize({width:w,height:850});
  for(const path of ['', 'nenkin/','giam-tru-nguoi-than/','ho-so-nenkin/','gui-tien-nuoi-nguoi-than/','phuong-phap/','quyen-rieng-tu/']){
   const res=await page.goto(base+path); assert.equal(res.status(),200); assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),w+' '+path);
  }
 }
 assert.deepEqual(failures,[]);assert.deepEqual(outside,[]);
 const no=await browser.newPage({javaScriptEnabled:false});
 await no.goto(base+'nenkin/');await no.fill('#months','36');await no.fill('#average','300000');
 assert.equal(await no.getByRole('button',{name:'Tính ước lượng'}).isDisabled(),true);
 assert.ok(!no.url().includes('?'));
 console.log('OK: Chromium mobile + desktop, both calculators, no overflow and no outbound requests by default.');
 } finally {await browser.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;}).finally(()=>server.kill());
