from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path.cwd()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True);t=b.new_page(viewport={'width':1440,'height':940});err=[];t.on('pageerror',lambda e:err.append(str(e)));t.set_default_timeout(3000);t.goto((p/'demo.html').as_uri());print('errors',err,flush=True);t.click('#stplay');print(t.inner_text('#stexplain')[:130],flush=True);assert '16,185' in t.inner_text('#stexplain');t.click('#stopen');assert '16,271' in t.inner_text('#predictionDetail');t.click('#streturn');t.keyboard.press('ArrowRight');assert '16,271' in t.inner_text('#stexplain');
 for j in [2,3,4,5,6]:
  t.locator('#ststeps button').nth(j).click();print(j,t.inner_text('#stexplain')[:80],flush=True)
  if j==3:t.locator('#story').screenshot(path=p/'demo-preview.png')
  if j in [3,4,5]:t.locator('.stchoice button').last.click()
  t.click('#stopen');assert t.is_visible('#streturn');t.click('#streturn')
 for w in [390,768,1280]:
  t.set_viewport_size({'width':w,'height':940});t.click('#streset');t.click('#stplay');print(w,t.evaluate('document.documentElement.scrollWidth-innerWidth'));assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 t.goto((p/'index.html').as_uri());assert t.is_visible('#mapview');t.click('#showStory');t.click('#stexit');assert t.is_visible('#mapview');print(err);assert not err;b.close()
