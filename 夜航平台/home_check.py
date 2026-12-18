from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path=Path.home()/'AppData/Local/ms-playwright/chromium_headless_shell-1187/chrome-win/headless_shell.exe');t=b.new_page();t.set_default_timeout(2800);err=[];t.on('pageerror',lambda e: (err.append(str(e)),print(e.stack[:450])));t.goto((p/'index.html').as_uri())
 for w,h in [(1440,900),(390,844),(1024,768),(768,1024),(1280,720)]:
  t.set_viewport_size({'width':w,'height':h});t.wait_for_timeout(1200);t.screenshot(path=p/f'home-{w}.png',full_page=True);print(w,t.evaluate('[view,document.documentElement.scrollWidth,document.body.scrollHeight]'))
  for v in ['overview','flow','lab','strategy','policies','mapview','stationAtlas']:
   t.click('[data-view='+v+']');assert t.evaluate('view')==('lab' if v=='strategy' else v);assert t.locator('[data-view='+v+']').evaluate('b=>b.classList.contains("active")'),v
   if t.evaluate('document.documentElement.scrollWidth>innerWidth'):print('overflow',w,v)
   t.click('#launchHome');assert t.is_visible('#home')
 t.click('#switchTilt');t.click('#playCase');t.click('#launchHome');t.click('#explore');t.click('#launchHome');t.goto((p/'demo.html').as_uri());assert t.is_visible('#story');t.click('#launchHome');t.wait_for_selector('#home');assert not err,err

