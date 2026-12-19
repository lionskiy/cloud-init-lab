from pathlib import Path
import json,html
D=Path(__file__).resolve().parent/'docs'
base='https://lionskiy.github.io/cloud-init-lab/'
tw='https://timeweb.cloud/docs/cloud-servers/manage-servers/create-server'
price='https://timeweb.cloud/services/cloud-servers?location=de'
loc='https://www.anthropic.com/legal/supported-regions'
links=[]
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
   intro='Подготовь номер, подключись к рабочему столу в Сингапуре, создай аккаунт Google и войди через него в Claude. В конце подключим Claude Code к VS Code.'
   cost='Около $150 на старте'
   detail='Пример для сервера с несколькими проектами. В сумму входят $20 за Claude Pro. Сервер не гарантирует защиту от блокировок.'
   art='art1.svg'
   menu='<a href="#phone">Номер</a><a href="#server">Сервер</a><a href="#code">VS Code</a>'
   first='phone'
   heading='Как зарегистрироваться в Claude через Google'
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
title='Как настроить Claude Code в VS Code на сервере в Сингапуре'
lead='Постоянный номер для SMS, удалённый рабочий стол в Сингапуре, регистрация Google и вход в Claude. Как подключить Claude Code к VS Code.'
page('claude',title,lead,start(title,lead)+'''<nav class="bar"><a href="#phone">1. Номер</a><a href="#server">2. Сервер</a><a href="#google">3. Google</a><a href="#login">4. Claude</a><a href="#code">VS Code →</a></nav>
<p class="note">Россия не входит в <a href="https://www.anthropic.com/legal/supported-regions">список поддерживаемых регионов Claude</a>. Anthropic требует, чтобы пользователь физически находился в поддерживаемом регионе. Аренда сервера в Сингапуре этого условия не меняет.</p>
<h2 id="phone">1. Подготовьте постоянный номер для SMS</h2>
<p>Понадобится ваш мобильный номер из <a href="https://support.claude.com/en/articles/8287232-verify-your-phone-number">поддерживаемой страны</a>. Уточните у оператора, как долго действует номер и можно ли получать SMS в роуминге. Попросите знакомого отправить сообщение и убедитесь, что оно пришло.</p>
<p>Если такой номер уже есть, покупать новый не нужно. Номер из сервиса разовых SMS можно потерять, а туристическая eSIM только для интернета не принимает коды.</p>
<h2 id="server">2. Откройте удалённый рабочий стол в Сингапуре</h2>
<p>Если рабочий стол уже настроен, откройте его и <a href="#google">перейдите к регистрации Google</a>. Если начинаете с нуля, выбирайте сервер с графическим рабочим столом и браузером. Для начала подойдёт машина с двумя ядрами и 4 ГБ памяти.</p>
<ol><li>В панели хостинга выберите регион <b>Singapore</b>. Например, у DigitalOcean он называется <a href="https://docs.digitalocean.com/platform/regional-availability/">SGP1</a>. Сверьте месячную цену и стоимость публичного IPv4.</li>
<li>Выберите готовый образ с рабочим столом. Если выбрали обычную Ubuntu, сначала <a href="https://www.digitalocean.com/community/tutorials/how-to-enable-remote-desktop-protocol-using-xrdp-on-ubuntu-22-04">настройте графический доступ через XRDP</a>. Не открывайте порт 3389 для всего интернета.</li>
<li>Подключитесь к рабочему столу по инструкции провайдера. Для RDP на Mac подойдёт Windows App, на Windows — «Подключение к удалённому рабочему столу». Используйте защищённый туннель или ограничьте доступ своим IP.</li></ol>
<p>На экране должен появиться рабочий стол другого компьютера. Откройте на нём Chrome или Firefox. Если видите только терминал SSH, браузер на сервере ещё не открыт.</p>
<p>Если подойдёт другая локация, сравните <a rel="sponsored nofollow" href="https://timeweb.cloud/?i=36276&amp;utm_source=guide&amp;utm_medium=referral&amp;utm_campaign=claude_desktop">тарифы Timeweb Cloud</a>. Перед оплатой проверьте список доступных городов. Ссылка партнёрская.</p>
<h2 id="google">3. Создайте аккаунт Google в браузере на сервере</h2>
<ol><li>В окне удалённого рабочего стола откройте <a href="https://ipinfo.io/" target="_blank" rel="noopener">IPinfo</a>. Для сингапурского сервера проверьте, что страной выхода указана <b>Singapore (SG)</b>. Если видите домашний IP, проверьте, в каком браузере открыта вкладка. Если страна сервера определилась неверно, уточните адрес у провайдера.</li>
<li>В этом же браузере откройте <a href="https://accounts.google.com/signup" target="_blank" rel="noopener">регистрацию Google</a>. Выберите «Для личного использования», введите свои данные, выберите адрес Gmail и задайте уникальный пароль.</li>
<li>Если Google запросит подтверждение, следуйте подсказкам на экране. Добавьте резервную почту для восстановления. На чужих устройствах не сохраняйте пароль.</li></ol>
<p>IP показывает, откуда браузер выходит в интернет. Он не гарантирует, что Google закрепит за аккаунтом конкретную страну. <a href="https://policies.google.com/faq?hl=ru">Как Google определяет регион</a>. Если у вас уже есть подходящий аккаунт, можно использовать его.</p>
<h2 id="login">4. Зарегистрируйтесь в Claude через Google</h2>
<ol><li>В том же удалённом браузере откройте <a href="https://claude.ai/" target="_blank" rel="noopener">claude.ai</a> и нажмите <b>Continue with Google</b>.</li>
<li>Выберите адрес из шага 3. При запросе подтверждения укажите номер из шага 1 и введите полученный код на странице Claude.</li>
<li>Откройте новый чат и отправьте короткое сообщение. Если пришёл ответ, регистрация завершена. Для работы в чате можно остановиться на этом шаге.</li></ol>
<h3 id="card">Когда нужна карта?</h3>
<p>Если у вас уже есть план с Claude Code, переходите к следующему шагу. Для ежемесячной подписки нужна карта с поддержкой регулярных международных платежей. Если такая карта есть, выпускать ещё одну не нужно.</p>
<p>Если выбираете «Плати по всему миру», откройте приложение, выберите карту для подписок и до выпуска уточните у поддержки банк, валюту, комиссии и возможность оплаты Claude. Сравните итог с <a href="https://claude.com/pricing">ценой Pro</a> — $20 в месяц до налогов при помесячной оплате.</p>
<div class="row"><a href="https://platipomiru.com/?code=L3MEWR9J" rel="sponsored nofollow">Плати по всему миру ↗</a><small>Партнёрская ссылка. Сервис может выплатить мне бонус.</small></div>

<h2 id="code">Как подключить Claude Code к VS Code</h2>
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
<p>Для пробы с одним телефоном ориентир — одно ядро, 1 ГБ памяти и 15 ГБ диска. Выберите регион, создайте сервер с выбранным образом и откройте данные для входа в панели хостинга. Смените начальный пароль панели и ограничьте доступ к ней своим IP.</p>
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
