import urllib.request, urllib.parse, json, time, re, os

proxy = urllib.request.ProxyHandler({'https':'http://127.0.0.1:54888','http':'http://127.0.0.1:54888'})
opener = urllib.request.build_opener(proxy)
UA = {'User-Agent':'ebookfetch/1.0 (educational)'}

def api(params, retries=6):
    params['format']='json'
    u='https://zh.wikisource.org/w/api.php?'+urllib.parse.urlencode(params)
    req=urllib.request.Request(u,headers=UA)
    for i in range(retries):
        try: return json.loads(opener.open(req,timeout=40).read().decode('utf-8'))
        except Exception:
            if i==retries-1: raise
            time.sleep(1.0*(i+1))

def clean(wt):
    wt = re.sub(r'\{\{Novel\|[^\n]*\}\}', '', wt)
    wt = re.sub(r'\{\{YL\|(\d+)\}\}', r'\1年', wt)
    wt = re.sub(r'\{-[^-]*-\}', '', wt)          # -{ }- 语言标记
    wt = re.sub(r'\{\{[^{}|]*\|([^{}|]*)\}\}', r'\1', wt)
    wt = re.sub(r'\{\{[^{}]*\}\}', '', wt)
    wt = re.sub(r'<!--.*?-->', '', wt, flags=re.S)
    wt = re.sub(r'\[\[([^\]|]*)\|([^\]]*)\]\]', r'\2', wt)
    wt = re.sub(r'\[\[([^\]]*)\]\]', r'\1', wt)
    wt = wt.replace("'''",'').replace("''",'')
    wt = re.sub(r'^:+', '　　', wt, flags=re.M)
    wt = re.sub(r'^----+\s*$', '', wt, flags=re.M)
    # 去掉跨语言链接行 en: vi: 等
    wt = re.sub(r'^[a-z]{2,3}:[^\n]*$', '', wt, flags=re.M)
    # 去掉单独的 100% 进度标记
    wt = re.sub(r'^100%\s*$', '', wt, flags=re.M)
    wt = re.sub(r'\n{3,}', '\n\n', wt)
    return wt.strip()

def get_chapters(book):
    r=api({'action':'query','list':'allpages','apprefix':book,'apnamespace':0,'aplimit':500})
    pages=[p['title'] for p in r.get('query',{}).get('allpages',[])]
    ch=[p for p in pages if p.startswith(book+'/')]
    def key(t):
        m=re.search(r'(\d+)', t.split('/')[-1])
        return int(m.group(1)) if m else 0
    return sorted(ch, key=key)

# 书单：匹配口味 历史演义/神魔探险/公案悬疑/世情
BOOKS = [
    ('三國演義','三国演义'), ('西遊記','西游记'), ('水滸傳','水浒传'),
    ('紅樓夢','红楼梦'), ('封神演義','封神演义'), ('三俠五義','三侠五义'),
    ('施公案','施公案'), ('東周列國志','东周列国志'), ('隋唐演義','隋唐演义'),
    ('聊齋志異','聊斋志异'), ('鏡花緣','镜花缘'), ('老殘遊記','老残游记'),
    ('儒林外史','儒林外史'), ('兒女英雄傳','儿女英雄传'), ('官場現形記','官场现形记'),
    ('孽海花','孽海花'), ('海上花列傳','海上花列传'),
]

outdir='ebooks_out'
progress_file=os.path.join(outdir,'progress.json')
os.makedirs(outdir,exist_ok=True)
progress=json.load(open(progress_file,encoding='utf-8')) if os.path.exists(progress_file) else {}

for book, name in BOOKS:
    outpath=os.path.join(outdir,name+'.txt')
    done=set(progress.get(book,[]))
    try:
        chapters=get_chapters(book)
    except Exception as e:
        print(f'[{book}] 列章节失败: {e}',flush=True); continue
    # 只保留含数字的正文回目（跳过序/凡例/目录等）
    chapters=[c for c in chapters if re.search(r'\d', c.split('/')[-1])]
    print(f'[{book}] {len(chapters)}章, 已完成{len(done)}',flush=True)
    mode='a' if os.path.exists(outpath) and done else 'w'
    with open(outpath, mode, encoding='utf-8') as f:
        if mode=='w': f.write(name+'\n\n')
        for idx,title in enumerate(chapters):
            if title in done: continue
            try:
                r=api({'action':'parse','page':title,'prop':'wikitext'})
                wt=r.get('parse',{}).get('wikitext',{}).get('*','')
                txt=clean(wt)
                if len(txt)>20:
                    f.write('\n\n'+txt+'\n')
                    f.flush()
            except Exception:
                pass
            done.add(title)
            if (idx+1)%30==0:
                progress[book]=sorted(done)
                json.dump(progress,open(progress_file,'w',encoding='utf-8'),ensure_ascii=False)
                print(f'  [{book}] {idx+1}/{len(chapters)}',flush=True)
            time.sleep(0.1)
    progress[book]=sorted(done)
    json.dump(progress,open(progress_file,'w',encoding='utf-8'),ensure_ascii=False)
    sz=os.path.getsize(outpath)//1024
    print(f'[{book}] 完成 {sz}KB',flush=True)

print('=== ALL DONE ===',flush=True)
