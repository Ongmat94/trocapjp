import test from 'node:test';
import assert from 'node:assert/strict';
class Element {
 constructor(value=''){this.value=value;this.children=[];this.events={};}
 addEventListener(ev,cb){this.events[ev]=cb;}
 fire(ev){this.events[ev]?.({preventDefault(){}});}
 querySelector(){return new Element();}
 append(x){this.children.push(x);}
 replaceChildren(...children){this.children=children;}
 focus(){this.focused=true;}
}
function form(data){
 let f=new Element();const object=Object.fromEntries(Object.entries(data).map(([k,v])=>[k,new Element(v)]));f.elements={...object,namedItem:(name)=>object[name]};return f;
}
test('Biểu mẫu đưa dữ liệu sang quy tắc và render kết quả',async()=>{
 const n=form({kind:'kosei',period:'2026-12',months:'36',average:'300000'});
 const t=form({age:'58',relation:'yes',livelihood:'yes',income:'ok',documents:'yes',exception:'none',amount:'379999'});
 const out=new Element();globalThis.document={querySelector:k=>({'#result':out,'#nenkin-form':n,'#tax-form':t}[k]),createElement:()=>new Element()};
 const events=[];globalThis.window={sotayMeasure:(...x)=>events.push(x)};
 await import('../assets/app.mjs');
 n.fire('submit');assert.match(out.children[0].textContent,/787.842/);assert.equal(out.focused,true);
 n.elements.kind.value='kokumin';n.elements.kind.fire('change');n.elements.months.value='24';n.fire('submit');assert.match(out.children[0].textContent,/215.040/);
 t.fire('submit');assert.match(out.children[0].textContent,/Không đạt/);
 t.elements.amount.value='380000';t.fire('submit');assert.match(out.children[2].textContent,/380.000/);
 assert.deepEqual(events,[['calculator_complete','nenkin'],['calculator_complete','nenkin'],['calculator_complete','dependent'],['calculator_complete','dependent']]);
});
