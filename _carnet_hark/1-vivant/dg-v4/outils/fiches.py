#!/usr/bin/env python3
"""Contrôle d'une micro-fiche (D42, garde-fous 2, 3, 5, 6).
python3 fiches.py coeur/fiches/brief.md --v18 /tmp/v18
- fidélité : chaque phrase (ou fragment entre « ; ») se retrouve mot pour mot dans V1.8, sinon elle porte (Dxx) ;
- forme : chaque section a Signal, Geste, Condition, Source ; section ≤ 2048 octets ;
- source : chaque fichier cité existe dans V1.8.
Code 0 = propre ; 1 = défaut ; 2 = V1.8 introuvable."""
import re, sys, argparse
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument('fiche'); ap.add_argument('--v18',default='/tmp/v18'); a=ap.parse_args()
v=Path(a.v18)
if not (v/'SKILL.md').exists(): print('V1.8 introuvable :',v); sys.exit(2)
def norm(t):
    t=t.replace('’',"'").replace('`','').replace('**','').replace('\u202f',' ').replace('\u00a0',' ')
    t=re.sub(r'<!--.*?-->','',t)
    t=re.sub(r'^\s*[-*>|]\s*','',t,flags=re.M)
    return re.sub(r'\s+',' ',t).strip().lower()
corpus=norm(' '.join(p.read_text(encoding='utf-8') for p in v.rglob('*.md')))
txt=Path(a.fiche).read_text(encoding='utf-8')
LAB=r'^(\*\*(signal|geste|condition|frontière)\.\*\*|retour si :|\d+\.\s)'
JARGON=['ITER','fast path','parti ','tension','scène','support','foyer','signature','ancrage','réemploi','curatée','RUN_CARD','N/A-JUSTIFIED','NOT-VERIFIED','VISUAL_TARGET']
defauts=0
secs=re.split(r'^## ',txt,flags=re.M)[1:]
for sec in secs:
    nom=sec.splitlines()[0].strip(); b=len(('## '+sec).encode())
    manque=[k for k in ('**Signal.**','**Geste.**','**Condition.**','Source :') if k not in sec]
    print(f'[{nom}] {b} o' + (' — TROP LONG' if b>2048 else '') + (f' — manque {manque}' if manque else ''))
    if b>2048 or manque: defauts+=1
    for src in re.findall(r'((?:design|references|gouvernance|savoir|direction)/[\w/-]+\.md)',sec):
        cand=[v/src, v/'design'/src]
        if not any(c.exists() for c in cand): print('  SOURCE ABSENTE :',src); defauts+=1
    for ligne in sec.splitlines()[1:]:
        if ligne.startswith('Source :') or not ligne.strip(): continue
        l=re.sub(LAB,'',ligne.strip(),flags=re.I).strip()
        l=re.sub(r'([.?!])\s*(\(D\d+[^)]*\))',r' \2\1',l)
        if re.match(r'^Renvois \(D\d+',l): continue
        if ligne.lstrip().startswith('|'):  # tableau : chaque cellule est contrôlée seule
            if re.match(r'^\|[\s|:-]+\|?$',ligne.strip()): continue
            if re.search(r'\(D\d+[^)]*\)',ligne): continue  # ligne marquée : reformulation assumée
            morceaux=[c.strip() for c in ligne.strip().strip('|').split('|')]
        else:
            morceaux=re.split(r'(?<=[.?!])\s+',l)
        for phr in morceaux:
            if re.search(r'\(D\d+[^)]*\)',phr): continue
            for ph in re.split(r'\s;\s',phr):
                ph=ph.strip().rstrip('.;: ')
                if len(ph)<12: continue
                sans_code=re.sub(r'`[^`]*`','',ph)  # les codes (`SUPPORT/...`) ne sont pas du jargon
                for j in JARGON:
                    if re.search(r'(?<![\wÀ-ÿ])'+re.escape(j.strip())+r'(?![\wÀ-ÿ])',sans_code,flags=re.I):
                        print('  JARGON V1.8 :',j,'—',ph[:80]); defauts+=1
                if norm(ph) not in corpus:
                    print('  INTROUVABLE DANS V1.8 :',ph[:110]); defauts+=1
print('défauts :',defauts); sys.exit(1 if defauts else 0)
