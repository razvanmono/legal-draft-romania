# legal-draft-romania

Plugin Claude pentru munca juridică de zi cu zi pe **drept românesc**: revizuire de contracte, triere de NDA-uri, verificări de conformitate, răspunsuri-tip, evaluare de risc, pregătire de ședințe și cereri de semnare. Este adaptarea pluginului [Legal de la Anthropic](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal), rescris în română și legat de textul de lege din [lexifina/romania-law](https://github.com/lexifina/romania-law).

*English: a Claude plugin for in-house legal work under Romanian law, adapted from Anthropic's Legal plugin. Skills and outputs are in Romanian; statutory citations come from bundled, verified extracts of the lexifina/romania-law corpus or from a live law connector, never from model memory.*

> **Nu este consultanță juridică.** Pluginul ajută un jurist să lucreze mai repede; nu îl înlocuiește. Extrasele de lege au o dată și pot fi depășite. Orice concluzie se verifică de un profesionist, pe forma la zi a actului.

## Ce conține

| Dosar | Ce este |
|---|---|
| [`legal-ro/`](legal-ro/) | Pluginul: 10 skill-uri, conectori, extrase de lege. Detalii în [`legal-ro/README.md`](legal-ro/README.md). |
| [`build/`](build/) | Uneltele cu care se regenerează extrasele și se verifică trimiterile. |

Regula de bază a pluginului: **niciun număr de articol, termen, procent sau cuantum din memorie.** Skill-urile citează doar din extrasele din `references/` sau prin conectorul de legislație; altfel scriu „neverificat”.

## Instalare

În Claude Code:

```
/plugin marketplace add razvanmono/legal-draft-romania
/plugin install legal-ro@legal-draft-romania
```

În Claude (Cowork) pluginul se adaugă din Customize → Plugins, din acest repo sau ca arhivă a dosarului `legal-ro/`.

Apoi copiați exemplul de playbook din [`legal-ro/README.md`](legal-ro/README.md) într-un fișier `legal.local.md` și înlocuiți pozițiile cu ale organizației voastre.

## Limite de știut

- Extrasele sunt luate din corpus la commit-ul `25d609d` (10 decembrie 2026). Fișierul `acte.md` din fiecare skill arată, pe act, starea și data ultimei verificări.
- Corpusul nu are anexele legilor și aproape deloc practica instanțelor de drept comun.
- Conectorul „Global law” este un serviciu al unui terț (Lexifina). Nu puneți în interogări nume de părți sau conținut confidențial. Vezi [`legal-ro/CONNECTORS.md`](legal-ro/CONNECTORS.md).

## Contribuții

Sunt binevenite corecturi de drept, articole noi în extrase și skill-uri noi. Citiți [CONTRIBUTING.md](CONTRIBUTING.md) înainte de un pull request.

## Licență

Apache License 2.0, ca pluginul original. Vezi [LICENSE](LICENSE) și [NOTICE](NOTICE) pentru surse și modificări.
