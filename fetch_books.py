import urllib.request, urllib.parse, json, time, re, os, sys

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
            time.sleep(1.2*(i+1))

def clean_wikitext(wt):
    # 去掉 Novel 导航模板
    wt = re.sub(r'\{\{Novel\|[^\n]*\}\}', '', wt)
    # 展开常见模板
    wt = re.sub(r'\{\{YL\|(\d+)\}\}', r'\1年', wt)
    wt = re.sub(r'\{\{[^{}|]*\|([^{}|]*)\}\}', r'\1', wt)
    wt = re.sub(r'\{\{[^{}]*\}\}', '', wt)
    # 去掉 HTML 注释
    wt = re.sub(r'<!--.*?-->', '', wt, flags=re.S)
    # 去掉引用/链接标记 [[a|b]] -> b, [[a]] -> a
    wt = re.sub(r'\[\[([^\]|]*)\|([^\]]*)\]\]', r'\2', wt)
    wt = re.sub(r'\[\[([^\]]*)\]\]', r'\1', wt)
    # 去掉加粗斜体
    wt = wt.replace("'''",'').replace("''",'')
    # 冒号缩进 -> 保留文字
    wt = re.sub(r'^:+', '　　', wt, flags=re.M)
    # 去掉水平线
    wt = re.sub(r'^----+\s*$', '', wt, flags=re.M)
    # 折叠多余空行
    wt = re.sub(r'\n{3,}', '\n\n', wt)
    return wt.strip()

def get_chapters(book):
    r=api({'action':'query','list':'allpages','apprefix':book,'apnamespace':0,'aplimit':500})
    pages=[p['title'] for p in r.get('query',{}).get('allpages',[])]
    # 章节 = book/ 开头，且排除序/凡例/目录等杂项但保留正文回目
    ch=[p for p in pages if p.startswith(book+'/')]
    def key(t):
        m=re.search(r'(\d+)', t.split('/')[-1])
        return int(m.group(1)) if m else 0
    return sorted(ch, key=key)

def fetch_book(book, outpath, max_ch=None):
    chapters=get_chapters(book)
    if max_ch: chapters=chapters[:max_ch]
    print(f'[{book}] 共 {len(chapters)} 章节', flush=True)
    parts=[f'{book}\n\n']
    ok=0; fail=0
    for idx,title in enumerate(chapters):
        try:
            r=api({'action':'parse','page':title,'prop':'wikitext'})
            wt=r.get('parse',{}).get('wikitext',{}).get('*','')
            txt=clean_wikitext(wt)
            if len(txt)>30:
                parts.append('\n\n'+txt+'\n')
                ok+=1
        except Exception as e:
            fail+=1
        if (idx+1)%20==0: print(f'  {idx+1}/{len(chapters)} ok={ok} fail={fail}', flush=True)
        time.sleep(0.15)
    content=''.join(parts)
    with open(outpath,'w',encoding='utf-8') as f: f.write(content)
    print(f'[{book}] 完成: {ok}章成功, {fail}章失败, {len(content)}字符 -> {outpath}', flush=True)
    return len(content)

if __name__=='__main__':
    outdir='ebooks_out'
    os.makedirs(outdir,exist_ok=True)
    # 验证模式：3本，每本前10章
    test=[('三國演義','三国演义'),('西遊記','西游记'),('三俠五義','三侠五义')]
    for book,name in test:
        fetch_book(book, f'{outdir}/{name}.txt', max_ch=10)
