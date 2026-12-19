const {chromium}=require('playwright'),fs=require('fs'),assert=require('node:assert/strict'),{pathToFileURL,fileURLToPath}=require('url')
;(async()=>{
 process.chdir(require('path').join(__dirname,'..'));const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const t=await b.newPage()
 t.setDefaultTimeout(2200)
 await t.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:async v=>window.test=v}}))
 for(const n of ['index.html','claude.html','xray.html','desktop.html','payment.html']){
 await t.goto(pathToFileURL(process.cwd()+'/docs/'+n).href)
 assert.equal(await t.locator('h1').count(),1)
 JSON.parse(await t.locator('script[type="application/ld+json"]').textContent())
 for(const l of await t.locator('a').evaluateAll(a=>a.map(x=>x.href)))if(l.startsWith('file:')){
 const u=new URL(l);assert.ok(fs.existsSync(fileURLToPath(u)),l);if(u.hash)assert.ok(fs.readFileSync(fileURLToPath(u),'utf8').includes('id="'+u.hash.slice(1)+'"'),l)
 }
 for(const width of [1280,768,375,320]){
 await t.setViewportSize({width,height:800})
 assert.ok(await t.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),n+width)
 }
 assert.equal(await t.locator('meta[name=robots]').getAttribute('content'),'index,follow')
 assert.equal(await t.locator('a[download]').count(),0)
 assert.ok(await t.evaluate(()=>[...document.images].every(x=>x.naturalWidth>0)))
 if(n==='xray.html'){
 await t.locator('.calc input').last().fill('100')
 assert.ok((await t.locator('output').innerText()).replace(/\s/g,'').includes('1920'))
 }
 if(['claude.html','xray.html'].includes(n)){
 const vpn=n==='xray.html'
 if(!vpn) assert.deepEqual(await t.locator('article h2[id],article h3[id]').evaluateAll(nodes=>nodes.map(e=>e.id)),['phone','server','google','login','card','code'])
 const content=await t.locator('main').innerText()
 assert.ok(!content.includes(vpn?'Claude':'Happ'))
 await t.locator('.landing .btn').click()
 assert.equal(new URL(t.url()).hash,vpn?'#s1':'#phone')
 }
 console.log(n,'OK')
 }
 }finally{await b.close()}
})().catch(err=>{console.log(err.message.slice(0,200));process.exitCode=1})
