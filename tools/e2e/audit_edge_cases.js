const {chromium}=require('playwright');
const fails=[];const ok=(c,m)=>{console.log(c?'  ✓':'  ✗',m);if(!c)fails.push(m)};
async function seekerTo(p,url,{photo,text,lang,say}){
  await p.goto(url);await p.waitForTimeout(700);
  if(lang==='hi'){await p.click('#btn-hi');await p.waitForTimeout(300)}
  await p.click('.choice >> nth=0');await p.waitForTimeout(250);await p.click('#btn-skip');await p.waitForTimeout(250);
  await p.fill('#in-name','Romeo');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
  await p.click('.choice >> nth=1');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
  await p.fill('#in-city',lang==='hi'?'पटना':'Patna');await p.waitForFunction(()=>document.querySelector('#city-list')&&document.querySelector('#city-list').innerText.match(/Patna|पटना/));await p.keyboard.press('Enter');await p.waitForTimeout(200);await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
  if(photo){await p.setInputFiles('#photo','chair.png');await p.waitForSelector('.preview');await p.click('#btn-next',{force:true})}else await p.click('#btn-skip');
  await p.waitForTimeout(300);
  if(say){await p.evaluate(t=>{window.__say=t},say);await p.click('#mic');await p.waitForTimeout(600)}else if(text)await p.fill('#in-text',text);
  await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
}
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1100,height:900}});
 await ctx.addInitScript(()=>{window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){window.__srLang=this.lang;setTimeout(()=>{this.onresult&&this.onresult({results:[[{transcript:window.__say||""}]]});this.onend&&this.onend()},200)}stop(){this.onend&&this.onend()}}});
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/404|40[0-9]/.test(m.text()))errs.push(m.text())});
 const txt=async s=>(await p.locator(s).first().innerText()).replace(/\s+/g," ");
 console.log('== photo only (no text), real AI');
 await seekerTo(p,'http://127.0.0.1:8123/',{photo:true});
 ok(/photo only|सिर्फ़ फोटो/.test(await txt('.rv')),'review says photo only');
 await p.click('#btn-next',{force:true});await p.waitForSelector('#result .headline, #result .block',{timeout:120000});
 const h=await txt('#result h2');console.log('   header:',h);
 ok(await p.locator('#result .headline').count()===1,'photo alone produces an analysis');
 ok(/Written by AI/.test(h),'analysis written by AI from the photo alone');
 console.log('   item:',await txt('#result .headline'),'| seen:',(await p.locator('#result .box').first().innerText().catch(()=>'')).replace(/\s+/g,' ').slice(0,120));
 console.log('== Hindi voice, real AI');
 await seekerTo(p,'http://127.0.0.1:8123/',{lang:'hi',say:'मेरी साइकिल का टायर पंक्चर हो गया है'});
 ok(await p.evaluate(()=>window.__srLang)==='hi-IN','Hindi UI uses hi-IN for the microphone');
 ok(/पंक्चर/.test(await txt('.rv')),'Hindi transcript in the review card');
 await p.click('#btn-next',{force:true});await p.waitForSelector('#helpers .helper',{timeout:120000});
 ok(/साइकिल/.test(await txt('#result .chips')),'Hindi voice -> cycle repair skill');
 ok(/हिंदी/.test(await txt('#result .box.nlp')),'NLP says Hindi');
 const bodyH=await txt('body');ok(!/\b(Same city|Match score|Likely causes|Offers:|Needs:)\b/.test(bodyH),'no English labels in Hindi results');
 await p.screenshot({path:'edge_hi_results.png',fullPage:true});
 for(const [label,port,retry,chip] of [['NO KEY',8125,false,/keyword mode/],['BAD KEY',8126,true,/AI ready/]]){
  console.log('==',label,'(new UI)');
  await seekerTo(p,`http://127.0.0.1:${port}/`,{photo:true,text:'my chair leg is loose'});
  ok(chip.test(await txt('#ai-text')),'header chip: '+await txt('#ai-text'));
  await p.click('#btn-next',{force:true});await p.waitForSelector('#result .headline',{timeout:60000});await p.waitForSelector('#helpers .helper',{timeout:30000});
  ok(/Not AI/.test(await txt('#result h2')),'labelled Not AI');
  ok(/photo could not be analysed/i.test(await txt('#result')),'photo note');
  ok((await p.locator('#result button:has-text("Try AI again")').count())===(retry?1:0),'retry button '+(retry?'shown':'hidden'));
  ok(await p.locator('#helpers .helper').count()===3,'3 helpers even without AI');
  await p.locator('#helpers .btn').first().click();await p.waitForSelector('#plan-card .steps li',{timeout:60000});ok(/Not AI/.test(await txt('#plan-card h2')),'template plan labelled Not AI');
 }
 ok(errs.length===0,'no page errors '+errs.join('|').slice(0,200));
 console.log(fails.length?'FAILED '+fails.length+': '+fails.join(' ;; '):'ALL OK');await b.close();
})().catch(e=>{console.error('CRASH',e.message);process.exit(1)});
