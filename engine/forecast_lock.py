"""Locks a forecast before a measurement is opened, and scores it once afterwards. Rules: SIMULATION-AND-PROOF.md, section 8.
python3 forecast_lock.py lock forecast.json          refuses an incomplete forecast, writes forecast.lock.json and prints the hash to post
python3 forecast_lock.py score forecast.lock.json measured.json   refuses a changed, late or second scoring, writes forecast.score.json
python3 forecast_lock.py selftest                    plants six kinds of cheating and must refuse each
The post that carries the hash supplies the public time. This program cannot prove that time; a reader checks it at the address in "post"."""
import sys, json, hashlib, os, math, tempfile
from datetime import datetime
from math import comb
NEED=('test','report','sealed_sha256','solver','inputs','grids','opened_before','recall_without_tools','failure_means','quantities')
QNEED=('id','what','unit','at','value','u95','gate','baseline','luck')
def canon(d): return json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def filesha(p):
    with open(p,'rb') as f: return sha(f.read())
def stop(m): raise SystemExit('REFUSED: '+m)
def when(s):
    t=datetime.fromisoformat(s)
    if t.tzinfo is None: stop('time without a zone: '+s)
    return t
def lock(path):
    f=json.load(open(path)); base=os.path.dirname(os.path.abspath(path))
    miss=[k for k in NEED if k not in f or f[k] in ('',None,[],{}) and k not in('opened_before','recall_without_tools')]
    if miss: stop('missing '+', '.join(miss))
    if len(f['sealed_sha256'])!=64: stop('sealed_sha256 must be the hash of the sealed file, given by the keeper')
    if len(f['grids'])<3: stop('three grids or none')
    seen=set()
    for q in f['quantities']:
        miss=[k for k in QNEED if k not in q or q[k] is None]
        if miss: stop(f'{q.get("id")}: missing '+', '.join(miss))
        if q['id'] in seen: stop('twice: '+q['id'])
        seen.add(q['id'])
        if not (q['u95']>0 and q['gate']>0 and 0<q['luck']<1): stop(q['id']+': u95, gate and luck must be positive, luck below one')
    if len(seen)<3: stop('at least three quantities')
    f['input_sha256']={p:filesha(os.path.join(base,p)) for p in f['inputs']}
    d={'forecast':f,'sha256':sha(canon(f))}; out=path.replace('.json','')+'.lock.json'
    if os.path.exists(out): stop('already locked: '+out)
    json.dump(d,open(out,'w'),indent=1,sort_keys=True); print(d['sha256'],len(seen),'quantities',out); return out
def tail(p):
    """chance of at least the counted hits when hit i happens by luck with p[i]"""
    def f(k):
        w=[1.]
        for x in p: w=[(w[j]*(1-x) if j<len(w) else 0)+(w[j-1]*x if j else 0) for j in range(len(w)+1)]
        return sum(w[k:])
    return f
def score(lp,mp):
    d=json.load(open(lp)); m=json.load(open(mp)); f=d['forecast']; out=lp.replace('.lock.json','')+'.score.json'
    if os.path.exists(out): stop('already scored once: '+out)
    if sha(canon(f))!=d['sha256']: stop('the forecast was changed after locking')
    if m.get('posted_sha256')!=d['sha256']: stop('the hash in the public post is another one')
    if m.get('opened_sha256')!=f['sealed_sha256']: stop('the opened file is not the sealed one')
    if not m.get('post','').startswith('https://') or when(m['posted_at'])>=when(m['opened_at']): stop('no public post before the opening')
    ids={q['id'] for q in f['quantities']}
    if set(m['values'])!=ids: stop('scored points differ from locked points: '+', '.join(sorted(set(m['values'])^ids)))
    rows=[]
    for q in f['quantities']:
        D,uD=m['values'][q['id']]; e=q['value']-D; rows.append(dict(id=q['id'],unit=q['unit'],forecast=q['value'],measured=D,miss=e,misses_of_gate=abs(e)/q['gate'],inside=abs(e)<=q['gate'],En=abs(e)/math.hypot(q['u95'],uD),beats_baseline=abs(e)<abs(q['baseline']-D),luck=q['luck'],base_miss=q['baseline']-D))
    rows.sort(key=lambda r:-r['misses_of_gate']); n=len(rows); hits=sum(r['inside'] for r in rows); g={q['id']:q['gate'] for q in f['quantities']}
    rms=lambda k:math.sqrt(sum((r[k]/g[r['id']])**2 for r in rows)/n)
    s=dict(sha256=d['sha256'],hits=hits,of=n,luck_of_as_many=round(tail([r['luck'] for r in rows])(hits),5),skill=round(1-rms('miss')/rms('base_miss'),3) if rms('base_miss') else None,honest_bands=sum(r['En']<=1 for r in rows),rows=rows)
    json.dump(s,open(out,'w'),indent=1); print(f'{hits} of {n} inside the gate; as many by luck {s["luck_of_as_many"]}; skill over the plain formula {s["skill"]}; {s["honest_bands"]} of {n} inside our own band')
    for r in rows: print(f'  {r["id"]:12s} forecast {r["forecast"]:g} measured {r["measured"]:g} {r["unit"]}  {r["misses_of_gate"]:.2f} of the gate  {"in" if r["inside"] else "OUT"}{"" if r["beats_baseline"] else ", plain formula was nearer"}')
    return s
def selftest():
    t=tempfile.mkdtemp(); P=lambda n:os.path.join(t,n); W=lambda n,x:json.dump(x,open(P(n),'w')); seal='a'*64
    W('grid.json',{'cells':1}); q=lambda i,x:dict(id=i,what='trial',unit='bar',at='point '+i,value=x,u95=1.,gate=2.,baseline=x+5,luck=.2)
    F=dict(test='trial',report='https://example.org/r',sealed_sha256=seal,solver='none',inputs=['grid.json'],grids=[1,2,3],opened_before=[],recall_without_tools=[],failure_means='trial',quantities=[q('a',10.),q('b',20.),q('c',30.)])
    ok=0
    def refuse(name,fn):
        nonlocal ok
        try: fn()
        except SystemExit as e: ok+=1; print('  refused as it must:',name,'|',e); return
        print('  NOT REFUSED:',name); sys.exit(1)
    W('bad.json',{**F,'quantities':[{k:x for k,x in q('a',1.).items() if k!='gate'},q('b',2.),q('c',3.)]}); refuse('no gate written',lambda:lock(P('bad.json')))
    W('f.json',F); L=lock(P('f.json')); h=json.load(open(L))['sha256']
    M=dict(post='https://example.org/p',posted_sha256=h,posted_at='2026-12-27T10:00:00+00:00',opened_at='2026-12-27T11:00:00+00:00',opened_sha256=seal,values={'a':[10.5,.5],'b':[20.5,.5],'c':[35.,.5]})
    W('late.json',{**M,'opened_at':'2026-12-27T09:00:00+00:00'}); refuse('opened before posted',lambda:score(L,P('late.json')))
    W('drop.json',{**M,'values':{k:x for k,x in M['values'].items() if k!='c'}}); refuse('the bad point left out',lambda:score(L,P('drop.json')))
    W('other.json',{**M,'opened_sha256':'b'*64}); refuse('another report opened',lambda:score(L,P('other.json')))
    d=json.load(open(L)); d['forecast']['quantities'][2]['value']=35.; W('g.lock.json',d); W('m.json',M); refuse('number changed afterwards',lambda:score(P('g.lock.json'),P('m.json')))
    s=score(L,P('m.json')); refuse('second scoring',lambda:score(L,P('m.json')))
    assert s['hits']==2 and abs(s['luck_of_as_many']-round(3*.04*.8+.008,5))<1e-9 and s['rows'][0]['id']=='c'
    print(ok,'of 6 refused, sums right')
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['lock'] and len(a)==2: lock(a[1])
    elif a[:1]==['score'] and len(a)==3: score(a[1],a[2])
    elif a==['selftest']: selftest()
    else: raise SystemExit(__doc__)
