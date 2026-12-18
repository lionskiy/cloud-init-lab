const fs=require('node:fs');
const {parse}=require('marked');
const pages=[
 ['index','Один VS Code на двух компьютерах — удалённый рабочий стол с Claude Code','Как настроить на VPS рабочий стол с VS Code, Firefox и Claude Code и открывать один проект с разных компьютеров. Файл установки и пошаговое подключение.'],
 ['desktop','Рабочий стол','Установка XFCE, XRDP, Firefox, VS Code и Claude Code на Ubuntu 24.04 через cloud-init.'],
 ['payment','Расходы и аккаунт','Аккаунт Claude, требования к номеру, сравнение способов оплаты и бюджет рабочего места.'],
 ['wireguard','Доступ к серверу','Как подключить одно устройство к личному сервису на VPS через WireGuard.'],
 ['testing','Проверки','Результаты испытаний и план проверки на новом сервере.']
];
const git='https://github.com/lionskiy/cloud-init-lab';
const url='https://lionskiy.github.io/cloud-init-lab/';
const home=fs.readFileSync('home.html','utf8');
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
   const anchor=id==='desktop'?/<h2>02\..*?<\/h2>/:/<\/blockquote>/;
   if(install) html=html.replace(anchor,match=>match+toolbar);
   body='<article><a href="index.html">← На главную</a>'+html+'</article>';
 }
 const nav=pages.slice(1).map(([name,label])=>`<a ${id===name?'aria-current="page"':''} href="${name}.html">${label}</a>`).join('');
 fs.writeFileSync('docs/'+id+'.html',`<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · VPS Практика</title><meta name="description" content="${desc}">
<link rel="canonical" href="${url}${id==='index'?'':id+'.html'}">
<link rel="stylesheet" href="style.css?v=2"><script defer src="copy.js?v=2"></script></head>
<body><header><a class="logo" href="index.html"><i aria-hidden="true">›_</i> VPS Практика</a><nav>${nav}<a href="index.html#happ">Happ</a></nav></header>
<main>${body}</main>
<footer><span>Версия 0.1 · 18 декабря 2026</span><a href="${git}">Исходники на GitHub ↗</a></footer></body></html>\n`);
}
fs.writeFileSync('docs/sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+pages.map(([id])=>'<url><loc>'+url+(id==='index'?'':id+'.html')+'</loc></url>').join('')+'</urlset>\n');
