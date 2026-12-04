import urllib.request, urllib.parse, json, base64, os, time
px=urllib.request.getproxies().get('https')
op=urllib.request.build_opener(urllib.request.ProxyHandler({'https':px,'http':px}))

with open('mobi_list.txt',encoding='utf-8') as f:
    allfiles=[l.strip() for l in f if l.strip()]
keywords=['傲慢与偏见','巴黎圣母院','悲惨世界','基督山伯爵','呼啸山庄','福尔摩斯探案全集',
          '政府论','国富论','二十四史','二十年目睹之怪现状','老残游记','安徒生童话',
          '第二次世界大战回忆录','一九八四','动物庄园']
targets=[f for f in allfiles if any(k in f for k in keywords)]
outdir='G:/documents'
print('待下载:',len(targets),flush=True)
ok=0; fail=[]
for f in targets:
    name=os.path.basename(f)
    url='https://api.github.com/repos/alphadl/mobi_ebooks/contents/'+urllib.parse.quote(f,safe='/')
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/vnd.github+json'})
        raw=b''
        for _ in range(30):
            chunk=op.open(req,timeout=60).read()  # 重试整体
            raw=chunk; break
        j=json.loads(raw.decode('utf-8'))
        if j.get('encoding')=='base64':
            data=base64.b64decode(j['content'])
        else:
            fail.append(name); continue
        if len(data)<1000: raise Exception('too small')
        with open(os.path.join(outdir,name),'wb') as o: o.write(data)
        print(f'  OK  {name}  ({len(data)//1024} KB)',flush=True)
        ok+=1
    except Exception as e:
        print(f'  FAIL {name}  {str(e)[:50]}',flush=True)
        fail.append(name)
    time.sleep(0.3)
print(f'成功 {ok}/{len(targets)}',flush=True)
