const {chromium}=require('playwright');
const MODE=process.argv[2]||'server',VP=process.argv[3]||'desk';
const URL=MODE==='live'?'https://romeolanepat.github.io/hunarsetu/':MODE==='static'?'http://127.0.0.1:8124/':'http://127.0.0.1:8123/';
const fails=[];const ok=(c,m)=>{console.log(c?'  ✓':'  ✗',m);if(!c)fails.push(m)};
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:VP==='mob'?{width:390,height:844}:{width:1200,height:900},permissions:[]});
 await ctx.addInitScript(()=>{window.SpeechRecognition=window.webkitSpeechRecognition=class{constructor(){this.lang=""}start(){window.__srLang=this.lang;setTimeout(()=>{this.onresult&&this.onresult({results:[[{transcript:window.__say||"meri cycle ka tyre puncture ho gaya hai"}]]});this.onend&&this.onend()},250)}stop(){this.onend&&this.onend()}}});
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push('PAGE '+e));p.on('console',m=>{if(m.type()==='error'&&!/404/.test(m.text()))errs.push('CON '+m.text())});
 const txt=async s=>(await p.locator(s).first().innerText()).replace(/\s+/g,' ');
 const cnt=s=>p.locator(s).count();
 const title=async()=>txt('#step-title');
 const junk=async(where)=>{const b=await p.evaluate(()=>document.body.innerText);const m=b.match(/\bnull\b|\bundefined\b|\bNaN\b|\[object [A-Za-z]+\]/g);ok(!m,'no stray null/undefined/NaN/[object] on screen at '+where+(m?' -> '+m.join(','):''))};
 console.log(`== ${MODE} / ${VP}`);
 await p.goto(URL);await p.waitForTimeout(900);
 // ---- step 1
 await junk('step 1');
 ok(/What brings you/.test(await title()),'step 1 asks why you are here');
 ok(await cnt('.choice')===2,'two options on step 1');
 ok(/need help/i.test(await txt('.choice >> nth=0'))&&/help people/i.test(await txt('.choice >> nth=1')),'options: ask for help / offer help');
 ok(await p.locator('#btn-next').isHidden(),'no Continue button on step 1 (choosing advances)');
 ok(/Step 1 of/.test(await txt('#step-label')),'step label shown');

 // ================= SEEKER =================
 await p.click('.choice >> nth=0');await p.waitForTimeout(350);
 ok(/in return/i.test(await title())&&/optional/i.test(await title()),'seeker: optional "what can you offer" step');
 ok(await cnt('.tag')===32,'32 kinds of work listed, electrical excluded');
 ok(!(await txt('.chipgrid')).includes('Electrical'),'electrical is not offered as work');
 ok(await p.locator('#btn-skip').isVisible(),'skip available');
 await p.click('.tag >> nth=5');await p.click('.tag >> nth=2');   // gardening, cycle repair
 ok(await p.locator('#btn-skip').isHidden(),'skip hides once something is chosen');
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 // name
 ok(/call you/i.test(await title()),'asks for the name');
 await p.click('#btn-next',{force:true});ok(/2 to 30/.test(await txt('#step-err')),'empty name is refused with a message');
 await p.fill('#in-name','9876543210');await p.click('#btn-next',{force:true});ok(/2 to 30/.test(await txt('#step-err')),'phone number as name refused');
 await p.fill('#in-name','Romeo');await p.keyboard.press('Enter');await p.waitForTimeout(300);
 // phone (optional)
 ok(await cnt('#in-phone')===1,'asks for a phone number');
 ok(await p.locator('#btn-skip').isVisible(),'the phone number can be skipped');
 await p.fill('#in-phone','abc');await p.click('#btn-next',{force:true});await p.waitForTimeout(200);
 ok(/does not look like/i.test(await txt('#step-err')),'something that is not a number is refused');
 await p.fill('#in-phone','+91 98765 43210');await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 // free time
 ok(/free/i.test(await title()),'asks for free time');
 await p.click('#btn-next',{force:true});ok(/at least one time/i.test(await txt('#step-err')),'no free time is refused');
 await p.click('.choice >> nth=0');await p.click('.choice >> nth=2');
 ok(await p.locator('.choice[aria-checked=true]').count()===2,'two time slots selected');
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 // city
 ok(/city/i.test(await title()),'asks for the city');
 await p.click('#btn-next',{force:true});ok(/pick your city/i.test(await txt('#step-err')),'city is required');
 await junk('city step (nothing typed yet)');
 await p.fill('#in-city','patn');await p.waitForSelector('#city-list li',{timeout:15000});
 const first=(await p.locator('#city-list li >> nth=0').innerText()).replace(/\n+/g,', ');
 ok(/Patna.*Bihar, India/.test(first),'typing "patn" lists "Patna, Bihar, India" first: '+first);
 ok(await cnt('#city-list li')>=3,'several suggestions');
 await p.keyboard.press('ArrowDown');await p.keyboard.press('ArrowUp');await p.keyboard.press('Enter');await p.waitForTimeout(200);
 ok(/Patna, Bihar, India/.test(await p.inputValue('#in-city')),'Enter picks the city: '+await p.inputValue('#in-city'));
 ok(await cnt('.picked')===1,'picked city shown');
 // typing again clears the pick (must re-pick)
 await p.fill('#in-city','Pune');await p.waitForSelector('#city-list li');ok(await cnt('.picked')===0,'editing the box clears the pick');
 await p.click('#city-list li >> nth=0');ok(/Pune, Maharashtra, India/.test(await p.inputValue('#in-city')),'mouse pick works');
 // world coverage + localities excluded
 for(const [q,want] of [['sydn',/Sydney, New South Wales, Australia/],['new york',/New York City, New York, United States/],['londo',/London, England, United Kingdom/],['tokyo',/Tokyo, Tokyo, Japan/],['dhaka',/Dhaka, Dhaka Division, Bangladesh/],['nairobi',/Nairobi/],['são paulo',/S.o Paulo/],['mumbai',/Mumbai, Maharashtra, India/],['patna bihar',/Patna, Bihar, India/],['पटना',/Patna|पटना/],['दिल्ली',/Delhi|दिल्ली/]]){
   await p.fill('#in-city',q);await p.waitForTimeout(450);const t0=(await p.locator('#city-list').innerText().catch(()=>'' )).replace(/\n+/g,', ');
   ok(want.test(t0),`search "${q}" finds it`);
 }
 await p.fill('#in-city','dwarka');await p.waitForTimeout(450);
 ok(!/Dwarka, Delhi/i.test(await p.locator('#city-list').innerText()),'"Dwarka" (a Delhi locality) is not offered as a city');
 await p.fill('#in-city','zzzzqq');await p.waitForTimeout(450);ok(/No city found/.test(await p.locator('#city-list').innerText()),'unknown text -> "No city found"');
 await p.fill('#in-city','Patna');await p.waitForFunction(()=>document.querySelector('#city-list').innerText.includes('Patna'));await p.keyboard.press('Enter');await p.waitForTimeout(200);
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 // photo (CV)
 ok(/photo|problem/i.test(await title())&&/optional/i.test(await title()),'photo step is optional');
 ok(/appliance.*engine.*(land|water)|failed engine/i.test(await txt('.stepbody')),'photo step mentions appliance / engine / polluted land or water');
 ok(await p.locator('#btn-skip').isVisible(),'photo can be skipped');
 await p.setInputFiles('#photo','chair.png');await p.waitForSelector('.preview');
 ok(await cnt('.preview img')===1,'photo preview shown');
 ok(await p.locator('#btn-skip').isHidden(),'skip hides after a photo');
 await p.click('text=Remove photo');ok(await cnt('.drop')===1,'photo can be removed');
 await p.click('#btn-skip');await p.waitForTimeout(300);ok(/wrong|tell us/i.test(await title()),'skipping the photo goes to the speak step');
 // speak step (NLP)
 ok(await cnt('#mic')===1&&await cnt('#in-text')===1,'microphone and an editable transcript box');
 ok(/heard/i.test(await txt('label[for=in-text]')),'box explains it shows what the AI heard');
 await p.click('#btn-next',{force:true});ok(/speak or type/i.test(await txt('#say-err')),'cannot continue with nothing said');
 await p.evaluate(()=>{window.__say="meri cycle ka tyre puncture ho gaya hai"});
 await p.click('#mic');await p.waitForTimeout(700);
 ok((await p.inputValue('#in-text')).includes('puncture'),'voice transcript appears in the box: '+await p.inputValue('#in-text'));
 ok(await p.evaluate(()=>window.__srLang)==='en-IN','mic uses en-IN in English');
 ok(/Hinglish/.test(await txt('#nlp-live'))&&/cycle/.test(await txt('#nlp-live')),'live NLP: language + keywords: '+await txt('#nlp-live'));
 await p.fill('#in-text','my cycle tyre has a puncture');await p.waitForTimeout(200);
 ok(/English/.test(await txt('#nlp-live')),'editing the transcript updates the NLP preview');
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 await junk('speak step');
 // review
 ok(/Check your details/.test(await title()),'final card: check your details');
 const rv=await txt('.rv');
 ok(/Romeo/.test(rv)&&/Patna, Bihar, India/.test(rv)&&/Weekday evenings/.test(rv)&&/Weekend evenings/.test(rv),'review shows name, city, free time: '+rv.slice(0,160));
 ok(/Gardening, Cycle repair|Cycle repair, Gardening/.test(rv),'review shows what I can offer');
 ok(/my cycle tyre has a puncture/.test(rv),'review shows the typed/spoken problem');
 ok(/Search for help/.test(await txt('#btn-next')),'button says "Search for help"');
 // edit link goes back
 await p.click('.rv >> text=Edit >> nth=0');await p.waitForTimeout(300);ok(/call you/i.test(await title()),'Edit jumps to that step');
 // walk forward until the photo step, so adding a question to the wizard does not break this
 for(let i=0;i<7&&await cnt('#photo')===0;i++){await p.click('#btn-next',{force:true});await p.waitForTimeout(300)}
 ok(await cnt('#photo')===1,'reached the photo step from the review');
 // add photo then through
 await p.setInputFiles('#photo','chair.png');await p.waitForSelector('.preview');await p.click('#btn-next',{force:true});await p.waitForTimeout(300);await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 ok(await cnt('.rv img')===1,'review shows the uploaded image');
 ok(!/my cycle tyre has a puncture/.test(await txt('.rv')),'with a photo, the final card shows the image instead of the words');
 await junk('review');
 await p.screenshot({path:`a2_${MODE}_${VP}_review.png`,fullPage:true});
 // search
 await p.click('#btn-next',{force:true});
 await p.waitForSelector('#result .headline, #result .block',{timeout:120000});await p.waitForSelector('#helpers .helper',{timeout:30000});
 ok(await p.locator('#wizard').isHidden()&&await p.locator('#results').isVisible(),'results page replaces the cards');
 ok(/Romeo/.test(await txt('#sumbar'))&&/Patna/.test(await txt('#sumbar')),'summary bar shows name and city');
 const hdr=await txt('#result h2');console.log('   analysis header:',hdr);
 ok(await cnt('#result .box.nlp')===1,'NLP box in results');
 ok(await cnt('#helpers .helper')===3,'3 helpers');
 ok(await cnt('#helpers .facts')===3,'each helper shows where they are');  // txt() flattens newlines, so count nodes
 ok(/in your city|km away/.test(await txt('#helpers')),'helpers show distance info');
 // This searcher offers work in return, and the score gives a two-way swap (25) more than the same city (15),
 // so the best matches are swap partners, nearest first. Local-first for a searcher who offers nothing is
 // checked exhaustively in test_app.py (every city, skill, language and time slot).
 ok(/Two-way swap/.test(await txt('#helpers')),'swap partners are found and labelled');
 ok(/Patna/.test((await p.locator('#helpers .helper').first().innerText())),'the first card is someone in the searcher\'s own city');
 ok(/listed first/.test(await txt('#helpers')),'the page says why local people come first');
 ok(/@demo\.invalid/.test(await txt('#helpers')),'every card shows a contact address');
 ok(await p.locator('#helpers button:has-text("Reach out")').count()===3,'every card has a Reach out button');
 // reach out -> the simulated confirmation, which must say plainly that nothing was sent
 await p.locator('#helpers button:has-text("Reach out")').first().click();await p.waitForTimeout(500);
 ok(await p.locator('#sent').isVisible()&&await p.locator('#results').isHidden(),'Reach out opens the confirmation page');
 const sentTxt=await txt('#sent');
 ok(/on its way/.test(sentTxt),'confirmation says the message was sent');
 ok(/@demo\.invalid/.test(sentTxt),'confirmation names the inbox');
 ok(/Demo only/.test(sentTxt)&&/no message was actually sent/i.test(sentTxt),'confirmation admits nothing was really sent');
 await junk('reach-out confirmation');
 await p.screenshot({path:`a2_${MODE}_${VP}_sent.png`,fullPage:true});
 await p.click('button:has-text("Back to the matches")');await p.waitForTimeout(500);
 ok(await p.locator('#results').isVisible(),'"Back to the matches" returns to the results');
 ok(await cnt('#chart .crow')===0&&await p.locator('#skills').isHidden(),'skill-gap chart is not on the results page');
 // the skill gap lives on its own page at #skills, reached from the header
 await p.click('#btn-skills');await p.waitForTimeout(400);
 ok(await p.locator('#skills').isVisible()&&await p.locator('#results').isHidden(),'header link opens the skill-gap page');
 ok(await cnt('#chart .crow')===33,'skill-gap page: 33 skill rows');
 ok(/Biggest gap|offers cover all/.test(await txt('#gap')),'skill-gap page names the biggest gap');
 ok(/#skills$/.test(p.url()),'skill-gap page has its own URL (#skills): '+p.url());
 await junk('skill-gap page');
 await p.screenshot({path:`a2_${MODE}_${VP}_skills.png`,fullPage:true});
 await p.click('#btn-skills-back');await p.waitForTimeout(400);
 ok(await p.locator('#results').isVisible(),'Back returns from the skill-gap page to the results');
 // something the app does not cover: say so, do not invent causes
 await p.click('text=Edit my details');await p.waitForTimeout(400);
 await p.click('.rv >> text=Edit >> nth=-1');await p.waitForTimeout(400);  // the last row is the problem, whatever rows come before it
 // a photo was added earlier, so that Edit link lands on the photo step; drop it and move on to the words
 if(await p.locator('#in-text').count()===0){await p.click('text=Remove photo').catch(()=>{});await p.waitForTimeout(200);
   await p.click('#btn-skip',{force:true}).catch(()=>{});await p.waitForTimeout(400);}
 await p.waitForSelector('#in-text',{timeout:15000});
 await p.fill('#in-text','i need a bank loan and legal advice');await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForSelector('#result .panel',{timeout:120000});await p.waitForTimeout(600);
 const oos=await txt('#result');
 ok(/could not match this|\u091c\u094b\u0921\u093c \u092a\u093e\u090f/.test(oos),'out of scope: says plainly it was not matched');
 ok(/clothes and bags|\u0915\u092a\u0921\u093c\u0947 \u0914\u0930 \u092c\u0948\u0917/.test(oos),'out of scope: lists what the app covers');
 ok(!/wear and tear/i.test(oos),'out of scope: no invented causes');
 ok(!/ordinary hand-tool repair/i.test(oos),'out of scope: safety line does not claim it is an ordinary repair');
 ok(/could not tell which skill/i.test(await txt('#helpers')),'out of scope: the skill chooser is still offered');
 await junk('out-of-scope results');
 // the same question that used to find nobody: learning to bake is in range now
 await p.click('text=Edit my details');await p.waitForTimeout(400);
 await p.click('.rv >> text=Edit >> nth=-1');await p.waitForTimeout(400);  // the last row is the problem, whatever rows come before it
 await p.waitForSelector('#in-text',{timeout:15000});
 await p.fill('#in-text','mujhe cake banana seekhna hai');await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForSelector('#helpers .helper',{timeout:120000});await p.waitForTimeout(500);
 const learnTxt=await txt('#result');
 ok(/Baking/i.test(learnTxt),'"mujhe cake banana seekhna hai" is understood as Baking');
 ok(/Learning, not a repair/.test(learnTxt),'it is marked as learning rather than a repair');
 ok(!/Likely causes/.test(learnTxt),'a learning request gets no "likely causes"');
 ok(await cnt('#helpers .helper')===3,'three people can teach baking');
 ok(/Patna/.test(await (await p.locator('#helpers .helper').first()).innerText()),'the first teacher is local');
 await junk('learning results');
 await p.screenshot({path:`a2_${MODE}_${VP}_learn.png`,fullPage:true});
 // put a real problem back so the rest of the audit runs on a proper match
 await p.click('text=Edit my details');await p.waitForTimeout(400);
 await p.click('.rv >> text=Edit >> nth=-1');await p.waitForTimeout(400);  // the last row is the problem, whatever rows come before it
 await p.waitForSelector('#in-text',{timeout:15000});
 await p.fill('#in-text','my cycle tyre has a puncture');await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 await p.click('#btn-next',{force:true});await p.waitForSelector('#helpers .helper',{timeout:120000});await p.waitForTimeout(400);
 ok(await cnt('#helpers .helper')===3,'a real repair still finds 3 helpers after the out-of-scope detour');
 await junk('results');
 await p.screenshot({path:`a2_${MODE}_${VP}_results.png`,fullPage:true});
 // plan
 await p.locator('#helpers .btn').first().click();await p.waitForSelector('#plan-card .steps li',{timeout:120000});
 ok(await cnt('#plan-card .steps li')>=1,'plan shown');
 // Hindi switch with results
 await p.click('#btn-hi');await p.waitForFunction(()=>!document.querySelector('.spin'),{timeout:120000});await p.waitForTimeout(500);
 ok(/हुनरसेतु/.test(await txt('h1')),'Hindi title');
 const body=await txt('body');
 const eng=(body.match(/\b(Step \d|Continue|Check your details|Weekday evenings|Match score|Same city|Joint plan|Likely causes|Search for help|Edit my details)\b/g)||[]);
 ok(eng.length===0,'no English UI leftovers after switching to Hindi'+(eng.length?': '+eng.join(','):''));
 await p.screenshot({path:`a2_${MODE}_${VP}_results_hi.png`,fullPage:true});
 // edit details -> wizard review in Hindi
 await p.click('text=मेरा विवरण बदलिए');await p.waitForTimeout(400);
 ok(/अपना विवरण जाँचिए/.test(await title()),'edit details returns to the review card (Hindi)');
 ok(/पटना, Bihar, India|पटना/.test(await txt('.rv')),'Hindi city name shown in review');
 await p.screenshot({path:`a2_${MODE}_${VP}_review_hi.png`,fullPage:true});
 // new search resets
 await p.click('#btn-next',{force:true});await p.waitForSelector('#helpers .helper',{timeout:120000});
 await p.click('text=फिर से शुरू कीजिए');await p.waitForTimeout(400);
 ok(await p.locator('#wizard').isVisible()&&/किसलिए/.test(await title()),'start over returns to step 1');
 ok(await p.inputValue('#btn-next').catch(()=>'')===''&&await p.locator('.choice[aria-pressed=true]').count()===0,'form was reset');

 // ================= BLOCKED =================
 await p.click('#btn-en');await p.waitForTimeout(300);
 await p.click('.choice >> nth=0');await p.waitForTimeout(300);await p.click('#btn-skip');await p.waitForTimeout(250);
 await p.fill('#in-name','Asha');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 await p.click('#btn-skip');await p.waitForTimeout(250);  // skip the phone
 await p.click('.choice >> nth=1');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 await p.fill('#in-city','Chhoti Gaon Xyz');await p.waitForFunction(()=>document.querySelector('#city-list')&&document.querySelector('#city-list').innerText.includes('not listed'));
 ok(/My place is not listed/.test(await txt('#city-list li >> nth=-1')),'unknown place offers "My place is not listed: add ..."');
 await p.click('#city-list li >> nth=-1');await p.waitForSelector('#custom-country');
 await p.click('#btn-next',{force:true});ok(/pick your city/i.test(await txt('#step-err')),'a typed place is not accepted until the country is added');
 await p.click('text=Use this place');ok(/Choose a country|choose a country/i.test(await txt('.box .err')),'country is required for a typed place');
 await p.selectOption('#custom-country','India');await p.fill('#custom-state','Bihar');await p.click('text=Use this place');await p.waitForTimeout(200);
 ok(/Chhoti Gaon Xyz, Bihar, India/.test(await p.inputValue('#in-city')),'typed place accepted: '+await p.inputValue('#in-city'));
 await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 await p.click('#btn-skip');await p.waitForTimeout(250);
 await p.fill('#in-text','gas smell from cylinder');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);await p.click('#btn-next',{force:true});
 await p.waitForSelector('#result .block',{timeout:60000});await p.waitForSelector('#pros .helper',{timeout:30000});
 ok(/112/.test(await txt('#result')),'gas -> red block with 112');
 ok(await cnt('#pros .helper')===3&&/Gas technician/.test(await txt('#pros')),'gas -> 3 gas technicians');
 ok(await cnt('#helpers .helper')===0&&await cnt('#plan-card')===0,'blocked: no peer helpers, no plan');
 ok(/Bihar|Patna|Gaya|Muzaffarpur|Ranchi|Delhi/.test(await txt('#pros')),'professionals shown with city'); ok(/Chhoti Gaon Xyz/.test(await txt('#sumbar')),'typed place shown in the summary bar');
 await junk('blocked results');
 await p.screenshot({path:`a2_${MODE}_${VP}_blocked.png`,fullPage:true});

 // ================= OFFERER =================
 await p.click('text=Start over');await p.waitForTimeout(400);
 await p.click('.choice >> nth=1');await p.waitForTimeout(350);
 ok(/call you/i.test(await title()),'offering help: goes straight to the next question (name), no work question');
 ok(!/in return|What work/i.test(await title()),'no "what work can you help with" card for helpers');
 await p.fill('#in-name','Meera');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 ok(await cnt('#in-phone')===1,'helpers are asked for a phone number too');
 await p.fill('#in-phone','+91 98765 43211');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 ok(/free/i.test(await title()),'then free time');
 await p.click('.choice >> nth=0');await p.click('#btn-next',{force:true});await p.waitForTimeout(250);
 await p.fill('#in-city','Patna');await p.waitForFunction(()=>document.querySelector('#city-list').innerText.includes('Patna'));await p.keyboard.press('Enter');await p.click('#btn-next',{force:true});await p.waitForTimeout(300);
 ok(/Check your details/.test(await title())&&/Step 6 of 6/.test(await txt('#step-label')),'helper: 6 cards in total, then the review');
 ok(!/Help needed|Can help with/.test(await txt('.rv')),'helper review has only name, city and free time');
 ok(/Join as a helper/.test(await txt('#btn-next')),'button says "Join as a helper"');
 await p.click('#btn-next',{force:true});await p.waitForSelector('#done .card',{timeout:30000});
 ok(/Welcome, Meera/.test(await txt('#done')),'welcome screen');
 ok(await cnt('#done .helper')===3,'3 people who could use help are shown right away');
 ok(/helping hand/i.test(await txt('#done .helper >> nth=0')),'they are listed as needing a helping hand (no work chosen yet)');
 ok(/Patna/.test(await txt('#done .helper >> nth=0')),'nearest first');
 ok(await cnt('#done .tag')===32,'optional "what work can you help with" chips offered here');
 await p.click('#done .tag >> nth=0');await p.click('text=Update my matches');await p.waitForFunction(()=>document.body.innerText.includes('Updated'));
 ok(/Tailoring/.test(await txt('#done .helper >> nth=0'))&&/Needs the work you offer/.test(await txt('#done .helper >> nth=0')),'after choosing work, matches show only people who need exactly that');
 // writing to one of them
 ok(/\+91 00000/.test(await txt('#done')),'people who need help show a demo phone number');
 ok(/demo number|\u0921\u0947\u092e\u094b \u0928\u0902\u092c\u0930/.test(await txt('#done')),'the number is labelled a demo one');
 ok(await p.locator('#done button:has-text("Write a message")').count()===3,'every card has a Write a message button');
 await p.locator('#done button:has-text("Write a message")').first().click();
 await p.waitForSelector('#msg-text',{timeout:120000});await p.waitForTimeout(400);
 const outMsg=await p.inputValue('#msg-text');
 const outWords=outMsg.split(/\s+/).filter(Boolean).length;
 ok(outWords>=40&&outWords<=100,'the message is '+outWords+' words');
 ok(/Meera/.test(outMsg),'it is written in the volunteer name');
 ok(/\+91 98765 43211/.test(outMsg),'their own number is added so the other person can reply');
 ok(!/\+91 00000/.test(outMsg),'the recipient number is not inside the message itself');
 const outScreen=await txt('#reach');
 ok(/How to send it|\u0915\u0948\u0938\u0947 \u092d\u0947\u091c\u0947\u0902/.test(outScreen),'it says how to send it');
 ok(/WhatsApp|\u0935\u094d\u0939\u093e\u091f\u094d\u0938\u0910\u092a/.test(outScreen),'WhatsApp or SMS is named');
 ok(/\+91 00000/.test(outScreen),'the number to send it to is shown');
 ok(/Demo only|\u0938\u093f\u0930\u094d\u092b\u093c \u0921\u0947\u092e\u094b/.test(outScreen),'it says the number is not real');
 ok(await cnt('#reach button:has-text("Copy")')>=1,'there is a copy button');
 await junk('message screen');
 await p.screenshot({path:`a2_${MODE}_${VP}_message.png`,fullPage:true});
 await p.click('button:has-text("Back to the list")');await p.waitForTimeout(500);
 ok(await p.locator('#done').isVisible(),'Back to the list returns to the people who need help');
 await junk('helper done page');
 await p.screenshot({path:`a2_${MODE}_${VP}_done.png`,fullPage:true});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);ok(!ov,'no horizontal overflow');
 ok(errs.length===0,'no console/page errors '+errs.join(' | ').slice(0,300));
 console.log(fails.length?`FAILED ${fails.length}: ${fails.join(' ;; ')}`:'ALL OK');
 await b.close();
})().catch(e=>{console.error('CRASH',e.message);process.exit(1)});
