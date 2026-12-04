import urllib.request, urllib.parse, os, time
px=urllib.request.getproxies().get('https')
op=urllib.request.build_opener(urllib.request.ProxyHandler({'https':px,'http':px}))

# 从仓库真实文件列表里精确匹配的公版书（原著作者逝世>50年，无版权争议）
with open('mobi_list.txt',encoding='utf-8') as f:
    allfiles=[l.strip() for l in f if l.strip()]

keywords=['傲慢与偏见','巴黎圣母院','悲惨世界','基督山伯爵','呼啸山庄','福尔摩斯探案全集',
          '政府论','国富论','二十四史','二十年目睹之怪现状','老残游记','安徒生童话']
targets=[f for f in allfiles if any(k in f for k in keywords)]

base='https://raw.githubusercontent.com/alphadl/mobi_ebooks/master/'
outdir='G:/documents'
print('待下载公版书:',len(targets),flush=True)
ok=0; fail=[]
for f in targets:
    name=os.path.basename(f)
    url=base+urllib.parse.quote(f,safe='/')
    dest=os.path.join(outdir,name)
    try:
        data=op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
        if len(data)<1000: raise Exception('文件过小 %d'%len(data))
        with open(dest,'wb') as o: o.write(data)
        kb=len(data)//1024
        print(f'  OK  {name}  ({kb} KB)',flush=True)
        ok+=1
    except Exception as e:
        print(f'  FAIL {name}  {str(e)[:45]}',flush=True)
        fail.append(name)
    time.sleep(0.2)
print(f'成功 {ok}/{len(targets)}  失败 {len(fail)}',flush=True)
