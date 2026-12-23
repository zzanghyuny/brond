import http.server,threading,os
from playwright.sync_api import sync_playwright
R='/home/claude/work/gonggong'
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=R,**k)
    def log_message(s,*a): pass
def start(port):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
    p=sync_playwright().start(); px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    c=p.chromium.launch_persistent_context(f'/tmp/ggprof{port}',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy={'server':px,'bypass':'127.0.0.1'} if px else None,viewport={'width':1700,'height':1920},device_scale_factor=1)
    g=c.new_page(); g.on('console',lambda m:print('C',m.text[:220]) if 'GPU stall' not in m.text else None); g.goto(f'http://127.0.0.1:{port}/page.html')
    g.evaluate("Object.defineProperty(window,'devicePixelRatio',{value:2})")
    print('load',g.evaluate('T=>mkMap(T)',open('/home/claude/hub/token').read().strip())); return p,c,g
