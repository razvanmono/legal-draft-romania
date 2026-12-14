# Cum contribui

Mulțumim că vrei să ajuți. Proiectul are o singură regulă strictă și câteva obiceiuri.

## Regula strictă

**Orice trimitere la lege dintr-un skill trebuie să existe în extrasele acelui skill.** Nu se adaugă articole, termene, procente sau cuantumuri din memorie sau din surse secundare. Dacă articolul de care ai nevoie nu e în `references/`, îl adaugi întâi în manifest (vezi mai jos).

## Ce poți schimba

- **O greșeală de drept într-un skill**: corectezi `legal-ro/skills/<skill>/SKILL.md` și arăți în pull request articolul pe care te sprijini.
- **Un articol nou în extrase**: îl adaugi în `build/extrase.json`, la tema potrivită, și regenerezi.
- **Un skill nou**: dosar nou în `legal-ro/skills/`, cu `SKILL.md` (frontmatter `name`, `description`) și intrarea lui în `build/extrase.json` la `skills`.

Fișierele din `references/` **nu se editează de mână**: sunt generate și se suprascriu.

## Regenerarea extraselor

Ai nevoie de o clonă (poate fi parțială) a corpusului [lexifina/romania-law](https://github.com/lexifina/romania-law). Corpusul întreg are peste 6 GB; ajunge un sparse checkout al dosarelor de acte din manifest.

```bash
python3 -I build/build_extrase.py --corpus <cale-corpus> --manifest build/extrase.json --out legal-ro
```

Scriptul se oprește cu eroare dacă un act sau un articol din manifest lipsește din corpus și rescrie `build/citabile.json`. Dacă regenerezi de la alt commit al corpusului, actualizează câmpul `corpus` din manifest.

## Verificarea înainte de pull request

```bash
python3 -I build/verifica_trimiteri.py legal-ro build/citabile.json
```

```bash
claude plugin validate ./legal-ro
```

Verificatorul de trimiteri e euristic: la liniile care enumeră mai multe acte poate atribui greșit un articol. Semnalările rămase le explici în pull request (de regulă sunt trimiteri care apar chiar în textul unui articol extras).

## Stil

- Limba română, cu diacritice. Citare completă: „art. 1.270 alin. (1) din Codul civil”, „art. 5 din Legea nr. 72/2013”.
- Separi textul legii de interpretare. Unde legea e neclară sau practica e împărțită, spui asta.
- Fără date reale despre clienți, părți sau dosare în exemple.
- La fiecare schimbare de conținut crești versiunea din `legal-ro/.claude-plugin/plugin.json`.

## Licență

Contribuțiile intră sub Apache License 2.0, licența proiectului.
