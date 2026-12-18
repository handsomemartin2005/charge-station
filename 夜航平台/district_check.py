from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True);t=b.new_page(viewport={'width':1440,'height':980});err=[];t.on('pageerror',lambda e:err.append(str(e)));t.set_default_timeout(3000);t.goto((p/'index.html').as_uri());print(err,flush=True);t.wait_for_function('document.querySelectorAll("#districtList button").length===16');print(t.inner_text('#ledger'),t.inner_text('#effects'));t.click('#geoAfter');t.locator('.mapgrid').screenshot(path=p/'district-preview.png');print(t.evaluate('[labelsD.length,modelD.diff,modelD.n]'));assert t.evaluate('modelD.diff[2]===-modelD.n && modelD.parts.every(a=>modelD.diff[a.i]===a.n) && totalD(modelD.diff)===0');t.click('#temporal');t.click('#temporal');t.click('#geo22');assert t.evaluate('modelD.diff[2]===modelD.transfer[23] && totalD(modelD.sim.flat())===totalD(modelD.base.flat())');t.click('#geoBefore');t.select_option('#method','1');t.select_option('#geoDate','2025-01-02');t.click('#gridMode');t.click('#extent');t.click('#recenter');t.click('#geoPlay');t.click('#geoPlay');t.click('[data-view=policies]');t.click('#showGeo');t.click('#spatial');t.click('#geoBefore');
 for w in [390,768,1280]:
  t.set_viewport_size({'width':w,'height':960});t.click('#recenter');print(w,t.evaluate('[document.documentElement.scrollWidth-innerWidth,labelsD.length]'));assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 print('errors',err);assert not err;b.close()
