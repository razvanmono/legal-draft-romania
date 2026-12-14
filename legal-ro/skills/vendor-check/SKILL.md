---
name: vendor-check
description: Verifică stadiul acordurilor existente cu un furnizor în toate sistemele conectate (CLM, CRM, e-mail, stocare de documente), cu analiza lipsurilor și a termenelor apropiate. Folosește-l la onboardingul sau reînnoirea unui furnizor, când ai nevoie de o imagine consolidată despre ce e semnat și ce lipsește (contract-cadru, NDA, acord de prelucrare a datelor, SOW, acte adiționale), pentru termenele de plată și penalitățile din contract, pentru reînnoirile tacite și pentru expirările apropiate sau obligațiile care supraviețuiesc încetării.
argument-hint: "[numele furnizorului]"
---

# /vendor-check -- Stadiul acordurilor cu furnizorul

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Verifică stadiul acordurilor existente cu un furnizor în toate sistemele conectate. Oferă o imagine consolidată a relației juridice.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită. Raportul de stadiu trebuie confruntat cu documentele originale.

## Temei legal: citește extrasele înainte să citezi

| Fișier din `references/` | La ce folosește |
|---|---|
| `plati-dobanzi.md` | OG nr. 13/2011 (dobânda legală, penalități) și Legea nr. 72/2013 (termene de plată între profesioniști, clauze abuzive) |
| `date-personale.md` | GDPR, în special art. 28 (persoana împuternicită de operator) |
| `acte.md` | Starea fiecărui act: în vigoare / abrogat, ultima versiune, verificarea față de sursa oficială |

Înainte de a cita un articol, citește-l în extras (`### Art. N`). Verifică rândul „Stare" și „verificare față de sursa oficială". Pentru orice alt articol (de exemplu reînnoirea tacită) sau pentru forma la zi folosește `~~legislație` sau skill-ul `legislatie-ro`. Ce nu poți verifica, marchează „neverificat".

## Invocare

```
/vendor-check [numele furnizorului]
```

Dacă nu e dat numele furnizorului, cere utilizatorului să îl precizeze.

## Flux de lucru

### Pasul 1: Identifică furnizorul

Preia numele de la utilizator. Tratează variantele frecvente:
- Denumirea legală completă față de denumirea comercială (de exemplu „Alphabet Inc." și „Google")
- Abrevieri (de exemplu „AWS" și „Amazon Web Services")
- Relații societate-mamă / filială

Cere clarificări dacă numele e ambiguu.

### Pasul 2: Caută în sistemele conectate

Caută furnizorul în toate sistemele disponibile, în ordinea priorității:

#### CLM (gestiunea contractelor) -- dacă e conectat
Toate contractele cu furnizorul: active, expirate (ultimii 3 ani), în negociere sau în curs de semnare, acte adiționale.

#### CRM -- dacă e conectat
Contul furnizorului: stadiul și tipul relației, oportunități sau tranzacții asociate, datele de contact ale echipei juridice sau de contracte.

#### E-mail -- dacă e conectat
Corespondență recentă relevantă: e-mailuri despre contracte (ultimele 6 luni), NDA sau acorduri atașate, fire de negociere.

#### Documente (de exemplu `~~cloud storage`) -- dacă sunt conectate
Acorduri semnate, redlining-uri și proiecte, materiale de verificare prealabilă (due diligence).

#### Chat (`~~chat`) -- dacă e conectat
Mențiuni recente (ultimele 3 luni): cereri de contracte, întrebări juridice despre furnizor, discuții relevante ale echipelor.

### Pasul 3: Compilează stadiul acordurilor

Pentru fiecare acord găsit, raportează:

| Câmp | Detalii |
|------|---------|
| **Tipul acordului** | NDA, contract-cadru, SOW/comandă, acord de prelucrare a datelor (DPA), SLA, licență, act adițional |
| **Stare** | Activ, Expirat, În negociere, În curs de semnare |
| **Data intrării în vigoare** | Când a început |
| **Data expirării** | Când expiră sau se reînnoiește |
| **Reînnoire tacită** | Da/Nu, cu durata de reînnoire și termenul de preaviz |
| **Termene principale** | Plafon de răspundere, legea aplicabilă și instanța, încetare, termen de plată, penalități |
| **Acte adiționale** | Orice act adițional sau anexă existentă |

### Pasul 4: Analiza lipsurilor

Identifică ce acorduri există și ce poate lipsi:

```
## Acoperirea acordurilor

[BIFAT] NDA -- [stare]
[BIFAT/LIPSĂ] Contract-cadru -- [stare sau „Nu a fost găsit"]
[BIFAT/LIPSĂ] Acord de prelucrare a datelor (DPA) -- [stare sau „Nu a fost găsit"]
[BIFAT/LIPSĂ] SOW / comenzi -- [stare sau „Nu au fost găsite"]
[BIFAT/LIPSĂ] SLA -- [stare sau „Nu a fost găsit"]
[BIFAT/LIPSĂ] Certificat de asigurare -- [stare sau „Nu a fost găsit"]
```

Semnalează lipsurile care pot fi necesare după tipul relației, de exemplu există contract-cadru, dar nu și acord de prelucrare, iar furnizorul prelucrează date personale în numele nostru. Verifică în special:
- **Acordul de prelucrare**: dacă prelucrarea se face în numele nostru, art. 28 alin. (3) GDPR cere un contract care stabilește obiectul, durata, natura, scopul, tipul datelor și obligațiile împuternicitului; contractul se încheie în scris, inclusiv electronic (art. 28 alin. (9)). Lista de verificare detaliată este în skill-ul `compliance-check`.
- **Termenul de plată din contract**: între profesioniști, termenul nu poate depăși 60 de zile calendaristice, cu excepția unui termen mai mare care nu este abuziv (art. 5 alin. (1) din Legea nr. 72/2013); părțile nu pot conveni asupra datei emiterii sau primirii facturii (art. 5 alin. (3)). Dacă nu există termen contractual, dobânda penalizatoare curge după 30 de zile de la primirea facturii (art. 3 alin. (3) lit. a)).
- **Penalitățile de întârziere**: dacă nu sunt stipulate, se aplică dobânda legală penalizatoare (art. 4 din Legea nr. 72/2013; art. 3 din OG nr. 13/2011, între profesioniști cu majorarea din alin. (2^1)). Sunt considerate abuzive clauzele care exclud penalitățile sau le stabilesc sub dobânda legală penalizatoare (art. 14 lit. a) din Legea nr. 72/2013). Creditorul poate cere și 40 de euro daune-interese minimale (art. 10).
- **Reînnoirea tacită**: verifică clauza și preavizul; reglementarea legală nu este în extrase, deci consultă `~~legislație`.

### Verificări publice despre furnizor

Pluginul nu are conector pentru aceste surse. Recomandă verificările manuale:
- **ONRC**: date de identificare, sediu, reprezentanți legali
- **ANAF**: înregistrarea în scopuri de TVA și lista contribuabililor inactivi
- **Buletinul procedurilor de insolvență**: dacă furnizorul este în insolvență sau reorganizare
- **Portalul instanțelor**: litigii în care furnizorul este parte

Menționează în raport că aceste verificări nu au fost făcute de plugin.

### Pasul 5: Generează raportul

Rezultatul este un raport consolidat:

```
## Stadiul acordurilor cu furnizorul: [Furnizor]

**Data căutării**: [data de azi]
**Surse verificate**: [lista sistemelor căutate]
**Surse indisponibile**: [sistemele neconectate, dacă există]

## Privire de ansamblu asupra relației

**Furnizor**: [denumirea legală completă]
**Tipul relației**: [furnizor/partener/client etc.]
**Stare în CRM**: [dacă este disponibilă]

## Rezumatul acordurilor

### [Tipul acordului 1] -- [Stare]
- **În vigoare de la**: [data]
- **Expiră**: [data] ([se reînnoiește tacit / nu se reînnoiește]) 
- **Termene principale**: [rezumat]
- **Locația**: [unde se află exemplarul semnat]

### [Tipul acordului 2] -- [Stare]
[etc.]

## Analiza lipsurilor

[Ce există și ce poate fi necesar; termen de plată, penalități, DPA]

## Verificări publice recomandate

[ONRC, ANAF, Buletinul procedurilor de insolvență, portalul instanțelor: neefectuate de plugin]

## Acțiuni următoare

- [Expirări sau termene de reînnoire apropiate]
- [Acorduri necesare care lipsesc]
- [Acte adiționale sau actualizări necesare]

## Temei legal

[Articolele citate, cu actul și fișierul de extras; „neverificat" unde e cazul]

## Note

[Context relevant din e-mail și chat]
```

### Pasul 6: Tratează sursele lipsă

Dacă sisteme importante nu sunt conectate prin MCP:

- **Fără CLM**: notează că nu e conectat niciun `~~CLM`; sugerează verificarea manuală; raportează ce s-a găsit în celelalte sisteme.
- **Fără CRM**: omite contextul din `~~CRM` și notează lipsa.
- **Fără e-mail**: notează că `~~email` nu a fost căutat; sugerează căutarea „[furnizor] contract" sau „[furnizor] NDA".
- **Fără documente**: notează că stocarea de documente nu a fost căutată.

Precizează întotdeauna ce surse au fost verificate și care nu, ca utilizatorul să știe cât de complet e raportul.

## Note

- Dacă nu se găsește niciun acord în sistemele conectate, spune clar acest lucru și întreabă dacă acordurile sunt stocate în altă parte
- Pentru grupuri de furnizori (mai multe filiale), întreabă dacă verifici o anumită entitate sau tot grupul
- Semnalează acordurile expirate care pot avea obligații ce supraviețuiesc (confidențialitate, despăgubiri)
- Dacă un acord expiră în următoarele 90 de zile, evidențiază acest lucru pe primul loc
