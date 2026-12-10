const {test,expect}=require('@playwright/test');
test('municipal selection',async({page})=>{
  await page.goto('/web/index.html');
  await page.locator('button[data-number="24"]').click();
  await expect(page.locator('#selection')).toHaveText('DEMO-R001-24');
});
test('citizen lookup',async({page})=>{
  await page.goto('/citizen/index.html');
  await page.locator('#code').fill('DEMO-R001-24');
  await page.locator('button').click();
  await expect(page.locator('#result')).toContainText('Non officielle');
  await page.locator('#code').fill('unknown');
  await page.locator('button').click();
  await expect(page.locator('#result')).toContainText('Aucun résultat');
});
