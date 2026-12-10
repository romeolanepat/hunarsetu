const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.goto('http://127.0.0.1:8124/');await p.waitForTimeout(800);
 const r=await p.evaluate(async()=>{
   const t0=performance.now();await loadCities();const load=Math.round(performance.now()-t0);
   const out={};for(const q of ["bombay","calcutta","bangalore","banaras","allahabad","münchen","munich","muenchen","new delhi","gurgaon","noida","patna","hyderabad pakistan","springfield illinois","phagwara","kathmandu","reykjavik","ushuaia","tromsø","ho chi minh","nairobi","lagos"]){const s=performance.now();const res=searchCities(q,3);out[q]=[Math.round(performance.now()-s),res.map(x=>[x.city,x.state,x.country].filter(Boolean).join(", ")).join("  |  ")]}
   return {load,out,n:CITIES.r.length};
 });
 console.log("rows",r.n,"load+index ms",r.load);for(const [q,v] of Object.entries(r.out))console.log(`${q.padEnd(20)} ${String(v[0]).padStart(3)}ms  ${v[1]}`);console.log("errors",errs);await b.close();
})();
