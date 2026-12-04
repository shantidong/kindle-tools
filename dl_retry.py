import urllib.request, urllib.parse, os, time
px=urllib.request.getproxies().get('https')
op=urllib.request.build_opener(urllib.request.ProxyHandler({'https':px,'http':px}))

with open('mobi_list.txt',encoding='utf-8') as f:
    allfiles=[l.strip() for l in f if l.strip()]
keywords=['傲慢与偏见','巴黎圣母院','悲惨世界','基督山伯爵','呼啸山庄','福尔摩斯探案全集',
          '国富论','二十四史','二十年目睹之怪现状','安徒生童话','第二次世界大战回忆录','一九八四']
targets=[f for f in allfiles if any(k in f for k in keywords)]
outdir='G:/documents'

def dl(f):
    # raw media type: 返回原始字节而非 base64 JSON，体积减半
    u='https://api.github.com/repos/alphadl/mobi_ebooks/contents/'+urllib.parse.quote(f,safe='/')
    req=urllib.request.Request(u,headers={
        'User-Agent':'Mozilla/5.0',
        'Accept':'application/vnd.github.raw+json'})
    r=op.open(req,timeout=60)
    buf=bytearray()
    while True:
        try: c=r.read(65536)
        except Exception: break   # 代理断流，保留已收到的
        if not c: break
        buf+=c
    return bytes(buf)

ok=0
for f in targets:
    name=os.path.basename(f); dest=os.path.join(outdir,name)
    if os.path.exists(dest) and os.path.getsize(dest)>100000:
        print('  已有,跳过',name,flush=True); continue
    data=None
    for attempt in range(3):
        try:
            d=dl(f)
            if len(d)>100000 and d[:2]==b'PK' or (len(d)>100000 and d[:4] in (b'BOOK',b'\x00\x00\x00\x00')):
                data=d; break
            elif len(d)>100000:
                data=d; break
        except Exception: pass
        time.sleep(0.5)
    if data:
        with open(dest,'wb') as o: o.write(data)
        print(f'  OK  {name} ({len(data)//1024} KB)',flush=True); ok+=1
    else:
        print(f'  FAIL {name}',flush=True)
print('本轮成功:',ok,flush=True)
