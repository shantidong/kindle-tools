import urllib.request, urllib.parse, json, time, os, socket

def find_proxy():
    for k in ['HTTPS_PROXY','https_proxy','ALL_PROXY','all_proxy','HTTP_PROXY','http_proxy']:
        v=os.environ.get(k)
        if v: return v
    for p in [54888,49883,7890,10809,1080,8080,7897,33210]:
        s=socket.socket(); s.settimeout(0.2)
        try:
            s.connect(('127.0.0.1',p)); s.close()
            return f'http://127.0.0.1:{p}'
        except: pass
    return None

proxy=find_proxy()
print('代理:',proxy,flush=True)
opener=urllib.request.build_opener(urllib.request.ProxyHandler({'https':proxy,'http':proxy}))
UA={'User-Agent':'ebookfetch/1.0'}

def api(p,retries=5):
    p['format']='json'
    req=urllib.request.Request('https://zh.wikisource.org/w/api.php?'+urllib.parse.urlencode(p),headers=UA)
    for i in range(retries):
        try: return json.loads(opener.open(req,timeout=40).read().decode('utf-8'))
        except Exception:
            if i==retries-1: raise
            time.sleep(0.8*(i+1))

books=['水滸傳','儒林外史','兒女英雄傳','官場現形記','海上花列傳','二十年目睹之怪現狀',
'蕩寇志','水滸後傳','說岳全傳','楊家將演義','七俠五義','小五義','彭公案','包公案',
'閱微草堂筆記','子不語','喻世明言','警世通言','醒世恆言','初刻拍案驚奇','二刻拍案驚奇',
'醒世姻緣傳','歧路燈','野叟曝言','品花寶鑑','花月痕','文明小史','活地獄','痛史','恨海',
'後西遊記','東遊記','南遊記','北遊記','西漢演義','東漢演義','明史演義','清史演義',
'隋唐演義','五代史演義','宋史演義','元史演義','霸王別姬','水滸傳','三國志演義','紅樓夢']
for b in books:
    try:
        r=api({'action':'query','list':'allpages','apprefix':b,'apnamespace':0,'aplimit':500})
        pages=[p['title'] for p in r.get('query',{}).get('allpages',[])]
        ch=[p for p in pages if p.startswith(b+'/')]
        print(f'{b}: {len(ch)}子页 | {ch[:2]}',flush=True)
    except Exception as e:
        print(f'{b}: 失败 {str(e)[:40]}',flush=True)
    time.sleep(0.15)
