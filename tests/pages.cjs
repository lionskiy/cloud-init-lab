const {chromium}=require('playwright');
const fs=require('node:fs'),assert=require('node:assert/strict');
const {pathToFileURL,fileURLToPath}=require('node:url');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});
 try {
 const tab=await browser.newPage();
 await tab.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>window.copied=t}}));
 const root=path.resolve(__dirname,'../docs');
 for (const id of ['index','xray','wireguard','desktop','payment','testing']){
   const url=pathToFileURL(path.join(root,id+'.html'));
   await tab.goto(url.href);
   assert.equal(await tab.locator('h1').count(),1);
   for(const width of [1250,800,375,320]){
     await tab.setViewportSize({width,height:860});
     assert.ok(await tab.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),id+' '+width);
     if(process.env.PREVIEW && id==='index' && [1250,375].includes(width))
       await tab.screenshot({fullPage:true,path:path.join(process.env.PREVIEW,'landing-'+width+'.png')});
   }
   for(const ref of await tab.locator('a[href]').evaluateAll(nodes=>nodes.map(n=>n.getAttribute('href')))){
     if(ref.startsWith('https://'))continue;
     const target=new URL(ref,url);
     const data=fs.readFileSync(fileURLToPath(target),'utf8');
     if(target.hash)assert.ok(data.includes('id="'+target.hash.slice(1)+'"'),ref);
   }
   if(id==='wireguard'||id==='desktop'){
     await tab.click('#install button',{timeout:3000});
     assert.equal(await tab.evaluate(()=>window.copied),fs.readFileSync(path.join(root,id+'.yaml'),'utf8'));
   }
   await tab.click('nav a[href="index.html#help"]');
   await tab.waitForSelector('#help',{timeout:2500});
   for (const summary of await tab.locator('#help summary').all()){
     await summary.click();
     assert.equal(await tab.locator('#help details[open]').count(),1);
   }
   console.log(id+' OK');
 }
 }finally{await browser.close()}
})().catch(err=>{console.error(err.message.slice(0,320));process.exit(1)});
