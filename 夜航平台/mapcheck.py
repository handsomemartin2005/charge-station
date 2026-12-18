from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True);t=b.new_page(viewport={'width':1440,'height':970});err=[];t.on('pageerror',lambda e:err.append(str(e)));t.set_default_timeout(3500);t.goto((p/'index.html').as_uri());print(err);t.wait_for_function('typeof locs!=="undefined" && locs.length>0');print(t.evaluate('[locs.length,routes.length,mw,mh]'));print(t.inner_text('#shiftSummary'));t.wait_for_function('Math.abs(sites[0].score-sites[0].target)<0.1');t.screenshot(path=p/'map-preview.png',full_page=True);t.click('#geoAfter');t.click('#geo22');print(t.inner_text('#geoCount'));t.locator('#share').fill('40');print(t.inner_text('#shiftSummary'));t.click('#extent');t.click('#hotspot');print(t.inner_text('#selection'));t.click('#geoPlay');t.click('#geoPlay');t.click('[data-view=policies]');t.click('#showGeo');assert t.inner_text('#geoClock').startswith('23');print(t.evaluate('afterCurve.reduce((a,b)=>a+b)===baseCurve.reduce((a,b)=>a+b)'))
 for w in [390,768,1280]:
  t.set_viewport_size({'width':w,'height':860})
  for name in ['overview','flow','policies','mapview']:
   t.click('[data-view='+name+']');print(w,name,t.evaluate('document.documentElement.scrollWidth-innerWidth'))
 print('errors',err);b.close()
