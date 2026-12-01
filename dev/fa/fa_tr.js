(function(){
const D=__DICT__;
const DL={};for(const k in D)DL[k.toLowerCase()]=D[k];
const FD='۰۱۲۳۴۵۶۷۸۹';
const dg=s=>s.replace(/(\d)–(\d)/g,'$1 تا $2').replace(/\d/g,d=>FD[d]);
const T='(\\d+ min(?: \\d+ s)?|\\d+ s)';
const tm=s=>s.replace(/(\d+) min (\d+) s\b/g,'$1 دقیقه و $2 ثانیه').replace(/(\d+(?:–\d+)?) min\b/g,'$1 دقیقه').replace(/(\d+(?:–\d+)?) ?s\b/g,'$1 ثانیه').replace(/(\d+(?:–\d+)?) reps\b/g,'$1 تکرار');
const isT=s=>new RegExp('^'+T+'$').test(s);
const LVN={Start:'شروع',Beginner:'مبتدی',Intermediate:'متوسط',Advanced:'پیشرفته',Gym:'باشگاه'};
const lv=s=>LVN[s]||t(s);
const miss=window.__faMiss=new Set();
const R=[
 [/^Next: (.+) ›$/,m=>`بعدی: ${t(m[1])} ›`],
 [/^‹ Back: (.+)$/,m=>`‹ قبلی: ${t(m[1])}`],
 [/^‹ (.+)$/,m=>`‹ ${t(m[1])}`],
 [/^(.+) ›$/,m=>`${t(m[1])} ›`],
 [/^Day (\d+)$/,m=>`روز ${m[1]}`],
 [/^Day (\d+) of (\d+)$/,m=>`روز ${m[1]} از ${m[2]}`],
 [/^Week (\d+)$/,m=>`هفته‌ی ${m[1]}`],
 [/^(?:round|Round) (\d+)$/,m=>`دور ${m[1]}`],
 [/^Round (\d+) of (\d+)$/,m=>`دور ${m[1]} از ${m[2]}`],
 [/^Move (\d+) of (\d+)$/,m=>`حرکت ${m[1]} از ${m[2]}`],
 [/^Step (\d+) of (\d+)$/,m=>`مرحله‌ی ${m[1]} از ${m[2]}`],
 [/^Step (\d+) of (\d+) · ([\d:]+) left of ([\d:]+)$/,m=>`مرحله‌ی ${m[1]} از ${m[2]} · ${m[3]} مانده از ${m[4]}`],
 [/^(\w+) level$/,m=>`سطح ${lv(m[1])}`],
 [/^(\w+) day (\d+)$/,m=>`${lv(m[1])} · روز ${m[2]}`],
 [/^Log (\w+) day (\d+)$/,m=>`ثبت ${lv(m[1])} · روز ${m[2]}`],
 [/^All (\d+) moves in order\. Tap any one for the big picture, then use$/,m=>`همه‌ی ${m[1]} حرکت به ترتیب. روی هر کدام بزنید تا بزرگ ببینید، بعد با دکمه‌ی`],
 [/^to go through the rest\.$/,()=>`بقیه را ببینید.`],
 [/^(\d+) of (\d+) days done\. Each row shows that day’s moves; tap a day to open it\.$/,m=>`${m[1]} از ${m[2]} روز انجام شده. هر ردیف حرکات آن روز را نشان می‌دهد؛ برای باز کردن روی روز بزنید.`],
 [/^(\d+) of (\d+) days$/,m=>`${m[1]} از ${m[2]} روز`],
 [/^(\d+) moves\. Red shows the main muscles, orange the helpers\.$/,m=>`${m[1]} حرکت. قرمز عضلات اصلی و نارنجی عضلات کمکی را نشان می‌دهد.`],
 [/^(\d+) moves?$/,m=>`${m[1]} حرکت`],
 [/^(\d+) rounds?$/,m=>`${m[1]} دور`],
 [/^(\d+) sessions? logged$/,m=>`${m[1]} جلسه ثبت شده`],
 [/^sessions, (\d+) min total$/,m=>`جلسه، در مجموع ${m[1]} دقیقه`],
 [/^(\w+) pace$/,m=>`سرعت ${t(m[1])}`],
 [new RegExp('^each move '+T+' work \\+ '+T+' rest at (\\w+) pace$'),m=>`هر حرکت ${tm(m[1])} کار + ${tm(m[2])} استراحت با سرعت ${t(m[3])}`],
 [new RegExp('^Main set, (\\d+) rounds(?: \\('+T+' rest between rounds\\))? at (\\w+) pace:$'),m=>`تمرین اصلی، ${m[1]} دور${m[2]?` (${tm(m[2])} استراحت بین دورها)`:''} با سرعت ${t(m[3])}:`],
 [new RegExp('^'+T+' of moves, plus cardio: (.+)$'),m=>`${tm(m[1])} حرکت، به‌علاوه‌ی کاردیو: ${t(m[2])}`],
 [new RegExp('^'+T+' of gentle moves$'),m=>`${tm(m[1])} حرکات ملایم`],
 [/^About (.+), at your own pace — fewer is fine\.$/,m=>`حدود ${t(m[1])}، با سرعت خودتان — کمتر هم اشکالی ندارد.`],
 [/^Total (.+?)( \+ cardio)?$/,m=>`مجموع ${t(m[1])}${m[2]?' + کاردیو':''}`],
 [new RegExp('^'+T+' each side$'),m=>`هر طرف ${tm(m[1])}`],
 [new RegExp('^Hold '+T+'$'),m=>`${tm(m[1])} نگه دارید`],
 [new RegExp('^'+T+' brisk$'),m=>`${tm(m[1])} تند`],
 [new RegExp('^main '+T+'$'),m=>`اصلی ${tm(m[1])}`],
 [/^Your weekly target at (\w+):$/,m=>`هدف هفتگی شما در سطح ${lv(m[1])}:`],
 [/^· App version ([\d.]+)$/,m=>`· نسخه‌ی برنامه ${m[1].replace('.','٫')}`],
 [/^Log (.+)$/,m=>`ثبت ${t(m[1])}`],
 [/^Ready for (\w+)\?$/,m=>`آماده‌ی سطح ${lv(m[1])} هستید؟`],
 [/^Move up to (\w+)$/,m=>`رفتن به سطح ${lv(m[1])}`],
 [/^Switch to (\w+)$/,m=>`تغییر به ${lv(m[1])}`],
 [/^Switched to (\w+)$/,m=>`به سطح ${lv(m[1])} رفتید`],
 [/^Welcome to (\w+)!$/,m=>`به سطح ${lv(m[1])} خوش آمدید!`],
 [/^Repeat (\w+) \(round (\d+)\)$/,m=>`تکرار ${lv(m[1])} (دور ${m[2]})`],
 [/^You finished (\w+), round (\d+)!$/,m=>`${lv(m[1])}، دور ${m[2]} را تمام کردید!`],
 [/^You've finished (\w+)\. Repeat it or move up\?$/,m=>`${lv(m[1])} را تمام کردید. تکرارش می‌کنید یا بالا می‌روید؟`],
 [/^Repeat (\w+) to get stronger at this level — a great choice if it still feels like a good challenge — or move up when you feel ready\. Your history is kept either way\.$/,m=>`${lv(m[1])} را تکرار کنید تا در همین سطح قوی‌تر شوید — اگر هنوز برایتان چالش خوبی است انتخاب عالی است — یا هر وقت آماده بودید بالا بروید. تاریخچه‌تان در هر حال حفظ می‌شود.`],
 [/^(\w+), round (\d+) — let's go!$/,m=>`${lv(m[1])}، دور ${m[2]} — شروع کنیم!`],
 [/^Tip: the checklist on the Program tab helps you decide if you're ready for (\w+)\.$/,m=>`نکته: فهرست بخش «برنامه» کمک می‌کند تصمیم بگیرید آماده‌ی سطح ${lv(m[1])} هستید یا نه.`],
 [/^Streak (\d+) days? ✓$/,m=>`زنجیره ${m[1]} روز ✓`],
 [/^Streak (\d+) days?\. Open progress$/,m=>`زنجیره ${m[1]} روز. باز کردن پیشرفت`],
 [/^Keep your (\d+)-day streak ›$/,m=>`ادامه‌ی زنجیره‌ی ${m[1]} روزه ›`],
 [/^(.+) (\d+)\/(\d+) done$/,m=>`${t(m[1])} ${m[2]}/${m[3]} انجام شد`],
 [/^(.+) \(from today’s date\)$/,m=>`${t(m[1])} (بر اساس تاریخ امروز)`],
 [/^(Autumn|Spring|Summer|Winter) (activities|cardio|session|tips)$/,m=>`${{activities:'فعالیت‌های',cardio:'کاردیوی',session:'جلسه‌ی',tips:'نکات'}[m[2]]} ${t(m[1])}`],
 [/^All (autumn|spring|summer|winter) ideas$/,m=>`همه‌ی ایده‌های ${t(m[1])}`],
 [/^(Day 1|Day 30) check-in: count chair squats and wall push-ups in 30 seconds each, time a knee plank, and measure your waist\. Add them on the$/,m=>`ارزیابی ${m[1]=='Day 1'?'روز ۱':'روز ۳۰'}: تعداد اسکات با صندلی و شنا روی دیوار را هر کدام در ۳۰ ثانیه بشمارید، زمان پلانک زانو را بگیرید و دور کمرتان را اندازه بگیرید. آن‌ها را در بخش`],
 [/^tab\.$/,()=>`ثبت کنید.`],
 [/^(\d{4})-(\d{2})-(\d{2})(: .+)?$/,m=>{let d;try{d=new Date(+m[1],m[2]-1,+m[3]).toLocaleDateString('fa-IR',{day:'numeric',month:'long',year:'numeric'})}catch(e){d=m[0]}return d+(m[4]?': '+t(m[4].slice(2)):'')}],
 [/^(\d+) × \((.+)\)\.?$/,m=>`${m[1]} × (${t(m[2])})`],
 [new RegExp('^(.+?) \\('+T+'\\)$'),m=>`${t(m[1])} (${tm(m[2])})`],
 [new RegExp('^(.+?) '+T+'$'),m=>{const a=t1(m[1]);return a==null?null:`${a} ${tm(m[2])}`}],
];
const SEP=[[' · ',' · '],[' — ',' — '],[/(?<=[.!?]) (?=[A-Z])/,' '],[': ',': '],['; ','؛ '],[', ','، ']];
function t1(s){
 if(s==null)return s;
 if(D[s]!=null)return D[s];
 const lo=DL[s.toLowerCase()];if(lo!=null)return lo;
 if(!/[A-Za-z]/.test(s))return s;
 if(isT(s))return tm(s);
 for(const [re,f] of R){const m=s.match(re);if(m){const r=f(m);if(r!=null)return r}}
 if(/[.!:]$/.test(s)&&s.length>1){const r=t1(s.slice(0,-1));if(r!=null)return r+s.slice(-1)}
 if(/^· /.test(s)){const r=t1(s.slice(2));if(r!=null)return '· '+r}
 for(const [sp,j] of SEP){const p=s.split(sp);if(p.length>1&&p.every(x=>x.length)){const q=p.map(t1);if(q.every(x=>x!=null))return q.join(j)}}
 return null;
}
function t(s){
 const r=t1(s);if(r!=null)return r;
 // partial: translate segments that we can, keep the rest
 for(const [sp,j] of SEP){const p=s.split(sp);if(p.length>1&&p.every(x=>x.length))return p.map(t).join(j)}
 miss.add(s);
 return tm(s);
}
function tr(s){
 if(!s||!/[A-Za-z]/.test(s)){return s&&/\d/.test(s)?dg(s):s}
 const m=s.match(/^(\s*)([\s\S]*?)(\s*)$/);
 if(!m[2])return s;
 let core=m[2];
 // Persian text with English runs inside (e.g. template already translated)
 if(/[؀-ۿ]/.test(core))core=tm(core).replace(/[A-Za-z][A-Za-z0-9’'&+\-\/ ]*[A-Za-z0-9]|[A-Za-z]/g,w=>w=='Claude'?w:t(w));
 else core=t(core);
 return m[1]+dg(core).replace(/[‹›]/g,c=>c=='‹'?'→':'←')+m[3];
}
window.faTr=tr;
const SKIP=/^(SCRIPT|STYLE|TEXTAREA|INPUT|CODE)$/;
function okNode(n){let p=n.parentElement;if(!p)return false;if(p.closest('script,style,textarea,[data-notr]'))return false;const sv=p.closest('svg');if(sv&&!p.closest('text,title'))return false;return true}
function doText(n){if(!okNode(n))return;const v=n.nodeValue,r=tr(v);if(r!==v)n.nodeValue=r}
const AT=['aria-label','title','placeholder'];
function doEl(e){for(const a of AT){const v=e.getAttribute&&e.getAttribute(a);if(v){const r=tr(v);if(r!==v)e.setAttribute(a,r)}}}
function walk(root){
 if(root.nodeType==3){doText(root);return}
 if(root.nodeType!=1||SKIP.test(root.nodeName))return;
 doEl(root);
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT);let n;
 while(n=w.nextNode()){if(n.nodeType==3)doText(n);else doEl(n)}
}
function start(){
 walk(document.body);
 if(document.title)document.title=tr(document.title);
 new MutationObserver(ms=>{for(const m of ms){
  if(m.type=='childList')m.addedNodes.forEach(walk);
  else if(m.type=='characterData')doText(m.target);
  else if(m.type=='attributes')doEl(m.target);
 }}).observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:AT});
}
if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
})();
