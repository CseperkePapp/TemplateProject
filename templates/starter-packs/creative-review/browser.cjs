const assert=require('node:assert/strict'),path=require('node:path');
const {chromium}=require(require.resolve('playwright',{paths:[process.cwd(),__dirname,path.join(require('os').homedir(),'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules')]}));
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined});
 try{
 for(const width of [1440,390]){
 const p=await browser.newPage({viewport:{width,height:850}}),errors=[];
 p.setDefaultTimeout(4000);p.on('pageerror',e=>errors.push(e.message));
 await p.route(/^https?:/,r=>r.abort());
 await p.goto(require('url').pathToFileURL(path.resolve(process.argv[2]||path.join(__dirname,'Review.html'))).href);
 const n=await p.locator('article').count();assert(n>0);assert.equal(n,await p.locator('nav a').count());
 for(let i=0;i<n;i++){
 if(width<850)await p.click('#toggle');
 await p.locator('nav a').nth(i).click();
 const a=p.locator('article').nth(i);assert.equal(await p.evaluate(()=>location.hash),'#'+await a.getAttribute('id'));
 for(const g of await a.locator('.gallery').all()){
 const buttons=await g.locator('.tabs button').all();
 for(let j=0;j<buttons.length;j++){
 await buttons[j].click();assert.equal(await g.locator('figure:visible').count(),1);
 assert(await g.locator('figure').nth(j).isVisible());
 }
 await g.locator('.zoom:visible').click();await p.waitForSelector('dialog[open]');await p.keyboard.press('Escape');
 }
 if(await a.locator('summary').count()){await a.locator('summary').click();assert(await a.locator('details[open]').count());await a.locator('summary').click()}
 }
 assert(await p.evaluate(()=>[...document.querySelectorAll('figure img')].every(im=>im.naturalWidth>0)&&document.documentElement.scrollWidth<=innerWidth));
 assert.deepEqual(errors,[]);console.log(width,n,'items OK');await p.close();
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
