import urllib.request, os, time
px=urllib.request.getproxies().get('https')
op=urllib.request.build_opener(urllib.request.ProxyHandler({'https':px,'http':px}))
url='https://codeload.github.com/alphadl/mobi_ebooks/zip/refs/heads/master'
out='mobi_ebooks_full.zip'
print('开始下载整包 316MB...',flush=True)
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
r=op.open(req,timeout=120)
total=0; last=0
with open(out,'wb') as f:
    while True:
        chunk=r.read(262144)
        if not chunk: break
        f.write(chunk); total+=len(chunk)
        mb=total//1048576
        if mb>last: print(f'  {mb} MB',flush=True); last=mb
sz=os.path.getsize(out)
print(f'下载完成: {sz//1048576} MB',flush=True)
