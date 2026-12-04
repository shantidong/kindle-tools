import urllib.request, urllib.parse, json, time, re, os
proxy = urllib.request.ProxyHandler({'https':'http://127.0.0.1:54888','http':'http://127.0.0.1:54888'})
opener = urllib.request.build_opener(proxy)
UA={'User-Agent':'ebookfetch/1.0'}
def api(p, retries=6):
    p['format']='json'
    req=urllib.request.Request('https://zh.wikisource.org/w/api.php?'+urllib.parse.urlencode(p),headers=UA)
    for i in range(retries):
        try: return json.loads(opener.open(req,timeout=60).read().decode('utf-8'))
        except Exception:
            if i==retries-1: raise
            time.sleep(0.8*(i+1))
def clean(wt):
    for pat,rep in [
        (r'\{\{Novel\|[^\n]*\}\}',''),(r'\{\{YL\|(\d+)\}\}',r'\1年'),
        (r'\{-[^-]*-\}',''),(r'\{\{[^{}|]*\|([^{}|]*)\}\}',r'\1'),
        (r'\{\{[^{}]*\}\}',''),(r'<!--.*?-->',''),
        (r'\[\[([^\]|]*)\|([^\]]*)\]\]',r'\2'),(r'\[\[([^\]]*)\]\]',r'\1'),
        (r'^[a-z]{2,3}:[^\n]*$',''),(r'^100%\s*$',''),(r'^----+\s*$','')]:
        wt=re.sub(pat,rep,wt,flags=re.M)
    wt=wt.replace("'''",'').replace("''",'')
    wt=re.sub(r'^:+','　　',wt,flags=re.M)
    wt=re.sub(r'\n{3,}','\n\n',wt)
    return wt.strip()
def get_all(book):
    # 一次列出全部章节
    r=api({'action':'query','list':'allpages','apprefix':book,'apnamespace':0,'aplimit':500})
    ch=[p['title'] for p in r.get('query',{}).get('allpages',[]) if p['title'].startswith(book+'/') and re.search(r'\d',p['title'].split('/')[-1])]
    def key(t):
        m=re.search(r'(\d+)',t.split('/')[-1]); return int(m.group(1)) if m else 0
    return sorted(ch,key=key)
def fetch_book(book,name):
    out=f'ebooks_out/{name}.txt'
    if os.path.exists(out) and os.path.getsize(out)>100000:
        print(f'[{name}] 已有，跳过',flush=True); return
    ch=get_all(book)
    print(f'[{book}] {len(ch)}章',flush=True)
    parts=[name+'\n\n']; got=0
    for i in range(0,len(ch),100):  # 一次100页
        batch=ch[i:i+100]
        try:
            r=api({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':'|'.join(batch)})
            for pid,p in r.get('query',{}).get('pages',{}).items():
                try:
                    txt=clean(p['revisions'][0]['slots']['main']['*'])
                    if len(txt)>20: parts.append('\n\n'+txt+'\n'); got+=1
                except: pass
        except Exception as e: print(f'  批次失败 {str(e)[:40]}',flush=True)
        time.sleep(0.15)
    open(out,'w',encoding='utf-8').write(''.join(parts))
    print(f'[{name}] 完成 {got}/{len(ch)} {os.path.getsize(out)//1024}KB',flush=True)
# 补充书单：之前抓完的跳过，新增一批
MORE=[('儒林外史','儒林外史'),('兒女英雄傳','儿女英雄传'),('官場現形記','官场现形记'),
('孽海花','孽海花'),('海上花列傳','海上花列传'),('水滸傳','水浒传'),
('史記','史记'),('資治通鑑','资治通鉴'),('漢書','汉书'),('後漢書','后汉书'),
('三國志','三国志'),('左傳','左传'),('國語','国语'),('戰國策','战国策'),
('唐詩三百首','唐诗三百首'),('宋詞三百首','宋词三百首'),('古文觀止','古文观止'),
('世說新語','世说新语'),('搜索','搜神记'),('博物志','博物志'),('封神','封神'),
('西廂記','西厢记'),('牡丹亭','牡丹亭'),('桃花扇','桃花扇'),('長生殿','长生殿')]
for b,n in MORE:
    try: fetch_book(b,n)
    except Exception as e: print(f'[{b}] 失败 {str(e)[:50]}',flush=True)
print('=== TURBO DONE ===',flush=True)
