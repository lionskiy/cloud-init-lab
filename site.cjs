const fs=require('node:fs');
const {parse}=require('marked');
const pages=[
 ['index','Два сценария cloud-init для Ubuntu 24.04','Сценарии для частной сети и удалённой разработки. Установка, диагностика и проверка на Ubuntu.'],
 ['wireguard','WireGuard','Как настроить туннель до своего VPS и получить профиль по SSH с уведомлением в Telegram.'],
 ['desktop','Рабочий стол','Установка XFCE, XRDP, Firefox, VS Code и Claude Code на Ubuntu 24.04 через cloud-init.'],
 ['payment','Оплата','Аккаунт Claude, требования к номеру, сравнение способов оплаты и бюджет рабочего места.'],
 ['testing','Тесты','Проверки cloud-init и протокол первого запуска на отдельном сервере.']
];
const git='https://github.com/lionskiy/cloud-init-lab';
const url='https://lionskiy.github.io/cloud-init-lab/';
const home=`<section class="hero"><div><div class="kicker">UBUNTU 24.04 LTS   /   CLOUD-INIT</div>
<h1>Что запустить на своём VPS?</h1>
<p>Выберите сценарий. Скопируйте один файл в панель облака и проверьте результат по инструкции.</p></div>
<div class="stack"><div><span>cloud-init<small>Проверка YAML</small></span></div><div><span>Ubuntu 24.04<small>Тест в контейнере</small></span></div><div><span>VPS<small>Проверка впереди</small></span></div></div></section>
<section class="grid"><div class="card"><span class="num">01 / СЕТЬ</span><h2>Приватный туннель</h2><p>Соедините одно устройство с сервером через WireGuard. Получите профиль по SSH и уведомление в Telegram.</p><a class="cta" href="wireguard.html">Настроить сеть ↗</a></div>
<div class="card"><span class="num">02 / РАЗРАБОТКА</span><h2>Рабочий стол</h2><p>Разверните XFCE, Firefox и VS Code с Claude Code. Подключайтесь через SSH, сохраняя порт RDP закрытым.</p><a class="cta" href="desktop.html">Открыть инструкцию ↗</a></div></section>
<p class="note"><b>До аренды</b> · Это предварительная версия для новых машин. Проверьте <a href="testing.html">статус испытаний</a>. Для работы с Claude сначала уточните <a href="payment.html">доступность аккаунта и условия оплаты</a>.</p>`;
for(const [id,title,desc] of pages){
 const install=['wireguard','desktop'].includes(id);
 const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
 const cfg=install?fs.readFileSync('docs/'+id+'.yaml','utf8'):'';
 const toolbar=install?`<div class="between" id="install"><a download href="${id}.yaml">Скачать ${id}.yaml ↓</a></div><script type="text/plain" id="yaml">${cfg}</script><details><summary>Посмотреть весь сценарий</summary><pre><code>${escape(cfg)}</code></pre></details>`:'';
 let body=home;
 if(id!=='index'){
   const md=fs.readFileSync(id.toUpperCase()+'.md','utf8');
   let html=parse(md).replace(/href="docs\//g,'href="').replace(/href="([A-Z]+)\.md"/g,(_,name)=>'href="'+name.toLowerCase()+'.html"')
       .replace('utm_source=github','utm_source=pages').replace(/href="(https:\/\/(?:timeweb\.cloud|platipomiru\.com)\/\?[^"]+)"/g,'rel="sponsored nofollow" href="$1"')
       .replace('href="receive.py"','download href="receive.py"');
   body='<article><a href="index.html">← Все сценарии</a>'+html.replace('</blockquote>','</blockquote>'+toolbar)+'</article>';
 }
 const nav=pages.slice(1).map(([name,label])=>`<a ${id===name?'aria-current="page"':''} href="${name}.html">${label}</a>`).join('');
 fs.writeFileSync('docs/'+id+'.html',`<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · VPS Практика</title><meta name="description" content="${desc}">
<link rel="canonical" href="${url}${id==='index'?'':id+'.html'}">
<link rel="stylesheet" href="style.css"><script defer src="copy.js"></script></head>
<body><header><a class="logo" href="index.html"><i>›_</i> VPS Практика</a><nav>${nav}</nav></header>
<main>${body}</main>
<footer><span>Версия 0.1 · 18 декабря 2026</span><a href="${git}">Исходники на GitHub ↗</a></footer></body></html>\n`);
}
fs.writeFileSync('docs/sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+pages.map(([id])=>'<url><loc>'+url+(id==='index'?'':id+'.html')+'</loc></url>').join('')+'</urlset>\n');
