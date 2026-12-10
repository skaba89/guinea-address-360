const {test,expect}=require('@playwright/test');
test('enterprise navigation',async({page})=>{
 await page.goto('/web/hub.html');
 await expect(page.getByRole('heading',{name:'Votre espace territorial'})).toBeVisible();
 await expect(page.locator('[data-metric="road"]')).toHaveText('1');
 await page.getByRole('link',{name:'Studio cartographique'}).click();
 await expect(page.getByRole('heading',{name:'Studio territorial'})).toBeVisible();
});
