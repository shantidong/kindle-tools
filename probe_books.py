import urllib.request, urllib.parse, json, time, re
proxy = urllib.request.ProxyHandler({'https':'http://127.0.0.1:54888','http':'http://127.0.0.1:54888'})
opener = urllib.request.build_opener(proxy)
UA = {'User-Agent':'ebookfetch/1.0 (educational)'}
def api(params, retries=6):
    params['format']='json'
    u='https://zh.wikisource.org/w/api.php?'+urllib.parse.urlencode(params)
    req=urllib.request.Request(u,headers=UA)
    for i in range(retries):
        try: return json.loads(opener.open(req,timeout=35).read().decode('utf-8'))
        except Exception:
            if i==retries-1: raise
            time.sleep(1.2*(i+1))

# 候选书单：匹配用户口味（历史演义/探险/神魔/世情/公案）
books = ['三國演義','水滸傳','西遊記','紅樓夢','封神演義','聊齋志異','東周列國志',
         '隋唐演義','施公案','三俠五義','兒女英雄傳','老殘遊記','儒林外史',
         '鏡花緣','唐宋傳奇','孽海花','官場現形記','海上花列傳']
for b in books:
    try:
        r=api({'action':'query','list':'allpages','apprefix':b,'apnamespace':0,'aplimit':500})
        pages=[p['title'] for p in r.get('query',{}).get('allpages',[])]
        chapters=[p for p in pages if p.startswith(b+'/')]
        print(f'{b}: 总{len(pages)}页, 章节{len(chapters)}')
        if chapters: print('   例:', chapters[:3])
    except Exception as e:
        print(f'{b}: 失败 {str(e)[:60]}')
    time.sleep(0.4)
