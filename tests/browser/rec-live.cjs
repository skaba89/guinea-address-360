const {chromium}=require('@playwright/test');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch();
 try{
 const context=await browser.newContext();
 const page=await context.newPage();
 await page.goto('http://127.0.0.1:8086/field/capture.html');
 await page.evaluate(async()=>{await navigator.serviceWorker.ready});
 await page.reload();
 await page.waitForFunction(()=>navigator.serviceWorker.controller!==null);
 await context.setOffline(true);
 await page.reload();
 await page.locator('[name=lon]').fill('-12.86');
 await page.locator('[name=lat]').fill('10.06');
 await page.getByRole('button',{name:'Enregistrer localement'}).click();
 await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('enregistré'));
 await context.setOffline(false);
 await page.locator('#token').fill(process.env.GA360_DEMO_TOKEN);
 await page.locator('#sync').click();
 await page.waitForFunction(()=>document.querySelector('#sync-status').textContent.includes('1 synchronisé(s), 0 à réessayer'));
 const {execFileSync}=require('node:child_process');
 const count=execFileSync('docker',['compose','-f','compose.mvp.yml','exec','-T','db','psql','-U','ga360','-d','ga360','-Atc','SELECT count(*) FROM geo.demo_capture'],{encoding:'utf8'}).trim();
 assert.equal(count,'1');
 console.log('Offline browser -> API -> PostGIS verified');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
