import hashlib,os,subprocess,collections,sys
root='_carnet_hark'
def md5(p): return hashlib.md5(open(p,'rb').read()).hexdigest()
files=[]
for d,_,fs in os.walk(root):
    for f in fs:
        if f.startswith('Carnet_de_gout'): continue
        p=os.path.join(d,f)
        if '__pycache__' in p: continue
        files.append(p)
h=collections.defaultdict(list)
for p in files: h[md5(p)].append(p)
objs={}
for line in open('/tmp/allobj.txt'):
    parts=line.rstrip('\n').split(' ',1)
    objs.setdefault(parts[0], parts[1] if len(parts)>1 else '')
pref=sys.argv[1]
uniq=0; dup=0; rows=[]
for p in sorted(f for f in files if f.startswith(pref)):
    others=[q for q in h[md5(p)] if not q.startswith(pref)]
    blob=subprocess.check_output(['git','hash-object',p]).decode().strip()
    # other paths in history having same blob
    hist=objs.get(blob,'')
    rows.append((p,os.path.getsize(p),others[:2],hist))
for p,s,o,hi in rows:
    print(f"{s}\t{p}\t{'COPIE: '+';'.join(o) if o else 'UNIQUE (arbre)'}\thist:{hi}")
