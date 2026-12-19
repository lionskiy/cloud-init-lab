from pathlib import Path
import json,html
D=Path(__file__).resolve().parent/'docs'
base='https://lionskiy.github.io/cloud-init-lab/'
tw='https://timeweb.cloud/docs/cloud-servers/manage-servers/create-server'
price='https://timeweb.cloud/services/cloud-servers?location=de'
loc='https://www.anthropic.com/legal/supported-regions'
links=[]
def region_example():
 return f'''<figure style="margin:18px 0;padding:14px;background:white;border:1px solid #dce1e8;border-radius:18px">
<figcaption><strong>В разделе «Регион» выберите Нидерланды (AMS-1).</strong></figcaption>
<button type="button" aria-label="Увеличить пример выбора региона" onclick="document.getElementById('regionZoom').showModal()" style="display:block;width:100%;padding:0;border:0;background:white;cursor:zoom-in">
<svg viewBox="30 245 703 199" style="display:block;width:100%;height:auto" role="img" aria-label="В нижнем ряду слева выделены Нидерланды">
<image href="timeweb-regions.png" width="763" height="475"/>
<rect x="44" y="259" width="213" height="171" rx="14" fill="none" stroke="#304cff" stroke-width="4"/>
</svg></button>
<small><a href="{tw}">Скриншот Timeweb</a> · Нажмите для увеличения. Расчёт выше сделан для Франкфурта. Цену в Нидерландах уточните в панели.</small>
<dialog id="regionZoom" aria-label="Выбор региона" style="width:min(96vw,1100px);border:0;border-radius:16px;padding:12px" onclick="this.close()"><form method="dialog"><button style="cursor:pointer">Закрыть ×</button></form></dialog>
<script>document.getElementById('regionZoom').append(document.currentScript.parentElement.querySelector('svg').cloneNode(true))</script>
</figure>'''

def page(name,title,desc,body):
 url=base+('' if name=='index' else name+'.html')
 links.append(url)
 data={'@context':'https://schema.org','@type':'WebPage' if name=='index' else 'TechArticle','headline':title,'description':desc,'url':url,'inLanguage':'ru','author':{'@type':'Person','name':'lionskiy','url':'https://github.com/lionskiy'}}
 if name!='index':data['breadcrumb']={'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Главная','item':base},{'@type':'ListItem','position':2,'name':title,'item':url}]}
 theme=''
 header='<a class="brand" href="index.html"><b>↗</b>Свой доступ</a><nav><a href="claude.html">Claude Code</a><a href="xray.html">Свой VPN</a></nav>'
 if name in ('claude','xray'):
  data.pop('breadcrumb',None)
  theme=name
  if name=='claude':
   brand='Claude Code'
   headline='Перестань бояться блокировок Claude!'
   intro='Начни со страны выпуска карты. В той же стране выбери номер и сервер, затем сверь регион аккаунта Google и подключи Claude Code к VS Code.'
   cost='Около $150 на старте'
   detail='Пример для сервера с несколькими проектами. В сумму входят $20 за Claude Pro. Сервер не гарантирует защиту от блокировок.'
   art='art1.svg'
   menu='<a href="#card">Карта</a><a href="#phone">Номер</a><a href="#server">Сервер</a><a href="#code">VS Code</a>'
   first='card'
   heading='Как запустить Claude Code в VS Code'
  else:
   brand='Свой доступ'
   headline='Нужен свой независимый доступ к зарубежным ресурсам?'
   intro='Подключи телефон к личному серверу. В Happ можно направить через него весь трафик или только нужные сайты. Остальные приложения будут работать как обычно.'
   cost='Около 1 820 ₽ в месяц'
   detail='Аренда сервера в Германии. Публичный IP может оплачиваться отдельно.'
   art='art2.svg'
   menu='<a href="#cost">Стоимость</a><a href="#s1">Сервер</a><a href="#s3">Happ</a>'
   first='s1'
   heading='Как настроить свой VPN на телефоне'
  header=f'<a class="brand" href="#top"><b>↗</b>{brand}</a><nav>{menu}</nav>'
  hero=f"""<section class="landing"><div><h1>{headline}</h1><p>{intro}</p>
  <div class="row"><a class="btn" href="#{first}">Как настроить</a><span>Бесплатная инструкция</span></div></div>
  <aside><img src="{art}" alt=""><strong>{cost}</strong><p>{detail}</p></aside></section>
  <p class="terms">Инструкция бесплатная. За выбранные услуги платишь напрямую сервисам.</p>"""
  body=hero+'<article><h2 class="guideTitle">'+heading+'</h2>'+body.split('</p>',2)[2]
 (D/(name+'.html')).write_text(f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow">
<link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<link rel="stylesheet" href="page.css"><script defer src="ui.js"></script><script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head>
<body class="{theme}" id="top"><header>{header}</header>
<main>{body}</main><footer><p>Некоторые ссылки на сайте партнёрские. Если вы оформите услугу по такой ссылке, сервис может выплатить мне комиссию. Пользоваться инструкциями можно и без перехода по этим ссылкам.</p><span>lionskiy · Пошаговые инструкции</span><a href="claude.html">Claude Code</a><a href="xray.html">Свой доступ</a></footer></body></html>''')
def start(title,lead):
 return f'<article><a class="label" href="index.html">← Настройка Claude Code</a><h1>{title}</h1><p class="lead">{lead}</p><p class="free"><strong>Инструкция бесплатна.</strong> Если вам понадобятся платные услуги, вы оплачиваете их напрямую в выбранных сервисах.</p>'
def bar(*labels):
 return '<div class="bar">'+''.join(f'<a href="#s{i}"><small>Шаг {i}</small>{s}</a>' for i,s in enumerate(labels,1))+'</div>'
def faq(q,a):
 return f'<details><summary>{q}</summary><p>{a}</p></details>'
title='Как настроить Claude Code в VS Code — карта, номер, сервер и Google'
lead='Как подобрать номер и сервер по стране выпуска карты, сверить регион аккаунта Google и подключить Claude Code в VS Code.'
page('claude',title,lead,start(title,lead)+'''<div class="country-rule"><strong>Одна страна для карты, номера, сервера и аккаунта Google</strong><p>В этой схеме ориентир — страна выпуска карты. Например, если карту выпустил банк Сингапура, понадобятся сингапурский номер, сервер в Сингапуре и аккаунт Google с регионом «Сингапур».</p></div>
<nav class="bar"><a href="#card">1. Карта зарубежного банка</a><a href="#phone">2. Номер той же страны</a><a href="#server">3. Сервер в той же стране</a><a href="#google">4. Google и Claude</a><a href="#code">5. VS Code</a></nav>
<p class="note">Совпадение стран не гарантирует доступ. Для работы с Claude нужно физически находиться в <a href="https://www.anthropic.com/legal/supported-regions">поддерживаемом регионе</a>.</p>
<h2 id="card">1. Узнайте страну выпуска карты</h2>
<p>Посмотрите в приложении банка, кто выпустил карту, или уточните страну выпуска у поддержки. Валюта карты для этого не подходит. <a href="https://support.claude.com/en/articles/9402418-why-was-my-card-declined">Платёжный адрес</a> должен соответствовать данным банка и стране выпуска карты.</p>
<p>Если у вас уже есть план с Claude Code, переходите к следующему шагу. Для ежемесячной подписки нужна карта с поддержкой регулярных международных платежей. Если такая карта есть, выпускать ещё одну не нужно.</p>
<p>Если выбираете «Плати по всему миру», откройте приложение, выберите карту для подписок и до выпуска уточните у поддержки банк, валюту, комиссии и возможность оплаты Claude. Сравните итог с <a href="https://claude.com/pricing">ценой Pro</a> — $20 в месяц до налогов при помесячной оплате.</p>
<div class="row"><a href="https://platipomiru.com/?code=L3MEWR9J" rel="sponsored nofollow">Плати по всему миру ↗</a><small>Партнёрская ссылка. Сервис может выплатить мне бонус.</small></div>

<h2 id="phone">2. Возьмите номер той же страны</h2>
<p>Выберите постоянный мобильный номер из той же страны, где выпущена карта. Убедитесь, что это номер из <a href="https://support.claude.com/en/articles/8287232-verify-your-phone-number">поддерживаемой страны</a>. Уточните у оператора, как долго действует номер и можно ли получать SMS в роуминге. Попросите знакомого отправить сообщение и убедитесь, что оно пришло.</p>
<p>Если такой номер уже есть, покупать новый не нужно. Номер из сервиса разовых SMS можно потерять, а туристическая eSIM только для интернета не принимает коды.</p>
<h2 id="server">3. Выберите сервер в той же стране</h2>
<p>Если рабочий стол уже настроен, откройте его и <a href="#google">перейдите к регистрации Google</a>. Если начинаете с нуля, выбирайте сервер с графическим рабочим столом и браузером. Для начала подойдёт машина с двумя ядрами и 4 ГБ памяти.</p>
<div class="box"><strong>Сингапур · HostHatch</strong>
<p>Мой сервер в Сингапуре работает на HostHatch. В панели выберите виртуальную машину Compute и регион Singapore.</p>
<a class="btn" href="https://hosthatch.com/">Открыть HostHatch</a></div>
<div class="box"><strong>Казахстан · Timeweb Cloud</strong>
<p>Если у вас казахстанская карта и номер, в Timeweb Cloud выберите Алматы (ALA-1). Сингапура в <a href="https://timeweb.cloud/docs/zony-dostupnosti/servisy-i-zony-dostupnosti">списке регионов Timeweb</a> нет.</p>
<a class="btn" rel="sponsored nofollow" href="https://timeweb.cloud/services/cloud-servers?location=kz&amp;i=36276&amp;utm_source=guide&amp;utm_medium=referral&amp;utm_campaign=claude_desktop">Выбрать сервер в Алматы</a>
<p class="small">Ссылка партнёрская. За аренду вы платите напрямую Timeweb.</p></div>
<ol><li>Перед оплатой проверьте регион и цену за месяц с учётом публичного IPv4.</li>
<li>Выберите готовый образ с рабочим столом. Если выбрали обычную Ubuntu, сначала <a href="https://www.digitalocean.com/community/tutorials/how-to-enable-remote-desktop-protocol-using-xrdp-on-ubuntu-22-04">настройте графический доступ через XRDP</a>. Не открывайте порт 3389 для всего интернета.</li>
<li>Подключитесь к рабочему столу по инструкции провайдера. Для RDP на Mac подойдёт Windows App, на Windows — «Подключение к удалённому рабочему столу». Используйте защищённый туннель или ограничьте доступ своим IP.</li></ol>
<p>На экране должен появиться рабочий стол другого компьютера. Откройте на нём Chrome или Firefox. Если видите только терминал SSH, браузер на сервере ещё не открыт.</p>
<h2 id="google">4. Сверьте регион Google и войдите в Claude</h2>
<ol><li>В окне удалённого рабочего стола откройте <a href="https://ipinfo.io/" target="_blank" rel="noopener">IPinfo</a>. Сверьте страну выхода со страной выпуска карты и номера. Для Сингапура ожидается <b>Singapore (SG)</b>. Если видите домашний IP, проверьте, в каком браузере открыта вкладка. Если страна сервера определилась неверно, уточните адрес у провайдера.</li>
<li>В этом же браузере откройте <a href="https://accounts.google.com/signup" target="_blank" rel="noopener">регистрацию Google</a>. Выберите «Для личного использования», введите свои данные, выберите адрес Gmail и задайте уникальный пароль.</li>
<li>Если Google запросит подтверждение, следуйте подсказкам на экране. Добавьте резервную почту для восстановления. На чужих устройствах не сохраняйте пароль.</li></ol>
<p><b>Перед входом в Claude</b> откройте <a href="https://policies.google.com/terms?hl=ru">Условия использования Google</a> под нужным аккаунтом. Сверьте указанную страну с картой, номером и сервером. IP показывает, откуда браузер выходит в интернет. Он не гарантирует, что Google закрепит за аккаунтом конкретную страну. <a href="https://policies.google.com/faq?hl=ru">Как Google определяет регион</a>. Если у вас уже есть подходящий аккаунт, можно использовать его.</p>
<h3 id="login">Зарегистрируйтесь в Claude через Google</h3>
<ol><li>В том же удалённом браузере откройте <a href="https://claude.ai/" target="_blank" rel="noopener">claude.ai</a> и нажмите <b>Continue with Google</b>.</li>
<li>Выберите проверенный аккаунт Google. При запросе подтверждения укажите номер из шага 2 и введите полученный код на странице Claude.</li>
<li>Откройте новый чат и отправьте короткое сообщение. Если пришёл ответ, регистрация завершена. Для работы в чате можно остановиться на этом шаге.</li></ol>
<h2 id="code">5. Подключите Claude Code к VS Code</h2>
<ol><li>На удалённом рабочем столе откройте <a href="https://code.visualstudio.com/download">VS Code</a>. Выберите File → Open Folder и откройте папку проекта.</li>
<li>В Extensions найдите <code>anthropic.claude-code</code>, проверьте издателя Anthropic и нажмите Install.</li>
<li>Откройте панель Claude Code, выберите вход с подпиской Claude и подтвердите его в браузере удалённого рабочего стола. Выберите тот же аккаунт, что и на шаге 4.</li>
<li>Создайте файл <code>hello.py</code> со строкой <code>print(2+3)</code>. Попросите Claude объяснить результат без изменения файла. Если ответ появился в редакторе, подключение работает.</li></ol>
<p><a href="https://code.claude.com/docs/en/vs-code">Справка Claude Code</a> · <a href="payment.html">Номер и оплата</a></p></article>''')
title='Свой доступ к зарубежным ресурсам — как настроить VPN с Xray и Happ'
lead='Как выбрать сервер, получить личный профиль Xray, подключить телефон в Happ и проверить маршруты для отдельных сайтов и всего устройства.'
page('xray',title,lead,start(title,lead)+bar('Выбрать сервер','Получить ключ','Подключить Happ')+f'''
<h2 id="cost">Сколько стоит свой сервер?</h2>
<p>Пример расчёта — <a href="{price}">Timeweb Cloud, Франкфурт, DE-15</a>. Сверьте сумму при оформлении. Если адрес входит в тариф, оставьте во втором поле ноль.</p>
<div class="box calc"><div class="row"><label>Сервер, ₽/мес<input type="number" min="0" max="1000000" step="any" value="1820"></label><label>Доплата за IPv4, ₽/мес<input type="number" min="0" max="1000000" step="any" value="0"></label></div><output aria-live="polite">1 820 ₽ в месяц</output><small>За аренду вы платите хостингу. Инструкция бесплатна.</small></div>
<h2 id="s1">1. Выберите сервер</h2>
<p>Если у вас уже есть личная ссылка на профиль, сразу <a href="#s3">подключите Happ</a>. Для своего сервера проще начать с провайдера, предлагающего готовый образ с Xray и панелью 3X-UI. До оплаты уточните наличие образа, публичного IPv4, лимиты трафика и правила сервиса. Обычная пустая Ubuntu сама ключ не выдаст.</p>
<p>Для пробы с одним телефоном ориентир — одно ядро, 1 ГБ памяти и 15 ГБ диска.</p>
{region_example()}
<p>Создайте сервер с выбранным образом и откройте данные для входа в панели хостинга. Смените начальный пароль панели и ограничьте доступ к ней своим IP.</p>
<h2 id="s2">2. Создайте личный профиль в 3X-UI</h2>
<ol><li>В разделе Inbounds откройте уже настроенное подключение VLESS. Если список пуст, сначала настройте защищённое подключение по <a href="https://github.com/MHSanaei/3x-ui">руководству 3X-UI</a> или инструкции к образу. Не публикуйте административную панель без защиты.</li>
<li>Добавьте клиента для телефона, задайте понятное имя и сохраните. Убедитесь, что порт выбранного подключения разрешён в сетевом экране облака.</li>
<li>Откройте QR-код клиента или скопируйте его ссылку <code>vless://</code>. Не отправляйте её в общие чаты. Ссылка даёт доступ к вашему серверу.</li></ol>
<h2 id="s3">3. Подключите телефон в Happ</h2>
<p>Нажмите «+» и выберите сканирование QR-кода или <a href="https://www.happ.su/main/faq/adding-configuration-subscription">импорт из буфера обмена</a>. Выберите профиль и разрешите системное подключение.</p>
<h3>Для всех приложений</h3><p>Включите VPN для всего устройства и маршрут через прокси по умолчанию. Проверьте исключения. Сравните внешний IPv4 до и после подключения, проверьте DNS и IPv6 отдельно. Повторите проверку по Wi-Fi и в мобильной сети.</p>
<h3>Только для отдельных сайтов</h3><p>В <a href="https://www.happ.su/main/ru/dev-docs/routing">правилах маршрутизации</a> задайте Proxy для нужных доменов, Direct для остального трафика. Для проверки временно направьте один сайт проверки IP через Proxy, другой оставьте на Direct. Сравните результаты и удалите тестовое правило.</p>
<h3>Как прекратить расходы</h3><p>Отключение Happ не прекращает аренду. Сохраните нужные данные и проверьте в панели хостинга, какие серверы, адреса и резервные копии ещё оплачиваются.</p></article>''')
page('payment','Как проверить номер и оплату Claude до покупки карты','Что проверить перед оформлением зарубежной карты и подписки Claude Pro. Стоимость, SMS и регулярные платежи.',start('Нужна ли новая карта для Claude?','Сначала проверьте, можете ли вы войти в аккаунт и доступна ли подписка. Выпуск карты не гарантирует, что банк одобрит оплату.')+f'''
<h2>1. Проверьте страну и номер</h2><p>Сверьтесь со <a href="{loc}">списком Anthropic</a>. Для регистрации нужен <a href="https://support.claude.com/en/articles/8287232-verify-your-phone-number">поддерживаемый мобильный номер</a> с SMS. Сохраните к нему доступ. Одноразовые номера могут попасть к другим людям.</p>
<h2>2. Сравните полную стоимость</h2><p>В личном кабинете уточните доступные <a href="https://claude.com/pricing">тарифы Claude</a>. К стоимости подписки могут добавиться выпуск и обслуживание карты, конвертация, комиссии за пополнение и отказы. Уточните у эмитента поддержку регулярных списаний и платёжный адрес.</p>
<h2>3. Проверьте условия до пополнения</h2><p>Если текущая карта поддерживает нужные платежи, начните с неё. Для сравнения посмотрите <a href="https://kb.platipomiru.com/nachalo-raboty/usloviya-kart.html">тарифы «Плати по всему миру»</a>. Уточните у поддержки применимые ограничения. При отказе узнайте причину в банке до следующей попытки.</p>
<div class="row"><a class="btn" rel="sponsored nofollow" href="https://platipomiru.com/?code=L3MEWR9J">Открыть «Плати по всему миру»</a></div>
<p class="small">Партнёрская ссылка. За активацию карты новым пользователем я могу получить бонус.</p>
<h2>Что дальше?</h2><p>Если аккаунт работает, для чата сервер не нужен. Для программирования в отдельной среде есть <a href="claude.html#code">инструкция по Claude Code</a>.</p></article>''')
(D/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in links)+'</urlset>')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')

# Keep old bookmarks working without a third landing or a duplicate canonical URL.
(D/'index.html').write_bytes((D/'claude.html').read_bytes())

(D/'desktop.html').write_bytes((D/'claude.html').read_bytes())
