const {test,expect}=require('@playwright/test');
test('workspace links',async({page})=>{
 await page.goto('/web/workspace.html');
 await expect(page.getByRole('heading',{name:'Espace territorial Enterprise'})).toBeVisible();
 await page.getByRole('link',{name:'Accéder',exact:true}).click();
 await expect(page.getByRole('heading',{name:'Connexion municipale'})).toBeVisible();
});
