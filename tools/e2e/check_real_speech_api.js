const {chromium}=require('playwright');
(async()=>{
 for(const [label,args,perms] of [["no microphone permission",[],[]],["fake microphone granted",["--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream"],["microphone"]]]){
  const b=await chromium.launch({args});
  const ctx=await b.newContext({viewport:{width:1000,height:900},permissions:perms});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
  await p.goto('http://127.0.0.1:8124/');await p.waitForTimeout(800);
  const info=await p.evaluate(()=>({SpeechRecognition:typeof window.SpeechRecognition,webkit:typeof window.webkitSpeechRecognition}));
  await p.click('.choice >> nth=0');await p.waitForTimeout(250);await p.click('#btn-skip');await p.waitForTimeout(250);
  await p.fill('#in-name','Romeo');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
  await p.click('.choice >> nth=1');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
  await p.fill('#in-city','Patna');await p.waitForFunction(()=>document.querySelector('#city-list')&&document.querySelector('#city-list').innerText.includes('Patna'));await p.keyboard.press('Enter');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
  await p.click('#btn-skip');await p.waitForTimeout(300);
  const before=await p.locator('#say-status').innerText();
  const micDisabled=await p.locator('#mic').isDisabled();
  await p.click('#mic');
  const states=[];for(let i=0;i<20;i++){await p.waitForTimeout(1000);states.push(await p.evaluate(()=>({status:document.getElementById('say-status').innerText,rec:document.getElementById('mic').classList.contains('rec'),bad:document.getElementById('say-status').classList.contains('bad')})))}
  // typing must still work after any failure
  await p.fill('#in-text','my tap is dripping');await p.waitForTimeout(200);
  const canContinue=await p.evaluate(()=>stepOK("say"));
  console.log(`== ${label}`);console.log('   API present:',JSON.stringify(info),'| mic button disabled:',micDisabled);
  console.log('   status before click:',before);
  const seen=[...new Set(states.map(s=>s.status+(s.rec?' [recording]':'')+(s.bad?' [error style]':'')))];seen.forEach(x=>console.log('   status after click:',x));
  console.log('   typing still works and Continue allowed:',canContinue,'| page errors:',errs);
  await b.close();
 }
})();
