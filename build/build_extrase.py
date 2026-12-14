#!/usr/bin/env python3
"""Generează fișierele de referință cu extrase verbatim din corpusul lexifina/romania-law.

Rulare:
  python3 -I build_extrase.py --corpus <corpus> --manifest extrase.json --out <cale>/legal-ro

Scrie doar în <out>/skills/<skill>/references/ (șterse și regenerate la fiecare rulare)
și citabile.json lângă manifest. Corpusul e doar citit și tratat ca date nesigure.
Oprește cu eroare la orice act/articol lipsă din manifest.
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import sys
from pathlib import Path

SAFE_NAME = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ART_KEY = re.compile(r"^\d+(-\d+)*$")
UE_ART_LINE = re.compile(r"^Articolul (\d+)$")
UE_HEADING = re.compile(r"^(CAPITOLUL|TITLUL|SEC[TȚŢ]IUNEA|Sec[tțţ]iunea|Subsec[tțţ]iunea|SUBSEC[TȚŢ]IUNEA)\b")
UE_ANNEX = re.compile(r"^ANEXA\b")

# Nume scurte pentru actele UE (porecla consacrată; restul se deduce din titlu).
UE_NICKNAMES = {
    "2016/679": "Regulamentul (UE) 2016/679 (GDPR)",
    "2014/910": "Regulamentul (UE) nr. 910/2014 (eIDAS)",
    "2008/593": "Regulamentul (CE) nr. 593/2008 (Roma I)",
    "2012/1215": "Regulamentul (UE) nr. 1215/2012 (Bruxelles I bis)",
    "2024/1689": "Regulamentul (UE) 2024/1689 (Legea privind inteligența artificială)",
    "2022/2065": "Regulamentul (UE) 2022/2065 (Legea privind serviciile digitale)",
}

FRESH_UE_PUBLISHED = "publicat în JOUE; modificările ulterioare nu sunt aplicate în corpus"

HDR_DEADLINES = [
    ("area", "Domeniu"), ("what", "Ce"), ("act", "Act"), ("provision", "Dispoziție"),
    ("period", "Termen"), ("runs_from", "Curge de la"), ("note", "Observații"),
    ("version_in_force_from", "Versiunea în vigoare din"),
]
HDR_THRESHOLDS = [
    ("topic", "Subiect"), ("act", "Act"), ("provision", "Dispoziție"),
    ("amounts_lei", "Sume (lei)"), ("percent", "Procent"), ("note", "Observații"),
    ("version_in_force_from", "Versiunea în vigoare din"),
]
HDR_INTEREST = [
    ("from", "De la"), ("to_exclusive", "Până la (exclusiv)"),
    ("bnr_reference_rate_percent", "Rata de referință BNR (%)"),
    ("bnr_rate_valid_from", "Rata BNR valabilă din"),
    ("legal_remuneratory_percent", "Dobânda legală remuneratorie (%)"),
    ("legal_penalty_percent", "Dobânda legală penalizatoare (%)"),
    ("legal_penalty_between_professionals_percent", "Dobânda penalizatoare între profesioniști (%)"),
    ("legal_remuneratory_non_business_percent", "Dobânda remuneratorie, raporturi din afara activității de afaceri (%)"),
    ("legal_penalty_non_business_percent", "Dobânda penalizatoare, raporturi din afara activității de afaceri (%)"),
    ("og_13_2011_version_from", "Versiunea OG 13/2011 în vigoare din"),
]


class BuildError(Exception):
    pass


def read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as e:
        raise BuildError(f"nu pot citi {path}: {e}")


def norm_key(s):
    """'070-1' -> '70-1'; '0126' -> '126'."""
    return "-".join(str(int(p)) for p in s.split("-"))


def art_heading(key):
    return "Art. " + key.replace("-", "^")


def fresh_text(row):
    if row is None:
        return "fără evidență"
    st = row["status"]
    lv = row["last_verified"]
    if st == "current":
        return f"la zi (verificat {lv})"
    if st == "stale":
        return f"verificare veche ({lv})"
    if st == "pending-change":
        s = "ATENȚIE: sursa oficială raportează o modificare nepreluată în corpus"
        if row["change_in_repo"] == "no" and row["newest_change"]:
            s += f" ({row['newest_change']})"
        return s
    if st == "unverified":
        return "neverificat"
    if st == "source-unavailable":
        return "sursa oficială nu răspunde"
    raise BuildError(f"stare de prospețime necunoscută: {st!r}")


def state_ro(status):
    if status == "in force":
        return "în vigoare"
    m = re.fullmatch(r"repealed (\d{4}-\d{2}-\d{2})", status)
    if m:
        return f"ABROGAT la {m.group(1)}"
    if status == "amending act":
        return "în vigoare (act care modifică și alte acte)"
    raise BuildError(f"stare de act necunoscută în acts.json: {status!r}")


def cell(v):
    return (v or "").replace("\r", " ").replace("\n", " ").replace("|", "\\|")


class Corpus:
    def __init__(self, root):
        self.root = Path(root)
        self.acts = {a["path"]: a for a in json.loads(read_text(self.root / "data/acts.json"))["acts"]}
        self.fresh = {}
        for f in sorted(glob.glob(str(self.root / "data/freshness/**/*.csv"), recursive=True)):
            with open(f, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    self.fresh[r["act"]] = r
        self._info = {}
        self._ue_text = {}
        self._dir_index = {}

    def info(self, act):
        """Metadate uniforme: name, dir, state, latest, fresh, link, slug."""
        if act in self._info:
            return self._info[act]
        if act.startswith("ue/"):
            readme = read_text(self.root / act / "README.md").splitlines()
            if not readme or not readme[0].startswith("# "):
                raise BuildError(f"{act}: README fără titlu")
            title = readme[0][2:].strip()
            link = None
            m = re.search(r"<(https://eur-lex[^>]+)>", "\n".join(readme[:5]))
            if m:
                link = m.group(1)
            if not link:
                raise BuildError(f"{act}: lipsește linkul EUR-Lex din README")
            body = "\n".join(readme)
            m = re.search(r"Act id: `([^`]+)`", body)
            if not m:
                raise BuildError(f"{act}: lipsește «Act id» din README")
            slug = m.group(1)
            m = re.search(r"latest in force: (\d{4}-\d{2}-\d{2})", body)
            latest = m.group(1) if m else "?"
            m = re.search(r"^\*\*Status:\*\*\s*(.+)$", body, re.M)
            status = m.group(1).strip() if m else ""
            if "later amendments, if any, are not yet applied" in status:
                state = FRESH_UE_PUBLISHED
            else:
                state = status or "necunoscută"
                sys.stderr.write(f"AVERTISMENT: {act}: rând Status UE neprevăzut, copiat ca atare: {status!r}\n")
            key = "/".join(act.split("/")[2:])
            if key in UE_NICKNAMES:
                name = UE_NICKNAMES[key]
            else:
                pre = re.split(r" al Parlamentului", title, 1)[0]
                nick = re.findall(r"\(([^()]+)\)", title)
                nick = [n for n in nick if not n.startswith("Text cu relevanță")]
                name = f"{pre} ({nick[-1]})" if nick else pre
            info = dict(name=name, dir=act, state=state, latest=latest, link=link, slug=slug, title=title)
        else:
            a = self.acts.get(act)
            if a is None:
                raise BuildError(f"act lipsă din data/acts.json: {act}")
            info = dict(name=a.get("short") or a["title"], dir=act, state=state_ro(a["status"]),
                        latest=a["latest"], link=a["portal"], slug=a["slug"], title=a["title"])
        info["fresh"] = fresh_text(self.fresh.get(info["slug"]))
        info["has_fresh"] = info["slug"] in self.fresh
        self._info[act] = info
        return info

    def _dir_arts(self, act):
        if act not in self._dir_index:
            d = self.root / act
            if not d.is_dir():
                raise BuildError(f"dosar de act lipsă în corpus: {act}")
            idx = {}
            for p in d.iterdir():
                m = re.fullmatch(r"art-(\d+(?:-\d+)*)\.md", p.name)
                if m:
                    idx[norm_key(m.group(1))] = p
            self._dir_index[act] = idx
        return self._dir_index[act]

    def _ue_articles(self, act):
        if act in self._ue_text:
            return self._ue_text[act]
        lines = read_text(self.root / act / "text.md").splitlines()
        starts = []
        for i, ln in enumerate(lines):
            m = UE_ART_LINE.match(ln)
            if m:
                starts.append((i, m.group(1)))
        arts = {}
        for n, (i, key) in enumerate(starts):
            if key in arts:
                raise BuildError(f"{act}: Articolul {key} apare de mai multe ori în text.md")
            end = starts[n + 1][0] if n + 1 < len(starts) else len(lines)
            body = lines[i + 1:end]
            if n + 1 == len(starts):
                for j, ln in enumerate(body):
                    if UE_ANNEX.match(ln):
                        body = body[:j]
                        break
            arts[key] = body
        self._ue_text[act] = arts
        return arts

    def article(self, act, key):
        """Întoarce lista de linii (nevide) ale articolului."""
        if act.startswith("ue/"):
            arts = self._ue_articles(act)
            k = norm_key(key)
            if k not in arts:
                raise BuildError(f"articol lipsă: {act} art. {key}")
            body = list(arts[k])
            while True:
                while body and not body[-1].strip():
                    body.pop()
                if body and UE_HEADING.match(body[-1].strip()):
                    body.pop()
                elif len(body) >= 2 and UE_HEADING.match(body[-2].strip()):
                    body = body[:-2]
                else:
                    break
        else:
            p = self._dir_arts(act).get(norm_key(key))
            if p is None:
                raise BuildError(f"articol lipsă: {act} art. {key}")
            lines = read_text(p).splitlines()
            if not lines or not re.fullmatch(r"# Articolul \S+", lines[0].strip()):
                raise BuildError(f"{p}: prima linie nu e «# Articolul N»")
            body = lines[1:]
        body = [ln for ln in body if ln.strip()]
        if not body:
            raise BuildError(f"articol gol: {act} art. {key}")
        return body


def provenance(manifest):
    c = manifest["corpus"]
    return (f"> Extras cuvânt cu cuvânt din corpusul lexifina/romania-law (commit {c['commit'][:7]}, "
            f"{c['commit_date']}). Sursa oficială: Portalul legislativ al Ministerului Justiției "
            f"(legislatie.just.ro), respectiv EUR-Lex pentru actele UE. Autentic este doar Monitorul "
            f"Oficial, Partea I. Textul poate fi depășit: verifică forma la zi înainte de a te baza pe el "
            f"(starea fiecărui act: `acte.md`).")


def theme_md(corpus, manifest, theme):
    out = [f"# {theme['title']}", "", provenance(manifest), ""]
    for item in theme["items"]:
        inf = corpus.info(item["act"])
        out += [f"## {inf['name']} — `{inf['dir']}`",
                f"Stare: {inf['state']} · ultima versiune în corpus: {inf['latest']} · "
                f"verificare față de sursa oficială: {inf['fresh']} · {inf['link']}", ""]
        for key in item["arts"]:
            body = corpus.article(item["act"], key)
            out += [f"### {art_heading(key)}", "\n\n".join(body), ""]
    return "\n".join(out).rstrip("\n") + "\n"


def acte_md(corpus, manifest, all_acts):
    out = ["# Actele normative folosite de plugin", "", provenance(manifest), "",
           "| Act | Dosar în corpus | Stare | Ultima versiune | Verificare | Sursa oficială |",
           "| --- | --- | --- | --- | --- | --- |"]
    for act in sorted(all_acts):
        i = corpus.info(act)
        out.append("| " + " | ".join(cell(x) for x in (
            i["name"], f"`{i['dir']}`", i["state"], i["latest"], i["fresh"], i["link"])) + " |")
    out += ["", "Dosarul este calea actului în corpus; în conectorul Global law calea completă este "
            "`romania/national/acts/<dosar>/art-NNN.md`.", ""]
    return "\n".join(out)


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as fh:
        r = csv.DictReader(fh)
        return r.fieldnames, list(r)


def table(rows, cols):
    out = ["| " + " | ".join(h for _, h in cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    for r in rows:
        out.append("| " + " | ".join(cell(r.get(k)) for k, _ in cols) + " |")
    return out


def practical_md(corpus, manifest, title, csv_name, cols, extra=None):
    fields, rows = read_csv(corpus.root / "data" / csv_name)
    miss = [k for k, _ in cols if k not in fields]
    if miss:
        raise BuildError(f"{csv_name}: coloane lipsă: {miss}")
    out = [f"# {title}", "", provenance(manifest),
           f"> Tabel din `data/{csv_name}` (toate rândurile; conținutul celulelor este copiat ca în corpus).", ""]
    out += table(rows, cols)
    out.append("")
    if extra:
        out += extra(rows)
    return "\n".join(out)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    corpus_root = Path(args.corpus).resolve()
    out_root = Path(args.out).resolve()
    manifest_path = Path(args.manifest).resolve()
    if out_root == corpus_root or corpus_root in out_root.parents:
        raise BuildError("--out nu poate fi în corpus")
    manifest = json.loads(read_text(manifest_path))
    corpus = Corpus(corpus_root)

    themes, skills = manifest["themes"], manifest["skills"]
    for s, ts in skills.items():
        if not SAFE_NAME.match(s):
            raise BuildError(f"nume de skill nepermis: {s!r}")
        for t in ts:
            if t not in themes:
                raise BuildError(f"skill {s}: temă lipsă din manifest: {t}")
    for t in themes:
        if not SAFE_NAME.match(t):
            raise BuildError(f"nume de temă nepermis: {t!r}")

    # construiește tot în memorie întâi: orice eroare oprește înainte de a șterge ceva
    theme_text = {t: theme_md(corpus, manifest, th) for t, th in themes.items()}
    all_acts = {i["act"] for th in themes.values() for i in th["items"]} | set(manifest["index_only_acts"])
    acte = acte_md(corpus, manifest, all_acts)

    def interest_extra(rows):
        basis = rows[-1].get("basis", "") if rows else ""
        return [f"Baza de calcul (`basis`, ultimul rând): {basis}", ""]

    practical = {
        "termene-procedurale.md": practical_md(corpus, manifest, "Termene procedurale", "procedural-deadlines.csv", HDR_DEADLINES),
        "praguri-valorice.md": practical_md(corpus, manifest, "Praguri valorice", "monetary-thresholds.csv", HDR_THRESHOLDS),
        "dobanda-legala.md": practical_md(corpus, manifest, "Dobânda legală", "legal-interest.csv", HDR_INTEREST, interest_extra),
    }

    citabile, files, art_count = {}, [], {}
    for skill, ts in skills.items():
        seen, lst = set(), []
        for t in ts:
            for item in themes[t]["items"]:
                inf = corpus.info(item["act"])
                for key in item["arts"]:
                    if (item["act"], key) not in seen:
                        seen.add((item["act"], key))
                        lst.append({"act": item["act"], "nume": inf["name"], "art": key})
        citabile[skill] = lst
        art_count[skill] = len(lst)

    for skill, ts in skills.items():
        ref = out_root / "skills" / skill / "references"
        if ref.exists():
            shutil.rmtree(ref)
        for t in ts:
            write(ref / f"{t}.md", theme_text[t])
        write(ref / "acte.md", acte)
        if skill == "legislatie-ro":
            for name, text in practical.items():
                write(ref / name, text)
        for p in sorted(ref.iterdir()):
            files.append((p.relative_to(out_root), p.stat().st_size))
    write(manifest_path.parent / "citabile.json", json.dumps(citabile, ensure_ascii=False, indent=1) + "\n")

    w = max(len(str(f)) for f, _ in files)
    print(f"{'fișier'.ljust(w)}  octeți")
    for f, n in files:
        print(f"{str(f).ljust(w)}  {n:>8}")
    print()
    print("articole distincte pe skill:")
    for s, n in art_count.items():
        print(f"  {s}: {n}")
    no_fresh = sorted(a for a in all_acts if not corpus.info(a)["has_fresh"])
    if no_fresh:
        print("\nAVERTISMENT: acte fără rând de prospețime: " + ", ".join(no_fresh))


if __name__ == "__main__":
    try:
        main()
    except BuildError as e:
        sys.stderr.write(f"EROARE: {e}\n")
        sys.exit(1)
