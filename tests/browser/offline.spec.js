const {test,expect}=require('@playwright/test');
test('offline capture survives reload and failed sync',async({page,context})=>{
 await page.goto('/field/capture.html');
 await page.evaluate(async()=>{await navigator.serviceWorker.ready;});
 await page.reload();
 await page.waitForFunction(()=>navigator.serviceWorker.controller!==null);
 await context.setOffline(true);
 await page.reload();
 await page.locator('[name=lon]').fill('-12.86');
 await page.locator('[name=lat]').fill('10.06');
 await page.getByRole('button',{name:'Enregistrer localement'}).click();
 await expect(page.locator('#status')).toContainText('enregistré');
 await page.locator('#token').fill('synthetic-test-token');
 await page.locator('#sync').click();
 await expect(page.locator('#sync-status')).toContainText('1 à réessayer');
 await context.setOffline(false);
 await page.route('**/v1/demo/captures',async route=>{
 const d=route.request().postDataJSON();
 await route.fulfill({status:200,json:{id:d.id,status:'created'}});
 });
 await page.locator('#token').fill('synthetic-test-token');
 await page.locator('#sync').click();
 await expect(page.locator('#sync-status')).toContainText('1 synchronisé(s), 0 à réessayer');
});
