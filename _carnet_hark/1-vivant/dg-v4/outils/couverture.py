#!/usr/bin/env python3
"""Contrôle de couverture des micro-fiches (D42).
Vérifie : chaque ancre de coeur/index.txt figure dans carte/couverture-fiches.md (table A) ;
chaque propriétaire est connu ; signale les NON TRIÉ ; liste les fiches prévues encore absentes de coeur/fiches/.
Code 0 = aucune ancre orpheline et aucun NON TRIÉ ; 1 = trou."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
idx = (R/'1-vivant/dg-v4/index.txt').read_text(encoding='utf-8')
cov = (R/'4-archives/v4/couverture-fiches.md').read_text(encoding='utf-8')
FICHES = "brief direction charpente i3-studio sequence-sections donnees-micro typo etats-formulaire techniques media-image atelier-finition identite".split()
AUTRES = {"cœur","porte","oeil.py","refs.py","outil V1.8","NON TRIÉ"}
ancres=set()
for seg in idx.split('|'):
    if '→' not in seg: continue
    cible=seg.split('→',1)[1]
    cible=re.sub(r'\(.*?\)','',cible)
    for a in cible.split(','):
        a=a.strip()
        if not a or a.startswith('test du décor') or a.startswith('cœur §'): continue
        ancres.add(a)
lignes=[l for l in cov.splitlines() if l.startswith('| ') and not l.startswith('|---')]
tableA={}
section=None
proprios=[]
redir=[]  # table R : anciens codes → route actuelle (FICHE#section)
for l in cov.splitlines():
    if l.startswith('## '): section=l[3:4]
    if l.startswith('| ') and not l.startswith('|---'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if c[0] in ('Ancre (code V1.8)','Règle (ligne de tri-v18.md)','Ancien code (index V1.8)'): continue
        if section=='R': redir.append((c[0],c[-1])); continue
        proprios.append((section,c[0],c[-1]))
        if section=='A': tableA[c[0]]=c[-1]
trou=0
# Depuis D50 (index rebranché, 21/12) : une ancre FICHE#section doit exister dans coeur/fiches/ ; une ancre FICHE seule doit être une fiche ; les autres ancres (codes V1.8, outils) restent dans la table A.
def _fiche_ok(a):
    if '#' in a:
        f,sec=a.split('#',1)
        q=R/'1-vivant/dg-v4/fiches'/f'{f}.md'
        return q.exists() and re.search(r'^## '+re.escape(sec)+r'\s*$',q.read_text(encoding='utf-8'),re.M) is not None
    return a in FICHES
orph=[a for a in sorted(ancres) if a not in tableA and not _fiche_ok(a) and not a.endswith('.py') and not a.startswith(('parcours ','scripts/','outils/'))]
for a in orph: print('ANCRE SANS PROPRIÉTAIRE :',a); trou=1
for s,n,p in proprios:
    if p not in FICHES and p not in AUTRES: print('PROPRIÉTAIRE INCONNU :',n,'→',p); trou=1
    if p=='NON TRIÉ': print('NON TRIÉ :',n); trou=1
for n,route in redir:
    for r in re.sub(r'\(.*?\)','',route).split(','):
        r=r.strip()
        if r and not _fiche_ok(r): print('REDIRECTION CASSÉE :',n,'→',r); trou=1
print(f'anciens codes redirigés : {len(redir)}')
d=R/'1-vivant/dg-v4/fiches'
manq=[f for f in FICHES if not (d/f'{f}.md').exists()]
print(f'ancres : {len(ancres)} ; couvertes : {len(ancres)-len(orph)} ; règles tracées : {sum(1 for s,_,_ in proprios if s=="B")}')
print('fiches à écrire :',' '.join(manq) if manq else 'aucune')
sys.exit(trou)
