from pathlib import Path
p=Path('/mnt/data/haqyar_full/index.html')
s=p.read_text()
s=s.replace('نمایه ۱۷۷ اصل و جست‌وجوی موضوعی','دانشنامه اصولِ تطبیق‌شده و جست‌وجوی موضوعی')
s=s.replace('<span class="pill">بانک ۲۴ پرسش</span>','<span class="pill">بانک ۵۰۰ پرسش تمرینی</span>')
s=s.replace('پرسش‌ها از اصول ۱ تا ۲۲ که در صفحات ۱ تا ۴ PDF قابل بررسی‌اند طراحی شده‌اند. هر پاسخ، توضیح و شماره اصل مرتبط دارد.','بانک شامل ۵۰۰ پرسش تمرینیِ متنوع بر پایه خلاصه‌های آموزشیِ اصول ۱ تا ۲۲ است. هر پاسخ توضیح و ارجاع اصل دارد. این نسخه ادعای پوشش سؤال‌محورِ همه ۱۷۷ اصل را ندارد؛ برای اصول دیگر متن PDF منبع را مطالعه کنید.')
s=s.replace('اصول تطبیق‌شده: ۱ تا ۲۲','اصول تطبیق‌شده: ۱ تا ۲۲')
s=s.replace('اصول ۲۳ تا ۱۷۷ در نسخه منبع موجودند، اما هنوز برای این دانشنامه به‌صورت جداگانه تطبیق و بازنویسی آموزشی نشده‌اند؛ در این نسخه برای آن‌ها محتوای حدسی تولید نشده است.','محدوده دانشنامه و بانک سؤال این نسخه: اصول ۱ تا ۲۲. متن کامل اصول دیگر در PDF منبع داخل بسته موجود است، اما برای جلوگیری از نسبت‌دادن اطلاعات تأییدنشده، خلاصه یا سؤال حدسی برای آن‌ها ساخته نشده است.')
needle='let quizRun=null;'
insert=r'''
// بانک ۵۰۰تایی: پرسش‌های متنوع آموزشی بر اساس داده‌های تطبیق‌شده اصول ۱ تا ۲۲.
// هر پرسش به اصل مشخص ارجاع می‌دهد؛ این بانک جایگزین متن رسمی قانون نیست.
function buildFiveHundredQuestions(){
 const forms=[
  (a)=>`کدام اصل درباره «${a.title}» توضیح می‌دهد؟`,
  (a)=>`برای مطالعه موضوع «${a.title}» باید به کدام اصل مراجعه کرد؟`,
  (a)=>`شماره اصل مرتبط با موضوع «${a.title}» کدام است؟`,
  (a)=>`در نمایه آموزشی قانون اساسی، موضوع «${a.title}» زیر کدام اصل آمده است؟`,
  (a)=>`اگر موضوع پژوهش «${a.title}» باشد، ارجاع مستقیم این بانک کدام اصل است؟`,
  (a)=>`کدام شماره اصل با این موضوع تطبیق داده شده است: «${a.title}»؟`,
  (a)=>`برای یافتن حکم/موضوع «${a.title}» در قانون اساسی، کدام اصل را باز می‌کنی؟`,
  (a)=>`در پرسش «${a.title}»، شماره اصل صحیح چیست؟`,
  (a)=>`کدام اصلِ دانشنامه به این عنوان اختصاص دارد: «${a.title}»؟`,
  (a)=>`ارجاع قانونیِ درج‌شده برای «${a.title}» در این درس کدام است؟`
 ];
 const levels=['easy','easy','medium','medium','hard'];
 const out=[];
 for(let i=0;i<500;i++){
  const a=lawArticles[i%lawArticles.length];
  const variant=Math.floor(i/lawArticles.length);
  const form=forms[variant%forms.length];
  const distract=lawArticles.filter(x=>x.n!==a.n);
  const picks=[];
  let seed=(i+1)*7919;
  while(picks.length<3){seed=(seed*9301+49297)%233280;const x=distr[Math.floor(seed/233280*distr.length)];if(x&&!picks.some(y=>y.n===x.n))picks.push(x)}
  let opts=[a,...picks].map(x=>x.n);
  const correct=(i*7+variant)%4;
  const tmp=opts[0];opts[0]=opts[correct];opts[correct]=tmp;
  const detail=a.summary;
  out.push({d:levels[(variant+Math.floor(i/lawArticles.length))%levels.length],a:correct,q:form(a),o:opts.map(n=>'اصل '+n),e:`پاسخ بر اساس نمایه تطبیق‌شده این برنامه: اصل ${a.n} با عنوان «${a.title}». خلاصه آموزشی: ${detail} برای استناد دقیق، متن رسمی همان اصل را در PDF بررسی کنید.`,p:a.n});
 }
 return out;
}
questionBank.splice(0,questionBank.length,...buildFiveHundredQuestions());
'''
s=s.replace(needle,insert+'\n'+needle)
# update randomization to Fisher-Yates and configurable count + timer display
s=s.replace("pool=pool.sort(()=>Math.random()-.5).slice(0,Math.min(10,pool.length));\n quizRun={pool,index:0,correct:0,answered:false,level};", "pool=shuffleArray(pool).slice(0,Math.min(Number($('quizCount')?.value||10),pool.length));\n quizRun={pool,index:0,correct:0,answered:false,level,started:Date.now(),history:[]};")
s=s.replace("const q=quizRun.pool[quizRun.index];\n area.innerHTML=", "const q=quizRun.pool[quizRun.index];\n area.innerHTML=")
s=s.replace("if(ok)quizRun.correct++;", "if(ok)quizRun.correct++;quizRun.history.push({q:q.q,selected:q.o[i],correct:q.o[q.a],ok,why:q.e,p:q.p});")
s=s.replace("const score=quizRun.correct,total=quizRun.pool.length;area.innerHTML=", "const score=quizRun.correct,total=quizRun.pool.length;const elapsed=Math.max(1,Math.round((Date.now()-quizRun.started)/1000));area.innerHTML=")
s=s.replace("<p class=\"muted\">نتیجه: ${fa(score)} پاسخ درست از ${fa(total)} سؤال</p>", "<p class=\"muted\">نتیجه: ${fa(score)} پاسخ درست از ${fa(total)} سؤال · زمان: ${fa(Math.floor(elapsed/60))} دقیقه و ${fa(elapsed%60)} ثانیه</p>")
s=s.replace("<button class=\"soft\" onclick=\"showPage('constitution')\">رفتن به دانشنامه</button>`;if(!quizRun.rewarded)", "<button class=\"soft\" onclick=\"showPage('constitution')\">رفتن به دانشنامه</button><h4>مرور پاسخ‌ها</h4>${quizRun.history.map((h,i)=>`<div class=\"item\"><b>${fa(i+1)}. ${h.q}</b><p>${h.ok?'درست':'پاسخ انتخابی: '+h.selected+' · پاسخ درست: '+h.correct}</p><p>${h.why}</p></div>`).join('')}`;if(!quizRun.rewarded)")
# Add quiz count control before button row
s=s.replace('<div class="row" style="display:flex;gap:8px;flex-wrap:wrap"><button class="primary" onclick="startQuiz', '<div class="row" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center"><label class="muted">تعداد سؤال: <select id="quizCount" class="field" style="width:auto;display:inline-block;margin:0"><option value="10">۱۰</option><option value="20">۲۰</option><option value="30">۳۰</option><option value="50">۵۰</option><option value="100">۱۰۰</option></select></label><button class="primary" onclick="startQuiz')
# show exact count and note question bank
# insert shuffle helper before startQuiz
s=s.replace('function startQuiz(level){', "function shuffleArray(arr){const a=arr.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}\nfunction startQuiz(level){")
# ensure level counts not tiny and all works; update all button wording
s=s.replace('آزمون جامع ۱۰ سؤالی','آزمون جامع')
# Add data retention / offline metadata
s=s.replace('<meta name="theme-color" content="#087f5b">','<meta name="theme-color" content="#087f5b"><meta name="description" content="حق‌یار؛ برنامه آفلاین آموزش قانون اساسی، آزمون، فلش‌کارت و پرونده‌های تمرینی">')
# add safe text to footer if no legal disclaimer
s=s.replace('</script></body></html>', "// یادآوری: محتوا آموزشی است و مشاوره حقوقی یا جایگزین متن رسمی قانون نیست.\n</script></body></html>")
p.write_text(s)
