const appScript = document.querySelector('script[data-arad-app]');
const rootURL = new URL('.', appScript.src);
const siteHeader = document.querySelector('[data-header]');
const menuButton = siteHeader.querySelector('.menu-toggle');
const mainNav = siteHeader.querySelector('.main-nav');
siteHeader.dataset.enhanced = 'true';
function closeNavigation() {
  siteHeader.dataset.open = 'false';
  menuButton.setAttribute('aria-expanded','false');
  for (const item of mainNav.querySelectorAll('details')) item.open = false;
}
menuButton.addEventListener('click', () => {
  const expanded = menuButton.getAttribute('aria-expanded') !== 'true';
  siteHeader.dataset.open = String(expanded);
  menuButton.setAttribute('aria-expanded', String(expanded));
});
mainNav.addEventListener('click', event => { if (event.target.closest('a')) closeNavigation(); });
document.addEventListener('click', event => { if (!siteHeader.contains(event.target)) closeNavigation(); });
siteHeader.addEventListener('keydown', event => { if (event.key === 'Escape') { closeNavigation(); menuButton.focus(); } });
matchMedia('(max-width:1000px)').addEventListener('change', closeNavigation);
const dialog = document.querySelector('#action-dialog');
const dialogTitle = document.querySelector('#dialog-title');
const dialogBody = document.querySelector('#dialog-body');
function node(tag, text, parent=dialogBody) {
  const el=document.createElement(tag);el.textContent=text;parent.append(el);return el;
}
function startDialog(title) { dialogTitle.textContent=title;dialogBody.replaceChildren(); }
function localLink(parent, text, path, outline=false) {
  const a=node('a',text,parent);a.href=new URL(path,rootURL).href;a.className='button'+(outline?' outline':'');return a;
}
const destinations=window.ARAD_DESTINATIONS||{};
const types={tourist:'گردشگری و دیدار',study:'تحصیلی',work:'کاری و تجاری',transit:'ترانزیت'};
const finder=document.querySelector('#visa-finder');
if(finder) {
  const params=new URLSearchParams(location.search);
  if(destinations[params.get('destination')]) finder.elements.destination.value=params.get('destination');
  if(types[params.get('type')]) finder.elements.type.value=params.get('type');
  finder.addEventListener('submit', event => {
    event.preventDefault();
    const d=finder.elements.destination.value,t=finder.elements.type.value,n=finder.elements.nationality.value;
    if(!destinations[d] || (!types[t] && t!=='unsure')) return;
    startDialog('راهنمای قدم بعدی شما');
    node('p','مقصد: '+destinations[d]+' | هدف: '+(types[t]||'نیاز به مقایسه مسیرها'));
    node('p',n==='iran'?'راهنما با تمرکز بر متقاضیان ایرانی نوشته شده است. نوع گذرنامه و محل اقامت نیز باید در مرجع رسمی بررسی شود.':'تمرکز این سایت بر متقاضیان ایرانی است؛ شرایط تابعیت دیگر را از مرجع رسمی مقصد جداگانه بررسی کنید.');
    if(d==='turkey'&&n==='iran'&&(t==='tourist'||t==='unsure')) node('p','طبق منبع رسمی ترکیه، دارندگان پاسپورت ایرانی برای سفر تا ۹۰ روز معافیت ویزا دارند؛ شرایط هدف سفر و اعتبار پاسپورت را در راهنمای ترکیه بخوانید.');
    node('p',t==='study'||t==='work'?'راهنمای مقصد یک معرفی عمومی است؛ برای تحصیل یا کار، بخش ویژه همان هدف را در سایت رسمی مقصد بخوانید.':t==='transit'?'توقف فرودگاهی، دریافت دوباره بار و عبور از کنترل مرزی ممکن است مسیر جدا داشته باشند.': 'در راهنمای مقصد، مسیر عمومی، پرسش‌های آماده‌سازی و لینک‌های رسمی را می‌بینید.');
    const list=node('ul','');
    ['هدف و مدت سفر را دقیق مشخص کنید.','دستور و فهرست مدارک همان مرجع را بخوانید.','هزینه و شرایط خدمات را پیش از سفارش جدا بپرسید.'].forEach(t=>node('li',t,list));
    const links=node('div','');links.className='dialog-links';
    localLink(links,'راهنمای '+destinations[d],'destinations/'+d+'/');
    localLink(links,'راهنمای نوع سفر',types[t]?'visa-types/'+t+'/':'visa-types/',true);
    node('p','این نتیجه، تشخیص صلاحیت یا تضمین ویزا نیست و درخواست رسمی ثبت نمی‌کند.').className='dialog-status';
    dialog.showModal();
  });
}
for(const form of document.querySelectorAll('[data-contact]')) {
 form.addEventListener('submit', event=>{
  event.preventDefault();
  const data=new FormData(form);
  const name=String(data.get('name')||'').trim();
  const topic=String(data.get('topic')||'').trim();
  if(!name||!topic)return;
  const contact=String(data.get('contact')||'').trim();
  const note=String(data.get('note')||'').trim();
  const message=['سلام، از سایت آراد ویزا برای راهنمایی با شما ارتباط می‌گیرم.','نام: '+name,'موضوع: '+topic,contact?'راه تماس دلخواه: '+contact:'',note?'مقصد و پرسش: '+note:'','لطفاً امکان ارائه خدمات و مرحله بعد را اطلاع دهید.'].filter(Boolean).join('\n');
  startDialog('پیام خود را پیش از ادامه بررسی کنید');
  node('p','پیام هنوز ارسال نشده است. با بازکردن واتساپ، متن به آن سرویس منتقل می‌شود؛ ارسال نهایی با شماست.');
  node('div',message).className='message-preview';
  const links=node('div','');links.className='dialog-links';
  const send=node('a','ادامه در واتساپ',links);send.className='button navy';send.href='https://wa.me/989124775761?text='+encodeURIComponent(message);send.target='_blank';send.rel='noopener noreferrer';
  const copy=node('button','کپی متن پیام',links);copy.type='button';copy.className='button outline';
  const status=node('p','مدرک هویتی یا مالی را به پیام عمومی اضافه نکنید.');status.className='dialog-status';status.setAttribute('role','status');
  copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(message);status.textContent='متن پیام کپی شد؛ هنوز ارسال نشده است.';}catch{status.textContent='کپی خودکار ممکن نشد؛ متن بالا را انتخاب و کپی کنید.';}});
  dialog.showModal();
 });
}
