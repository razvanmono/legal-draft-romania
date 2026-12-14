#!/usr/bin/env python3
"""Verifică trimiterile la articole din SKILL.md și README față de citabile.json.
Rulare: python3 -I verifica_trimiteri.py <legal-ro> <citabile.json>"""
import json, re, sys, glob, os
root, cit = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
NAMED = [
 (r'Codul(?:ui)? civil|C\. ?civ\.', 'lege/2009/287'),
 (r'Codul(?:ui)? de procedură civilă|C\. ?pr\. ?civ\.', 'lege/2010/134'),
 (r'Codul(?:ui)? muncii', 'lege/2003/53'),
 (r'Codul(?:ui)? penal|C\. ?pen\.', 'lege/2009/286'),
 (r'Codul(?:ui)? de procedură penală|C\. ?pr\. ?pen\.', 'lege/2010/135'),
 (r'Codul(?:ui)? de procedură fiscală|C\. ?pr\. ?fisc(?:ală|\.)|C\. ?proc\. ?fisc(?:ală|\.)', 'lege/2015/207'),
 (r'GDPR|Regulamentul(?:ui)? \(UE\) 2016/679|RGPD', 'ue/regulament/2016/679'),
 (r'eIDAS|Regulamentul(?:ui)? \(UE\) nr\. 910/2014', 'ue/regulament/2014/910'),
]
GEN = re.compile(r'(Legea|Legii|OUG|OG|Ordonanța de urgență a Guvernului|Ordonanța Guvernului)(?: [a-zăâîșț]+)? (?:nr\. ?)?(\d+)/(\d{4})')
KIND = {'Legea':'lege','Legii':'lege','OUG':'oug','OG':'og','Ordonanța de urgență a Guvernului':'oug','Ordonanța Guvernului':'og'}
ART = re.compile(r'\bart(?:\.|icolul(?:ui)?|icolele)\s*((?:[IVX]+\b|\d[\d.]*(?:\^\d+)?)(?:\s*(?:,|și|–|-|—)\s*(?:art\.\s*)?\d[\d.]*(?:\^\d+)?)*)')
def acts_in(line):
    out = []
    for rx, act in NAMED:
        for m in re.finditer(rx, line): out.append((m.start(), act))
    for m in GEN.finditer(line): out.append((m.start(), f"{KIND[m.group(1)]}/{m.group(3)}/{m.group(2)}"))
    return sorted(out)
def expand(spec):
    spec = spec.replace('art.', '')
    nums = []
    parts = re.split(r'\s*(?:,|și)\s*', spec)
    for p in parts:
        r = re.split(r'\s*(?:–|—|-)\s*', p.strip())
        r = [x.strip().rstrip('.') for x in r if x.strip()]
        if not r: continue
        if len(r) == 2 and '^' not in r[0] and '^' not in r[1] and not re.match(r'^[IVX]+$', r[0]):
            a, b = int(r[0].replace('.', '')), int(r[1].replace('.', ''))
            nums += [str(x) for x in range(a, b + 1)] if 0 < b - a < 60 else [str(a), str(b)]
        else:
            nums += [x.replace('.', '').replace('^', '-') for x in r]
    return nums
ROMAN = {'I':'1','II':'2','III':'3','IV':'4','V':'5','VI':'6'}
bad = unres = ok = 0
files = sorted(glob.glob(os.path.join(root, 'skills/*/SKILL.md'))) + [os.path.join(root, 'README.md')]
for f in files:
    skill = os.path.basename(os.path.dirname(f)) if f.endswith('SKILL.md') else 'legislatie-ro'
    have = {}
    for c in cit[skill]: have.setdefault(c['act'], set()).add(c['art'])
    last_act = None; recent = []
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        acts = acts_in(line)
        for m in ART.finditer(line):
            after = [a for p, a in acts if p > m.start()]
            before = [a for p, a in acts if p < m.start()]
            # actul de după trimitere, dacă e aproape; altfel cel dinainte din rând; altfel ultimul act văzut
            nxt = next((x.start() for x in ART.finditer(line) if x.start() > m.end()), 10**9)
            near = [a for p, a in acts if 0 <= p - m.end() < 90 and p < nxt]
            bpos = [(m.start() - p, a) for p, a in acts if p < m.start()]
            apos = [(p - m.end(), a) for p, a in acts if 0 <= p - m.end() < 90 and p < nxt]
            if apos and bpos:
                # „art. 5 din Legea X" (actul imediat după) bate actul dinainte; altfel câștigă cel mai apropiat
                act = apos[0][1] if apos[0][0] <= 12 or apos[0][0] < min(bpos)[0] - 25 else min(bpos)[1]
            else:
                act = near[0] if near else (before[-1] if before else (after[0] if after else last_act))
            ctx = set(a for _, a in acts) | set(a for r in recent for a in r)
            for n in expand(m.group(1)):
                n = ROMAN.get(n, n)
                if n.isdigit() and int(n) > 999 and not (apos and apos[0][0] <= 12):
                    for code in ('lege/2009/287', 'lege/2010/134'):
                        if n in have.get(code, ()): act = code; break
                if not (apos and apos[0][0] <= 12) and act is not None and n not in have.get(act, ()):
                    alt = [a for a in ctx if n in have.get(a, ())]
                    if alt: act = alt[0]
                if act is None:
                    unres += 1; print(f"NEREZOLVAT {os.path.relpath(f, root)}:{i} art. {n} :: {line.strip()[:110]}")
                elif n in have.get(act, ()): ok += 1
                else:
                    bad += 1; print(f"LIPSĂ {os.path.relpath(f, root)}:{i} art. {n} din {act} :: {line.strip()[:110]}")
        if acts: last_act = acts[-1][1]
        recent.append([a for _, a in acts]); recent[:] = recent[-14:]
print(f"trimiteri confirmate: {ok} · lipsă din extrase: {bad} · nerezolvate: {unres}")
