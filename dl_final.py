import urllib.request, urllib.parse, os, time
px=urllib.request.getproxies().get('https')
op=urllib.request.build_opener(urllib.request.ProxyHandler({'https':px,'http':px}))

with open('mobi_list.txt',encoding='utf-8') as f:
    allfiles=[l.strip() for l in f if l.strip()]
# 公版书：原著作者逝世>50年，无版权争议
keywords=['傲慢与偏见','巴黎圣母院','悲惨世界','基督山伯爵','呼啸山庄','福尔摩斯探案全集',
          '政府论','国富论','二十四史','二十年目睹之怪现状','安徒生童话',
          '第二次世界大战回忆录','一九八四','动物庄园','彼得·潘','国富论','史记','资治通鉴']
targets=[f for f in allfiles if any(k in f for k in keywords)]
outdir='G:/documents'
MIRRORS=['https://fastly.jsdelivr.net/gh/alphadl/mobi_ebooks@master/',
         'https://ghproxy.net/https://raw.githubusercontent.com/alphadl/mobi_ebooks/master/']
print('待下载公版书:',len(targets),flush=True)
ok=0
for f in targets:
    name=os.path.basename(f); dest=os.path.join(outdir,name)
    if os.path.exists(dest) and os.path.getsize(dest)>100000:
        print('  已有',name,flush=True); continue
    data=None
    for base in MIRRORS:
        u=base+urllib.parse.quote(f,safe='/')
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
            r=op.open(req,timeout=40)
            buf=bytearray()
            while True:
                c=r.read(65536)
                if not c: break
                buf+=c
            if len(buf)>100000: data=bytes(buf); break
        except Exception: pass
    if data:
        with open(dest,'wb') as o: o.write(data)
        print(f'  OK  {name} ({len(data)//1024} KB)',flush=True); ok+=1
    else:
        print(f'  FAIL {name}',flush=True)
print('本轮成功:',ok,flush=True)
