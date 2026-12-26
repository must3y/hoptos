import subprocess,time,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
def go(fn,w=390,h=844,scale=1):
    s=subprocess.Popen(['python3','-m','http.server','8123','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
            c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale,has_touch=True,is_mobile=bool(os.environ.get('HOPTOS_PHONE')))
            pg=c.new_page(); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print('LOG',m.text[:400])); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
            import base64
            F=os.environ.get('HOPTOS_FONTS','')
            def css(r):
                if not F: return r.continue_()
                o=''
                for fam,w,fn in [('Bungee',400,'bungee'),('Rubik',500,'rubik'),('Rubik',700,'rubik'),('Rubik',900,'rubik')]:
                    for sub,rng in [('latin-ext','U+0100-0130,U+0132-02BA'),('latin','U+0000-00FF,U+0131,U+2018-2026,U+2190-2193')]:
                        d=base64.b64encode(open(f'{F}/node_modules/@fontsource/{fn}/files/{fn}-{sub}-{w}-normal.woff2','rb').read()).decode()
                        o+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{d});unicode-range:{rng}}}"
                r.fulfill(body=o,content_type='text/css')
            pg.route('**fonts.googleapis.com/**',css)
            pg.goto('http://localhost:8123/index.html',wait_until='domcontentloaded'); pg.wait_for_function('window.HOP',timeout=60000)
            pg.evaluate('HOP.headless=true'); pg.wait_for_timeout(300)
            fn(pg); b.close()
    finally: s.kill()
