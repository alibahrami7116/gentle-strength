"""Build Gentle Strength from dev/app.html.

  python3 dev/build.py <cache-version> [--src dev/app.html] [--out <folder>]

Writes index.html + sw.js (English PWA) and fa/index.html + fa/manifest.webmanifest
(Persian) into the output folder (default: the repo root). Bump the cache version
on every release so phones pick up the new files.
"""
import json, re, os, sys, argparse
DEV = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(DEV)
ap = argparse.ArgumentParser(); ap.add_argument('ver'); ap.add_argument('--src', default=DEV + '/app.html'); ap.add_argument('--out', default=ROOT)
A = ap.parse_args(); VER, SRC, OUT = A.ver, A.src, os.path.abspath(A.out)

# ======== English PWA ========
s=open(SRC).read()
head_add='''<meta name="theme-color" content="#1b4bcc">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Gentle Strength">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
'''
s=s.replace('<title>Gentle Strength</title>','<title>Gentle Strength</title>\n'+head_add,1)
a='applyTheme();route();requestAnimationFrame(tick);initDb();'
assert s.count(a)==1
s=s.replace(a,"applyTheme();route();requestAnimationFrame(tick);if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').then(r=>r.update()).catch(()=>{});")
s=s.replace("syncMsg='Saved on this device.'","syncMsg='Saved on this phone.'")
a2='<h2 id="thT">Look and feel</h2><button class="btn sm" data-a="thclose">Close</button></div>'
assert s.count(a2)==1
s=s.replace(a2,a2+'<div class="langrow"><a class="btn sm lang" href="fa/" lang="fa" dir="rtl">فارسی — نسخه‌ی فارسی</a></div>')
a3='<span class="ver">'
assert s.count(a3)==1
s=s.replace(a3,'<a class="lang" href="fa/" lang="fa">فارسی</a> '+a3)
s=s.replace('</style>','.langrow{margin:4px 0 14px}.lang{text-decoration:none}a.btn.lang{display:inline-flex;align-items:center}\n</style>',1)
assert 'light-dark' not in s
os.makedirs(OUT,exist_ok=True)
open(OUT+'/index.html','w').write(s)
w=open(DEV+'/sw.template.js').read();w=re.sub(r"gentle-strength-v\d+","gentle-strength-v"+VER,w);open(OUT+'/sw.js','w').write(w)
print('built English, cache v'+VER)

# ======== Persian (fa) ========
P = OUT
s = open(P + '/index.html').read()

# ---------- dictionary ----------
D = json.load(open(DEV+'/fa/dict_base.json')) if os.path.exists(DEV+'/fa/dict_base.json') else {}
for f in [DEV+'/fa/dict_extra.txt']:
    for l in open(f):
        l = l.rstrip('\n')
        if '|' in l:
            k, v = l.split('|', 1); D[k] = v

def rep(a, b, cnt=1):
    global s
    n = s.count(a)
    assert n >= 1 if cnt == 0 else n == cnt, (a[:60], n)
    s = s.replace(a, b)

# ---------- page shell ----------
rep('<html lang="en">', '<html lang="fa" dir="rtl">')
rep('href="icon-192.png"', 'href="../icon-192.png"')
rep('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"')
rep("register('sw.js')", "register('../sw.js')")
s = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Barlow[^"]*" rel="stylesheet"[^>]*>',
           '<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap" rel="stylesheet" data-font="vazir">\n<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&display=swap" rel="stylesheet">', s)
assert 'data-font="vazir"' in s
rep(":root{--fb:Barlow,system-ui,sans-serif;--fh:'Barlow Condensed',Barlow,sans-serif}", ":root{--fb:Vazirmatn,Tahoma,sans-serif;--fh:Vazirmatn,Tahoma,sans-serif}")

# language link: English
rep('<div class="langrow"><a class="btn sm lang" href="fa/" lang="fa" dir="rtl">فارسی — نسخه‌ی فارسی</a></div>',
    '<div class="langrow"><a class="btn sm lang" href="../" lang="en" dir="ltr" data-notr>English version</a></div>')
rep('<a class="lang" href="fa/" lang="fa">فارسی</a> ', '<a class="lang" href="../" lang="en" data-notr>English</a> ')

# ---------- values that code reads back ----------
for o in ['Strength', 'Cardio', 'Mobility', 'Walk', 'Easy jog', 'Bike', 'Hike', 'Swim', 'Rower',
          'Stair climbing', 'Jump rope', 'Boxing', 'Skiing', 'Other']:
    rep('<option>%s</option>' % o, '<option value="%s">%s</option>' % (o, o))
rep("`<option${S.set.goal==n?' selected':''}>${n}</option>`", "`<option value=\"${n}\"${S.set.goal==n?' selected':''}>${n}</option>`")

# ---------- Persian recipe templates (tokens kept) ----------
i = s.index('REC={'); j = s.index('};', i) + 2
REC = {
 'stairClimb': 'دستگاه پله‌ی باشگاه یا پله‌ی واقعی: {w600} یکنواخت، یا ۶ × ({w60} سخت‌تر + {r60} آرام).',
 'shadowBox': '۳ تا ۵ دور {w120} با {r60} استراحت.',
 'jumpRope': '۱۰ × ({w30} پرش + {r30} استراحت).',
 'swim': '{w300} آرام، ۶ × (۱ طول یکنواخت + {r30} استراحت)، {w300} آرام.',
 'hike': '۴۵ تا ۹۰ دقیقه در مسیرهای آسان؛ کوتاه‌تر شروع کنید.',
 'nordicWalk': '۳۰ تا ۴۵ دقیقه پیاده‌روی تند با باتوم.',
 'xcSki': '۳۰ تا ۶۰ دقیقه در مسیرهای صاف و آماده.',
 'stationaryBike': '{w300} آرام، ۶ × ({w60} سخت‌تر + {r120} آرام)، {w300} آرام.',
 'rower': 'باشگاه: {w300} آرام، بعد ۶ × ({w60} سخت‌تر + {r60} آرام)، {w300} آرام.',
 'treadmill': 'باشگاه: پیاده‌روی تند با کمی شیب به‌جای سرعت بیشتر.',
 'walk': '{w180} آهسته، بعد تند، بعد {w180} آهسته برای پایان.',
 'bike': 'دنده‌ی سبک، رکاب نرم، مسیر صاف یا دوچرخه‌ی ثابت.',
 'jog': 'متوسط: {w300} پیاده‌روی، بعد ۶ × ({w60} دویدن آرام + {r120} پیاده‌روی)، {w300} پیاده‌روی. پیشرفته: ۶ × ({w120} دویدن + {r120} پیاده‌روی).',
}
old = s[i:j]
for k in re.findall(r"(\w+):'", old):
    assert k in REC, k
s = s[:i] + 'REC={' + ','.join("%s:%s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in REC.items()) + '};' + s[j:]

# ---------- composite paragraph ----------
rep("${C.c}${C.l?`, plus one longer day: ${C.l}`:''}. This week: <b>${cm} min</b> logged.",
    "${faTr(C.c)}${C.l?`، به‌علاوه‌ی یک روز طولانی‌تر: ${faTr(C.l)}`:''}. این هفته: <b>${cm} دقیقه</b> ثبت شده.")
rep("syncMsg='Saved on this phone.'", "syncMsg='روی این گوشی ذخیره شد.'")

# ---------- RTL / font CSS ----------
css = '''
[dir=rtl] *{letter-spacing:0!important}
[dir=rtl] th,[dir=rtl] td{text-align:right}
[dir=rtl] ul{padding-right:1.2em;padding-left:0}
[dir=rtl] ol{list-style-type:persian}
[dir=rtl] .brand b{font:700 28px/1.1 'Barlow Condensed',Barlow,sans-serif;direction:ltr;unicode-bidi:isolate}
[dir=rtl] .brand span{margin-left:0;margin-right:12px;font-size:20px;font-weight:600;white-space:nowrap}
[dir=rtl] .brand b{white-space:nowrap}
[dir=rtl] .hs{flex-wrap:nowrap;gap:6px}
[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3{line-height:1.4}
[dir=rtl] .thc,[dir=rtl] .fnc{text-align:right}
@media(max-width:430px){[dir=rtl] .brand{display:flex;flex-direction:column;align-items:flex-start}[dir=rtl] .brand span{margin:2px 0 0;font-size:17px}[dir=rtl] .brand b{font-size:26px;white-space:normal}[dir=rtl] .hs .btn{padding:0 12px;font-size:14px;white-space:nowrap}[dir=rtl] .brand{min-width:0;flex:1 1 auto}}
'''
rep('</style>', css + '</style>')

# ---------- translator (before the app script) ----------
js = open(DEV+'/fa/fa_tr.js').read().replace('__DICT__', json.dumps(D, ensure_ascii=False))
k = s.index('<script')
s = s[:k] + '<script>' + js + '</script>\n' + s[k:]

os.makedirs(P + '/fa', exist_ok=True)
open(P + '/fa/index.html', 'w').write(s)

m = json.load(open(ROOT + '/manifest.webmanifest'))
m.update( lang='fa', dir='rtl',
         description='کالیستنیکس از اولین شنا تا بالانس دست: سطح‌ها، حرکات متحرک، کاردیو و پیشرفت.')
m['icons'] = [dict(x, src='../' + x['src']) for x in m['icons']]
json.dump(m, open(P + '/fa/manifest.webmanifest', 'w'), ensure_ascii=False, indent=2)
print('fa built', len(s), 'dict', len(D))
