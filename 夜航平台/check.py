from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True);t=b.new_page(viewport={'width':1440,'height':960});err=[];t.on('pageerror',lambda e:err.append(str(e)));t.set_default_timeout(3500);t.goto((p/'index.html').as_uri());t.click('[data-view=overview]');t.wait_for_function('document.querySelector("#orders").textContent==="15,804"');t.screenshot(path=p/'preview.png',full_page=True);print(t.locator('#coverage').inner_text(),t.locator('#ratio').inner_text());t.click('#prev');t.wait_for_function('document.querySelector("#orders").textContent==="8,530"');t.click('#compare');t.click('#play');t.click('#speed');t.click('#play');t.click('#spin');print('frames',t.evaluate('''async()=>{let a=[];for(let i=0;i<32;i++)a.push(await new Promise(requestAnimationFrame));return Math.round(31000/(a.at(-1)-a[0]))}'''));t.click('#reset');t.select_option('#date','2025-01-02');t.click('#peak');t.click('#about');t.click('#close');t.click('#toPolicy');t.locator('#modes button').nth(1).click();t.click('#baseline');assert '77.47' in t.inner_text('#result');t.locator('#modes button').nth(2).click();t.click('#baseline');assert '18.06' in t.inner_text('#result');t.locator('#price').fill('12');print(t.inner_text('#verdict'))
 for w in [390,768,1280]:
  t.set_viewport_size({'width':w,'height':860})
  for name in ['overview','flow','policies']:
   t.click('[data-view='+name+']');assert t.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,name)
   if name=='flow':t.locator('.outputs button').last.click()
 print('errors',err);assert not err;b.close()
