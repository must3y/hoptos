import subprocess,time,sys,os
PORT=os.environ.get('PORT','8123')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
def go(fn,w=390,h=844,scale=1):
    s=subprocess.Popen(['python3','-m','http.server',PORT,'--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
            c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale,has_touch=True,is_mobile=bool(os.environ.get('HOPTOS_PHONE')))
            pg=c.new_page(); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print('LOG',m.text[:400])); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
            pg.goto('http://localhost:'+PORT+'/index.html',wait_until='domcontentloaded'); pg.wait_for_function('window.HOP',timeout=60000)
            pg.evaluate('HOP.headless=true'); pg.wait_for_timeout(300)
            fn(pg); b.close()
    finally: s.kill()
