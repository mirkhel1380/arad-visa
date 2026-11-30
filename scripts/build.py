from pathlib import Path
from html import escape as e
import sys,json,re,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from content import PAGES,DESTINATIONS,SOURCES,SERVICES,TYPES,BLOG,DATE
ROOT=Path(__file__).resolve().parents[1];DOCS=ROOT/'docs';BASE='https://mirkhel1380.github.io/arad-visa/'
ASSET_VERSION=hashlib.sha256(((DOCS/'styles.css').read_text()+(DOCS/'app.js').read_text()+json.dumps({k:d['name'] for k,d in DESTINATIONS.items()},ensure_ascii=False)).encode()).hexdigest()[:12]
WA='https://wa.me/989124775761'
def icon(name):
 paths={
 'chat':'<path d="M21 11a8 8 0 0 1-8 8H7l-4 3v-7a8 8 0 1 1 18-4Z"/>',
 'file':'<path d="M14 2H5v20h14V7zM14 2v6h5M8 12h8M8 16h8"/>',
 'list':'<rect x="4" y="4" width="16" height="18" rx="2"/><path d="M9 2h6v5H9zM8 11h8M8 15h8M8 19h5"/>',
 'calendar':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 2v6M17 2v6M3 11h18M7 15h3M14 15h3"/>',
 'plane':'<path d="m22 2-7 20-4-9L2 9zM11 13 22 2"/>',
 'search':'<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16 16 6 6"/>',
 'check':'<path d="m5 12 4 4L20 5"/>',
 'folder':'<path d="M3 6h6l2 3h10l-2 12H3zM3 9V4h7l2 2h7v3"/>',
 'shield':'<path d="m12 2 8 4v7c0 5-8 9-8 9s-8-4-8-9V6zM8 12l3 3 5-6"/>',
 'phone':'<path d="M4 3h4l2 5-3 2c2 4 3 5 7 7l2-3 5 2v4c-9 4-22-9-17-17Z"/>',
 }
 return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths.get(name,paths['file'])+'</svg>'
def brand(pre):
 return f'<a class="brand" href="{pre}" aria-label="صفحه اصلی آراد ویزا"><img src="{pre}assets/brand-mark.svg" width="53" height="53" alt=""><span><strong>آراد ویزا</strong><small lang="en" dir="ltr">ARAD VISA</small></span></a>'
def header(pre,slug=''):
 return f'''<div class="topbar"><div class="container"><span>{icon('plane')} راهنمای روشن برای قدم بعدی سفر</span><a href="https://aradgasht.com/">خرید بلیط از آرادگشت</a></div></div>
<header class="site-header" data-header><div class="container navigation">{brand(pre)}<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">منو<span class="menu-lines" aria-hidden="true"></span></button><nav class="main-nav" id="main-nav" aria-label="ناوبری اصلی">
<a href="{pre}"{' aria-current="page"' if not slug else ''}>صفحه اصلی</a><details name="nav"><summary>راهنمای ویزا</summary><div class="nav-panel"><a href="{pre}destinations/">همه مقصدها</a><a href="{pre}visa-types/">انواع ویزا</a>{''.join(f'<a href="{pre}destinations/{k}/">{d["name"]}</a>' for k,d in DESTINATIONS.items())}</div></details><details name="nav"><summary>خدمات</summary><div class="nav-panel"><a href="{pre}services/">خدمات و راهنماها</a>{''.join(f'<a href="{pre}services/{k}/">{t}</a>' for k,t,_,_ in SERVICES)}</div></details><a href="{pre}blog/">مقالات</a><a href="{pre}about/">درباره ما</a><a href="{pre}contact/">تماس با ما</a></nav><a class="button navy nav-cta" href="{pre}contact/#consultation">درخواست راهنمایی</a></div></header>'''
def footer(pre):
 groups=[('خدمات',[(t,'services/'+k+'/') for k,t,_,_ in SERVICES]),('راهنماها',[('مقصدهای سفر','destinations/'),('انواع ویزا','visa-types/'),('مقالات و نکات سفر','blog/'),('منابع و روش بررسی','sources/')]),('درباره آراد ویزا',[('درباره ما','about/'),('تماس با ما','contact/'),('پرسش‌های متداول','faq/'),('نقشه سایت','site-map/')]),('ارتباط با ما',[('درخواست راهنمایی','contact/#consultation'),('خرید بلیط از آرادگشت','https://aradgasht.com/'),('تماس با آرادگشت','tel:+982144501234')])]
 cols=''.join('<div class="footer-group"><h2>'+title+'</h2><nav aria-label="'+title+'">'+''.join('<a href="'+(href if href.startswith(('https:','tel:')) else pre+href)+'">'+txt+'</a>' for txt,href in links)+'</nav></div>' for title,links in groups)
 return f'''<footer class="footer"><div class="container footer-grid"><div class="footer-brand">{brand(pre)}<p>راهنمای سفر و ویزا برای متقاضیان ایرانی؛ از شناخت مسیر تا نظم‌دادن به مدارک و برنامه سفر.</p><a class="footer-domain" dir="ltr" href="https://aradgasht.com/">aradgasht.com</a></div>{cols}</div><div class="container footer-bottom"><div><a href="{pre}privacy/">حریم خصوصی</a><a href="{pre}terms/">شرایط استفاده</a></div><p>تصمیم نهایی صدور ویزا با مرجع مربوطه است.</p></div></footer>'''
def image(pre,key,alt,cls='',loading='lazy'):
 return f'<img src="{pre}assets/{key}.webp" alt="{alt}" class="{cls}" loading="{loading}" decoding="async" width="1200" height="800">'
def destcards(pre):
 return '<div class="destination-grid">'+''.join(f'<a class="destination-card" href="{pre}destinations/{k}/">{image(pre,d["image"],"نمایی از "+d["name"])}<span><h3>{d["name"]}</h3><p>مطالعه راهنمای سفر و ویزا</p></span></a>' for k,d in DESTINATIONS.items())+'</div>'
def servicecards(pre):
 return '<div class="service-grid">'+''.join(f'<article class="service-card"><span class="icon">{icon(ic)}</span><h3><a href="{pre}services/{k}/">{title}</a></h3><p>{intro}</p><a class="text-link" href="{pre}services/{k}/">مطالعه جزئیات</a></article>' for (k,title,intro,_),ic in zip(SERVICES,['chat','list','file','calendar']))+'</div>'
def typecards(pre):
 return '<div class="type-grid">'+''.join(f'<a class="type-card" href="{pre}visa-types/{k}/"><h3>{t}</h3><p>{intro}</p><span>مطالعه راهنما</span></a>' for k,t,intro in TYPES)+'</div>'
def blogcards(pre,limit=None):
 photos=['london','toronto','paris','china','dubai','india','paris','london']
 return '<div class="blog-grid">'+''.join(f'<article class="blog-card"><a href="{pre}blog/{slug}/" tabindex="-1" aria-hidden="true">{image(pre,ph,"نمای سفر؛ تصویر تزئینی مقاله")}</a><div><h3><a href="{pre}blog/{slug}/">{title}</a></h3><p>{intro}</p><a class="text-link" href="{pre}blog/{slug}/" aria-label="مطالعه {title}">مطالعه مقاله</a></div></article>' for (slug,title,intro,_),ph in list(zip(BLOG,photos))[:limit])+'</div>'
def contactform():
 return f'''<form class="contact-form" id="consultation" data-contact><h2>درخواست راهنمایی</h2><p>موضوع سفر را بنویسید؛ متن پیام پیش از ادامه در واتساپ نمایش داده می‌شود.</p><div><label for="contact-name">نام شما <span aria-hidden="true">*</span></label><input id="contact-name" name="name" autocomplete="given-name" maxlength="70" required></div><div><label for="contact-way">راه تماس دلخواه <small>(اختیاری)</small></label><input id="contact-way" name="contact" maxlength="90" placeholder="شماره تماس یا ایمیل"></div><div><label for="contact-topic">موضوع راهنمایی <span aria-hidden="true">*</span></label><select id="contact-topic" name="topic" required><option value="">انتخاب موضوع</option><option>انتخاب مقصد و نوع ویزا</option><option>مدارک و فرم‌ها</option><option>مراحل درخواست</option><option>هزینه و برنامه سفر</option><option>پرسش دیگر</option></select></div><div><label for="contact-note">مقصد و پرسش اصلی <small>(اختیاری)</small></label><textarea id="contact-note" name="note" maxlength="450" rows="3" placeholder="مقصد، تاریخ احتمالی و خلاصه پرسش؛ بدون اطلاعات حساس"></textarea></div><button class="button navy" type="submit">آماده‌سازی پیام {icon('chat')}</button><p class="form-note">گذرنامه، کد ملی یا اسناد مالی نفرستید. این فرم پرونده ویزا ثبت نمی‌کند. <a href="{ROOT_REL}privacy/">حریم خصوصی</a></p></form>'''
ROOT_REL='./'
def head(title,desc,slug,pre):
 url=BASE+(slug+'/' if slug else '')
 return f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} | آراد ویزا</title><meta name="description" content="{e(desc,quote=True)}"><meta name="theme-color" content="#102c50"><link rel="canonical" href="{url}"><meta property="og:locale" content="fa_IR"><meta property="og:type" content="website"><meta property="og:title" content="{e(title,quote=True)}"><meta property="og:description" content="{e(desc,quote=True)}"><meta property="og:url" content="{url}"><link rel="icon" type="image/svg+xml" href="{pre}assets/brand-mark.svg"><link rel="preload" href="{pre}assets/Vazirmatn.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="{pre}styles.css?v={ASSET_VERSION}"><script src="{pre}destination-data.js?v={ASSET_VERSION}" defer></script><script src="{pre}app.js?v={ASSET_VERSION}" data-arad-app defer></script></head><body><a class="skip-link" href="#main">رفتن به محتوای اصلی</a>'''
def dialog():
 return '<dialog id="action-dialog" aria-labelledby="dialog-title"><div class="dialog-top"><h2 id="dialog-title"></h2><form method="dialog"><button class="close-dialog" aria-label="بستن" type="submit">×</button></form></div><div id="dialog-body"></div></dialog>'
def home():
 global ROOT_REL
 ROOT_REL='./';pre='./'
 intro='مسیر ویزای شما، روشن و قدم‌به‌قدم؛ راهنمای مقصدها، مدارک، انواع ویزا و برنامه سفر برای متقاضیان ایرانی.'
 out=head('راهنمای روشن سفر و ویزا',intro,'',pre)+header(pre)
 out+=f'''<main id="main"><section class="hero"><div class="container hero-grid"><div class="hero-copy"><p class="eyebrow">راهنمای سفر برای متقاضیان ایرانی</p><h1>مسیر ویزای شما، <br>روشن و قدم‌به‌قدم</h1><p>با شناخت مسیر درخواست، مدارک و مراحل هر مقصد، برای سفر خود آگاهانه‌تر برنامه‌ریزی کنید. از انتخاب نوع ویزا تا آماده‌کردن پرسش‌های لازم، قدم بعدی را روشن ببینید.</p><div class="hero-actions"><a class="button" href="#visa-finder">بررسی مسیر ویزا</a><a class="button outline" href="./contact/#consultation">گفتگو و راهنمایی</a></div></div><div class="hero-collage" aria-label="تصاویر مقصدهای سفر">{image(pre,'paris','برج ایفل در پاریس','hero-paris','eager')}{image(pre,'dubai','نمای دبی و برج خلیفه','hero-dubai','eager')}<div class="passport-decoration" aria-hidden="true">{icon('plane')}<span>سفر، با برنامه‌ای روشن</span></div></div></div><div class="container"><form id="visa-finder" class="visa-finder"><div><label for="destination">مقصد سفر</label><select id="destination" name="destination" required><option value="">انتخاب مقصد</option>{''.join(f'<option value="{k}">{d["name"]}</option>' for k,d in DESTINATIONS.items())}</select></div><div><label for="visa-type">نوع سفر</label><select id="visa-type" name="type" required><option value="">انتخاب نوع سفر</option>{''.join(f'<option value="{k}">{t}</option>' for k,t,_ in TYPES)}<option value="unsure">هنوز مطمئن نیستم</option></select></div><div><label for="nationality">تابعیت متقاضی</label><select id="nationality" name="nationality"><option value="iran">ایرانی</option><option value="other">تابعیت دیگر؛ نیاز به بررسی جداگانه</option></select></div><button class="button" type="submit">مشاهده راهنما {icon('search')}</button></form><p class="finder-note">این ابزار، راهنمای مرتبط را پیدا می‌کند؛ نتیجه یا صلاحیت دریافت ویزا را تعیین نمی‌کند.</p></div></section>
<section class="section container"><div class="section-heading"><h2>از کجا شروع کنیم؟</h2><p>به جای جمع‌کردن اطلاعات پراکنده، ابتدا هدف و مسیر درخواست را مشخص کنید.</p></div><div class="starting-grid"><article><span class="icon">{icon('list')}</span><h3>شناخت شرایط</h3><p>هدف، مدت حضور و کشور مقصد را روشن کنید. نوع گذرنامه و محل اقامت را با دستور مرجع همان پرونده تطبیق دهید.</p><a href="./visa-types/" class="text-link">شناخت انواع ویزا</a></article><article><span class="icon">{icon('file')}</span><h3>آماده‌سازی مدارک</h3><p>فهرست رسمی را مبنا قرار دهید. اصل، ترجمه و نسخه دیجیتال را منظم نگه دارید و پیش از ارسال، خوانایی و تطابق نام‌ها را بررسی کنید.</p><a href="./services/documents/" class="text-link">مرتب‌کردن مدارک</a></article><article><span class="icon">{icon('calendar')}</span><h3>برنامه‌ریزی درخواست</h3><p>مراحل آماده‌سازی، مراجعه احتمالی و پیگیری را جدا بنویسید. مهلت پاسخ به پیام‌ها را از زمان معمول بررسی تفکیک کنید.</p><a href="./services/process/" class="text-link">شناخت مراحل درخواست</a></article></div></section>
<section class="section container" id="destinations"><div class="section-heading"><h2>مقصدتان را بهتر بشناسید</h2><p>راهنمای مقصدهای سفر، همراه با پرسش‌های پیش از اقدام و لینک منابع رسمی.</p></div>{destcards(pre)}<p class="section-note">این بخش، راهنمای اطلاعاتی مقصدهاست؛ امکان پذیرش پرونده و دامنه خدمات عملی را پیش از سفارش جویا شوید.</p></section>
<section class="section container"><div class="section-heading"><h2>همراه شما در آماده‌سازی درخواست</h2><p>برای هر بخش از مسیر، راهنمایی مشخص بخوانید و پرسش‌های خود را منظم کنید.</p></div>{servicecards(pre)}</section>
<section class="section container"><div class="section-heading"><h2>قدم‌های بعدی شما</h2><p>هر مرحله را با منبع، مسئول پیگیری و اقدام بعدی مشخص پیش ببرید.</p></div><ol class="process-grid">{''.join(f'<li><span class="process-icon">{icon(ic)}</span><h3>{t}</h3><p>{body}</p></li>' for ic,t,body in [('plane','انتخاب مقصد','مقصد، هدف و بازه سفر را مشخص کنید.'),('search','بررسی شرایط','مسیر و مدارک را از مرجع رسمی بخوانید.'),('folder','آماده‌سازی مدارک','نسخه‌های درست و خوانا را منظم نگه دارید.'),('check','پیگیری مراحل','رسیدها، پیام‌ها و مهلت‌ها را ثبت کنید.')])}</ol></section>
<section class="container ticket-banner"><span class="ticket-plane">{icon('plane')}</span><div><h2>برای ادامه سفر، بلیط خود را از آرادگشت تهیه کنید</h2><p>جستجو، خرید و پیگیری بلیط در سایت آرادگشت انجام می‌شود. شرایط تغییر و لغو را پیش از خرید بخوانید.</p></div><a class="button white" href="https://aradgasht.com/">ورود به آرادگشت</a></section>
<section class="section container preparation-grid"><div class="preparation-copy"><div class="section-heading"><h2>پیش از درخواست، این موارد را بررسی کنید</h2><p>یک برنامه روشن، از کنترل جزئیات ساده شروع می‌شود.</p></div><div class="check-rows">{''.join(f'<article><span>{icon("check")}</span><div><h3>{t}</h3><p>{body}</p></div></article>' for t,body in [('اعتبار گذرنامه','تاریخ، نوع سند و اطلاعات هویتی را با شرایط همان مقصد تطبیق دهید.'),('هدف سفر','گردشگری، دیدار، تحصیل یا کار را دقیق بنویسید؛ این مسیرها یکسان نیستند.'),('مدارک مالی موردنیاز','فقط مدارک خواسته‌شده را آماده کنید و کانال ارسال امن را از قبل مشخص کنید.'),('الزامات مقصد','توقف‌های مسیر، محل درخواست، بیمه و دستورهای ویژه را در صورت لزوم بررسی کنید.')])}</div><a class="text-link" href="./services/documents/">راهنمای کامل آماده‌سازی مدارک</a></div>{contactform()}</section>
<section class="section container"><div class="section-heading section-heading-row"><div><h2>راهنمای آگاهانه برای سفر</h2><p>مقاله‌های کاربردی درباره مدارک، هزینه‌ها و برنامه‌ریزی درخواست.</p></div><a class="text-link" href="./blog/">همه مقاله‌ها</a></div>{blogcards(pre,3)}</section>
<section class="section container"><div class="section-heading"><h2>پرسش‌های متداول</h2><p>پاسخ روشن به چند پرسش مهم پیش از اقدام.</p></div><div class="faq-list">{''.join(f'<details><summary>{e(title)}</summary><p>{e(body)}</p></details>' for title,body in PAGES['faq']['sections'][1:6])}</div><a class="text-link faq-more" href="./faq/">همه پرسش‌ها و پاسخ‌ها</a></section>
<section class="closing-banner"><div class="container"><div><h2>قدم بعدی سفرتان را با آگاهی بردارید</h2><p>مقصد و پرسش خود را مشخص کنید؛ برای روشن‌کردن مسیر، گفتگو را شروع کنید.</p></div><a class="button navy" href="./contact/#consultation">درخواست راهنمایی {icon('chat')}</a></div></section></main>'''
 return out+footer(pre)+dialog()+'</body></html>'
def section(title,body,index):
 if isinstance(body,list):html='<ul>'+''.join('<li>'+e(t)+'</li>' for t in body)+'</ul>'
 else:html='<p>'+e(body)+'</p>'
 return f'<section class="article-section" id="section-{index}"><h2>{e(title)}</h2>{html}</section>'
def render(slug,p):
 global ROOT_REL
 pre='../'*len(slug.split('/'));ROOT_REL=pre;kind=p['kind'];out=head(p['title'],p['intro'],slug,pre)+header(pre,slug)
 out+=f'<main id="main"><section class="page-hero"><div class="container"><nav class="breadcrumb" aria-label="مسیر صفحه"><a href="{pre}">صفحه اصلی</a><span aria-hidden="true">/</span><span>{e(p["title"])}</span></nav><h1>{e(p["title"])}</h1><p>{e(p["intro"])}</p></div></section><div class="container page-body">'
 if kind=='destinations':out+=destcards(pre)
 if kind=='services':out+=servicecards(pre)
 if kind=='types':out+=typecards(pre)
 if kind=='blog':out+=blogcards(pre)
 if kind=='destination':
  d=DESTINATIONS[slug.split('/')[-1]]
  out+=f'<div class="destination-intro">{image(pre,d["image"],"نمایی از "+d["name"])}<div><p class="eyebrow">{e(d["tag"])}</p><h2>پیش از اقدام، این چهار مورد را روشن کنید</h2><ul><li>هدف واقعی و مدت سفر</li><li>نوع گذرنامه و محل اقامت</li><li>مسیر رسمی و مرجع دریافت درخواست</li><li>شرح خدمات، هزینه و شرایط لغو</li></ul><a class="button" href="{pre}contact/#consultation">درخواست راهنمایی درباره مقصد</a></div></div>'
 if p['sections']:
  toc=''.join(f'<a href="#section-{i}">{e(t)}</a>' for i,(t,_) in enumerate(p['sections'],1))
  out+=f'<div class="article-layout"><aside class="article-index"><h2>در این صفحه</h2><nav aria-label="فهرست بخش‌های صفحه">{toc}</nav></aside><div class="article-content">'+''.join(section(t,b,i) for i,(t,b) in enumerate(p['sections'],1))+'</div></div>'
 if kind=='contact':
  out+=f'<section class="contact-layout"><div class="contact-details"><h2>ارتباط با آرادگشت</h2><p>شماره‌های درج‌شده، همان راه‌های تماس عمومی منتشرشده در سایت آرادگشت هستند.</p><a class="contact-value" href="tel:+982144501234" dir="ltr">021 4450 1234</a><a class="contact-value" href="tel:+989124775761" dir="ltr">0912 477 5761</a><a class="contact-value" href="mailto:ticketcharter@gmail.com" dir="ltr">ticketcharter@gmail.com</a><p>تهران، تهرانسر، بلوار اصلی، نبش خیابان ششم، پلاک ۱۷۷، طبقه اول</p><a class="text-link" href="https://aradgasht.com/">مشاهده اطلاعات در آرادگشت</a><p class="small-note">پیش از مراجعه حضوری، نشانی و زمان حضور را تلفنی هماهنگ کنید.</p></div>{contactform()}</section>'
 if kind=='sources':
  out+='<section class="source-directory"><h2>درگاه‌های رسمی</h2><div>'+''.join(f'<a href="{url}">{title}<small dir="ltr">{e(urlparse_host(url))}</small></a>' for title,url in SOURCES.values())+'</div></section><section class="source-directory"><h2>تصاویر و قلم</h2><p>تصاویر مقصدها از Unsplash و قلم Vazirmatn از مجموعه Google Fonts، با مجوز آزاد قلم استفاده شده‌اند. تصاویر صرفاً معرفی بصری مقصد هستند.</p><a href="'+pre+'assets/FONT-LICENSE.txt">مجوز قلم</a></section>'
 if p['sources']:
  out+='<section class="source-box"><h2>منابع این راهنما</h2><ul>'+''.join(f'<li><a href="{SOURCES[s][1]}">{SOURCES[s][0]}</a></li>' for s in p['sources'])+f'</ul><p>آخرین بررسی تحریریه: <time datetime="{DATE}">۳۰ نوامبر ۲۰۲۶</time>؛ پیش از اقدام، دستور روز مرجع رسمی را دوباره بخوانید.</p></section>'
 if slug=='site-map':out+='<div class="sitemap-grid">'+''.join(f'<a href="{pre}{k}/">{e(v["title"])}</a>' for k,v in PAGES.items() if k!='site-map')+'</div>'
 if kind not in ('contact','blog') and slug not in ('privacy','terms','site-map'):
  out+=f'<section class="inner-cta"><div><h2>پرسش بعدی خود را روشن کنید</h2><p>مقصد، هدف و تاریخ احتمالی را برای گفتگوی اولیه آماده کنید.</p></div><a class="button navy" href="{pre}contact/#consultation">درخواست راهنمایی</a></section>'
 out+='</div></main>'+footer(pre)+dialog()+'</body></html>'
 return out
def urlparse_host(url):
 from urllib.parse import urlparse
 return urlparse(url).netloc
PAGES['site-map']={'title':'نقشه سایت','intro':'دسترسی به راهنماهای مقصد، خدمات، انواع ویزا، مقاله‌ها و صفحات عمومی.','sections':[],'kind':'sitemap','sources':[]}
for slug,p in PAGES.items():
 target=DOCS/slug/'index.html';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(render(slug,p),encoding='utf-8')
(DOCS/'index.html').write_text(home(),encoding='utf-8')
(DOCS/'.nojekyll').touch()
(DOCS/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{s+"/" if s else ""}</loc></url>\n' for s in ['',*PAGES])+'</urlset>\n',encoding='utf-8')
(DOCS/'site-data.json').write_text(json.dumps({'destinations':{k:{'name':d['name'],'path':'destinations/'+k+'/'} for k,d in DESTINATIONS.items()},'types':{k:{'name':t,'path':'visa-types/'+k+'/'} for k,t,_ in TYPES}},ensure_ascii=False),encoding='utf-8')
(DOCS/'destination-data.js').write_text('window.ARAD_DESTINATIONS='+json.dumps({k:d['name'] for k,d in DESTINATIONS.items()},ensure_ascii=False)+';\n',encoding='utf-8')
print(f'Built {len(PAGES)+1} pages')
