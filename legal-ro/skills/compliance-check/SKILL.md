---
name: compliance-check
description: Verifică conformitatea unei acțiuni propuse, a unei funcționalități de produs sau a unei inițiative de business din perspectiva dreptului românesc și al UE, indicând reglementările aplicabile, aprobările necesare și zonele de risc. Folosește-l când lansezi o funcționalitate care atinge date personale (CNP, monitorizare video sau a e-mailului angajaților, newsletter, cookie-uri, transfer de date în afara SEE), când marketingul propune o campanie cu implicații de reglementare (tragere la sorți cu premii, mărturii ale clienților în reclame, comunicări comerciale) sau când trebuie să afli ce autorizări, acorduri și aprobări interne sunt necesare înainte de a continua.
argument-hint: "<acțiunea sau inițiativa de verificat>"
---

# /compliance-check -- Verificare de conformitate

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Verifică conformitatea unei acțiuni propuse, a unei funcționalități de produs, a unei campanii de marketing sau a unei inițiative de business, pe legislația României și a UE.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită. Reglementările se schimbă des; confirmă forma în vigoare prin `~~legislație` sau pe sursele oficiale.

## Temei legal: citește extrasele înainte să citezi

Dosarul `references/` al acestui skill conține textul articolelor, copiat cuvânt cu cuvânt din corpusul de legislație:

| Fișier | La ce folosește |
|---|---|
| `references/date-personale.md` | GDPR (art. 5, 6, 7, 9, 12, 15, 17, 21, 28, 30, 32-35, 37, 44, 46, 83), Legea nr. 190/2018, Legea nr. 506/2004, Legea nr. 102/2005 (ANSPDCP), OUG nr. 155/2024 art. 15 |
| `references/consumatori.md` | Legea nr. 193/2000, OUG nr. 34/2014, OUG nr. 140/2021, Legea nr. 363/2007, Legea nr. 365/2002, OG nr. 99/2000 |
| `references/confidentialitate-concurenta-pi.md` | Secrete comerciale (Legea nr. 11/1991), clauze din Codul muncii, Legea nr. 21/1996, avertizori (Legea nr. 361/2022) |
| `references/acte.md` | Starea fiecărui act: în vigoare / abrogat, ultima versiune, data verificării față de sursa oficială |

Reguli:
1. Înainte de a cita un articol, citește-l în extras (caută după `### Art. N`). Nu scrie numere de articol, termene sau cuantumuri din memorie.
2. Verifică rândul „Stare" și „verificare față de sursa oficială" al actului: „verificare veche" cere confirmarea formei la zi; „ATENȚIE: modificare nepreluată" înseamnă că nu te bazezi pe text fără a verifica forma actuală.
3. Pentru orice alt articol sau pentru forma la zi folosește `~~legislație` sau skill-ul `legislatie-ro`. Ce nu poți verifica, scrie „neverificat".

## Utilizare

```
/compliance-check $ARGUMENTS
```

## Ce am nevoie de la tine

Descrie ce intenționezi să faci. Exemple:
- „Vrem o campanie cu premii prin tragere la sorți pentru clienții din magazinul online"
- „Vrem să colectăm CNP-ul clienților la încheierea contractului"
- „Vrem să instalăm camere video și să monitorizăm e-mailul angajaților"
- „Marketingul vrea să trimită newsletter către toți clienții existenți"
- „Adăugăm cookie-uri de marketing pe site"
- „Marketingul vrea să folosească mărturii ale clienților în reclame"
- „Vrem să transferăm date ale clienților către un furnizor SaaS cu servere în afara SEE"

## Rezultat

```markdown
## Verificare de conformitate: [Inițiativa]

### Rezumat
[Evaluare rapidă: Se poate continua / Se poate continua cu condiții / Necesită analiză suplimentară]

### Reglementări și politici aplicabile
| Reglementare / politică | Relevanță | Cerințe principale |
|-------------------------|-----------|--------------------|
| [GDPR / Legea nr. 506/2004 / etc., cu articol] | [Cum se aplică] | [Ce trebuie făcut] |

### Cerințe
| # | Cerință | Stare | Acțiune necesară |
|---|---------|-------|------------------|
| 1 | [Cerința] | [Îndeplinită / Neîndeplinită / Necunoscută] | [Ce trebuie făcut] |

### Zone de risc
| Risc | Severitate | Măsuri de reducere |
|------|------------|--------------------|
| [Riscul] | [Mare/Medie/Mică] | [Cum se tratează] |

### Acțiuni recomandate
1. [Cea mai importantă acțiune]
2. [A doua prioritate]
3. [A treia prioritate]

### Aprobări necesare
| Aprobator | De ce | Stare |
|-----------|-------|-------|
| [Persoana / echipa] | [Motiv] | [În așteptare] |

### Analiză suplimentară recomandată
[Zonele în care se recomandă avocat extern sau specialist]
```

## Prezentare generală a reglementărilor privind datele personale

### GDPR (Regulamentul (UE) 2016/679)

**Domeniu**: prelucrarea datelor cu caracter personal; textele sunt în `references/date-personale.md`.

**Obligații principale pentru echipa juridică internă**:
- **Principii și temei legal**: respectarea principiilor din art. 5; fiecare prelucrare are un temei din art. 6 alin. (1) (consimțământ, contract, interes legitim etc.). Consimțământul trebuie să poată fi demonstrat (art. 7 alin. (1)). Categoriile speciale, inclusiv datele biometrice, sunt interzise ca regulă, cu excepțiile din art. 9 alin. (2).
- **Drepturile persoanei vizate**: acces (art. 15), ștergere (art. 17), opoziție, inclusiv față de marketingul direct (art. 21); răspuns în cel mult o lună, prelungibil cu două luni (art. 12 alin. (3)).
- **Evaluarea impactului (DPIA)**: art. 35 alin. (1) și (3), inclusiv pentru monitorizare sistematică pe scară largă a unei zone accesibile publicului.
- **Încălcarea securității datelor**: notificarea ANSPDCP fără întârziere și, dacă este posibil, în cel mult 72 de ore (art. 33 alin. (1)); informarea persoanelor vizate la risc ridicat (art. 34 alin. (1)).
- **Evidența prelucrărilor**: art. 30; excepția din alin. (5) pentru sub 250 de angajați are condiții, deci nu o presupune.
- **Transferuri în afara SEE**: principiul general (art. 44) și garanții adecvate (art. 46), de exemplu clauze standard adoptate de Comisie (art. 46 alin. (2) lit. c).
- **Responsabilul cu protecția datelor (DPO)**: art. 37 alin. (1); în România, art. 10 din Legea nr. 190/2018 trimite la art. 37-39 GDPR.
- **Sancțiuni**: art. 83 alin. (4) (până la 10.000.000 EUR sau 2% din cifra de afaceri mondială) și alin. (5) (până la 20.000.000 EUR sau 4%).

### Legea nr. 190/2018 (măsuri de punere în aplicare a GDPR)

- **CNP și alte numere de identificare naționale** (art. 4): prelucrarea se face în situațiile din art. 6 alin. (1) GDPR; pe interes legitim, operatorul instituie garanțiile din art. 4 alin. (2): măsuri tehnice și organizatorice, DPO, termene de stocare, instruirea personalului.
- **Monitorizarea angajaților** prin comunicații electronice sau video (art. 5): permisă numai dacă sunt îndeplinite condițiile lit. a)-e): interes legitim justificat și prevalent, informare prealabilă explicită, consultarea sindicatului sau a reprezentanților angajaților, ineficiența unor mijloace mai puțin intruzive, stocare proporțională, nu mai mult de 30 de zile (cu excepțiile din text).
- **DPO**: art. 10.
- **Sancțiuni**: încălcarea art. 3-9 este contravenție, sancționată potrivit art. 83 alin. (5) GDPR (art. 12 alin. (3)); pentru autoritățile și organismele publice, art. 13 (avertisment cu plan de remediere) și art. 14 (amenzi).

### Legea nr. 506/2004 (comunicări electronice)

- **Cookie-uri și tehnologii similare** (art. 4 alin. (5)): stocarea sau accesul la informații din echipamentul utilizatorului presupune, cumulativ, acordul acestuia și informare prealabilă clară și completă; acordul poate fi dat și prin setările browserului (art. 4 alin. (5^1)); excepțiile pentru cookie-urile strict necesare sunt în art. 4 alin. (6).
- **Comunicări comerciale nesolicitate** (art. 12): regula este consimțământul prealabil expres (alin. (1)); excepția pentru clienții din vânzări anterioare, doar pentru produse similare și cu posibilitate de opoziție la fiecare mesaj (alin. (2)); identitate reală și adresă valabilă de dezabonare (alin. (3)); se aplică și persoanelor juridice (alin. (4)). Pentru newsletter vezi și art. 21 alin. (2) GDPR și art. 6 din Legea nr. 365/2002.
- **Interceptarea comunicărilor** (art. 4 alin. (2)): interzisă, cu excepțiile din text; relevantă pentru monitorizarea e-mailului angajaților.
- **Sancțiuni** (art. 13): amendă de la 5.000 lei la 100.000 lei, iar pentru societățile cu cifră de afaceri de peste 5.000.000 lei, până la 2% din cifra de afaceri (alin. (2)); constatare de către ANSPDCP (alin. (5)).

### ANSPDCP (Legea nr. 102/2005)

- **Investigații**: art. 14, inclusiv inopinate, cu acces la documente și echipamente (alin. (2)); investigația se desfășoară între orele 8,00 și 18,00, cu excepția acordului scris (alin. (8)).
- **Amenzi cominatorii** pentru refuzul de a furniza informații sau de a se supune investigației: până la 3.000 lei pe zi de întârziere (art. 18 alin. (2)).
- **Plângeri** ale persoanelor vizate: art. 20.
- **Contestarea actelor** ANSPDCP: art. 23.

## Alte reglementări de urmărit în România

Extrasele acoperă articolele indicate mai jos. Pentru celelalte acte din tabel nu există articole în extrase; le verifici prin `~~legislație`.

| Domeniu | Acte și articole din extrase | Autoritate competentă |
|---|---|---|
| **Consumatori** | Clauze abuzive: Legea nr. 193/2000, art. 1 alin. (3), art. 4, art. 6, art. 12-13 (lista clauzelor abuzive din anexă nu e în extrase). Contracte la distanță: OUG nr. 34/2014, dreptul de retragere art. 9-11 și excepțiile din art. 16 (de exemplu bunuri personalizate, art. 16 alin. (1) lit. c)). Conformitatea bunurilor: OUG nr. 140/2021, art. 9-11. Practici comerciale incorecte: Legea nr. 363/2007, art. 4-8. Comerț electronic: Legea nr. 365/2002, art. 5-7. Loterii publicitare: OG nr. 99/2000, art. 41-42 și 45 | ANPC |
| **Concurență** | Legea nr. 21/1996, art. 5 (înțelegeri interzise), amenzi în art. 53 și 55; concurența neloială: Legea nr. 11/1991, art. 2 | Consiliul Concurenței |
| **Securitate cibernetică** | OUG nr. 155/2024, art. 15 (raportarea incidentelor semnificative: avertizare timpurie în 24 de ore, raportare în 72 de ore, raport final în cel mult o lună; alin. (7)); încadrarea firmei ca entitate esențială sau importantă nu e în extrase | DNSC |
| **Avertizori în interes public** | Legea nr. 361/2022, art. 9 (canale interne pentru persoane juridice private cu cel puțin 50 de angajați), art. 22 (interdicția represaliilor) | Conform legii |
| **Secrete comerciale** | Legea nr. 11/1991, art. 1^1 lit. e) (condițiile cumulative ale secretului comercial) | Instanțele |
| **Relații de muncă** | Codul muncii: clauze specifice (art. 20), neconcurență (art. 21-24), confidențialitate (art. 26), nulitatea renunțării la drepturi (art. 38) | Inspectoratul teritorial de muncă (art. 23 alin. (2) Codul muncii), instanțele |

**Reglementări fără articole în extrase (reper de verificat prin `~~legislație`)**: Regulamentul (UE) 2024/1689 privind inteligența artificială; Regulamentul (UE) 2022/2065 privind serviciile digitale și Legea nr. 50/2024; Legea nr. 129/2019 (spălarea banilor); OUG nr. 120/2021 (e-Factura); Legea nr. 81/2018 (telemunca); Legea nr. 158/2008 (publicitate înșelătoare și comparativă); OG nr. 21/1992 (protecția consumatorilor).

**Atenție, forma la zi**: pentru OUG nr. 34/2014 și Legea nr. 363/2007 sursa oficială raportează o modificare (OUG nr. 18/2026) care nu este preluată în extrase. Înainte de a aplica aceste acte, verifică forma în vigoare prin `~~legislație`. Lista clauzelor abuzive din anexa Legii nr. 193/2000 nu este în extrase.

**Indicații pentru situațiile frecvente**:
- *Tragere la sorți cu premii*: OG nr. 99/2000, art. 41 alin. (2) (fără cheltuieli suplimentare pentru participanți), art. 42 (anunț cu natura, numărul și valoarea premiilor, regulament gratuit, publicarea câștigătorilor), art. 45 (publicitate înșelătoare); Legea nr. 365/2002, art. 6 alin. (2) lit. c) și d). Date ale participanților: GDPR.
- *Mărturii ale clienților în reclame*: consimțământ pentru nume sau imagine (GDPR art. 6, 7); acțiuni și omisiuni înșelătoare (Legea nr. 363/2007, art. 6-7; art. 7 alin. (6) pentru recenzii).
- *Monitorizare video sau a e-mailului angajaților*: Legea nr. 190/2018 art. 5; DPIA (GDPR art. 35); Legea nr. 506/2004 art. 4 alin. (2). *CNP*: Legea nr. 190/2018 art. 4.

## Lista de verificare a acordului de prelucrare a datelor (DPA)

Când analizezi un acord de prelucrare (DPA), verifică următoarele.

### Elemente obligatorii (art. 28 GDPR)

- [ ] **Obiectul, durata, natura și scopul prelucrării** (art. 28 alin. (3))
- [ ] **Tipul datelor și categoriile de persoane vizate**
- [ ] **Obligațiile și drepturile operatorului**: instrucțiunile și controlul acestuia
- [ ] **Formă scrisă**, inclusiv electronică (art. 28 alin. (9))

### Obligațiile persoanei împuternicite de operator

- [ ] **Instrucțiuni documentate**: prelucrează numai pe baza instrucțiunilor operatorului, inclusiv pentru transferuri (art. 28 alin. (3) lit. a))
- [ ] **Confidențialitate**: persoanele autorizate s-au angajat la confidențialitate (lit. b))
- [ ] **Măsuri de securitate**: măsuri tehnice și organizatorice adecvate, cu trimitere la art. 32 (lit. c))
- [ ] **Sub-împuterniciți** (art. 28 alin. (2) și (4)):
  - [ ] Autorizare scrisă prealabilă, specifică sau generală
  - [ ] Dacă autorizarea e generală: informare asupra modificărilor, cu posibilitatea de a formula obiecții
  - [ ] Aceleași obligații impuse sub-împuternicitului printr-un contract
  - [ ] Împuternicitul inițial răspunde pe deplin față de operator pentru sub-împuternicit
- [ ] **Asistență pentru drepturile persoanelor vizate** (lit. e))
- [ ] **Asistență pentru securitate, incidente, DPIA și consultare prealabilă** (lit. f), art. 32-36)
- [ ] **Ștergere sau returnare**: la alegerea operatorului, după încetarea serviciilor, cu eliminarea copiilor, exceptând obligația legală de stocare (lit. g))
- [ ] **Audit**: informații pentru a demonstra conformitatea, audituri și inspecții (lit. h))
- [ ] **Încălcări de securitate**: împuternicitul înștiințează operatorul fără întârzieri nejustificate (art. 33 alin. (2)), într-un termen contractual care să permită operatorului să respecte termenul de 72 de ore din art. 33 alin. (1)

### Transferuri internaționale

- [ ] **Mecanism de transfer identificat**: decizie de adecvare, garanții adecvate (art. 46), de exemplu clauze standard adoptate de Comisie (art. 46 alin. (2) lit. c), sau altă bază admisă; principiul general: art. 44
- [ ] **Versiunea clauzelor standard**: clauzele în vigoare, cu modulul potrivit rolurilor părților; confirmă versiunea prin `~~legislație`
- [ ] **Evaluarea transferului** către țări fără decizie de adecvare, cu măsuri suplimentare tehnice, organizatorice sau contractuale acolo unde sunt lacune
- [ ] **Addendum Regatul Unit**: dacă sunt vizate date din Regatul Unit, anexa de transfer specifică este inclusă

### Aspecte practice

- [ ] **Răspundere și durată**: coerente cu contractul principal
- [ ] **Locațiile prelucrării**: specificate și acceptabile
- [ ] **Standarde de securitate**: certificări cerute (SOC 2, ISO 27001 etc.)
- [ ] **Asigurare**: acoperire adecvată pentru activitățile de prelucrare

### Probleme frecvente în DPA

| Problemă | Risc | Poziție standard |
|---|---|---|
| Autorizare generală a sub-împuterniciților fără informare | Pierderea controlului asupra lanțului de prelucrare | Informare cu drept de obiecție (art. 28 alin. (2)) |
| Termen de notificare a încălcării care nu permite respectarea celor 72 de ore | Notificare tardivă către ANSPDCP | Termen contractual scurt, ancorat în art. 33 |
| Fără drepturi de audit (doar rapoarte ale terților) | Conformitatea nu poate fi verificată | Raport independent recent plus drept de audit în caz justificat (art. 28 alin. (3) lit. h)) |
| Termenul de ștergere nespecificat | Păstrare nelimitată a datelor | Ștergere sau returnare la alegerea operatorului (lit. g)) |
| Locații de prelucrare nespecificate sau clauze standard depășite | Date prelucrate oriunde; transfer invalid | Cere locațiile și versiunea în vigoare a clauzelor |

## Gestionarea cererilor persoanelor vizate

### Primirea cererii

La primirea unei cereri a unei persoane vizate:

1. **Identifică tipul cererii**:
   - Acces (copie a datelor), art. 15
   - Rectificare (corectarea datelor inexacte)
   - Ștergere („dreptul de a fi uitat"), art. 17
   - Restricționarea prelucrării
   - Portabilitate (format structurat, care poate fi citit automat)
   - Opoziție, art. 21

2. **Identifică reglementarea aplicabilă**:
   - Unde se află persoana vizată?
   - Care temei se aplică prelucrării și ce date sunt vizate?

3. **Verifică identitatea**:
   - Confirmă că solicitantul este cine pretinde; dacă ai îndoieli întemeiate, poți cere informații suplimentare (art. 12 alin. (6))
   - Măsuri proporționale cu sensibilitatea datelor; nu cere documentație excesivă

4. **Înregistrează cererea**:
   - Data primirii
   - Tipul cererii
   - Identitatea solicitantului
   - Temeiul legal
   - Termenul de răspuns
   - Persoana responsabilă

### Termene de răspuns

| Reglementare | Confirmare de primire | Răspuns pe fond | Prelungire |
|---|---|---|---|
| GDPR (art. 12 alin. (3)) | Nespecificată (bună practică: prompt) | Fără întârzieri nejustificate, cel mult o lună de la primire | Două luni, cu informarea persoanei vizate în termen de o lună și cu motivele întârzierii |

Dacă nu dai curs cererii, informezi persoana vizată în cel mult o lună despre motive, despre posibilitatea de a depune plângere la ANSPDCP (art. 20 din Legea nr. 102/2005) și de a introduce o cale de atac judiciară (art. 12 alin. (4) GDPR). Informațiile și măsurile sunt gratuite; pentru cereri vădit nefondate sau excesive poți percepe o taxă rezonabilă sau refuza, dovedind caracterul cererii (art. 12 alin. (5)).

### Excepții și derogări

Înainte de a da curs cererii, verifică dacă se aplică excepții:

**Excepții din GDPR**:
- Pentru ștergere, art. 17 alin. (3): libertatea de exprimare, obligația legală, interesul public, arhivare și cercetare, constatarea, exercitarea sau apărarea unui drept în instanță
- Pentru acces, art. 15, și pentru opoziție, art. 21: verifică limitările din text

**Derogări din Legea nr. 190/2018**: art. 8, pentru prelucrări în scopuri de cercetare științifică sau istorică, statistice ori de arhivare în interes public, sub condițiile din text.

**Aspecte specifice organizației**:
- Conservarea documentelor: datele păstrate pentru un litigiu sau o investigație anticipată nu pot fi șterse; escaladează către jurist (vezi `legal-response`)
- Obligații legale de păstrare (contabile, de muncă): verifică prin `~~legislație`, fără a presupune durata
- Drepturile terților: îndeplinirea cererii nu trebuie să afecteze drepturile altor persoane

### Procesul de răspuns

1. Strânge toate datele solicitantului din toate sistemele
2. Aplică excepțiile și documentează temeiul
3. Redactează răspunsul: îndeplinește cererea sau explică de ce nu poate fi îndeplinită (integral sau parțial)
4. Dacă refuzi (integral sau parțial): indică temeiul legal concret
5. Informează solicitantul despre dreptul de a depune plângere la ANSPDCP
6. Documentează răspunsul și păstrează evidența cererii și a răspunsului

## Bazele monitorizării reglementărilor

### Ce urmărești

Fii la curent cu:
- **Ghiduri și controale**: ANSPDCP, Comitetul european pentru protecția datelor, ANPC, Consiliul Concurenței, DNSC; amenzile și deciziile arată prioritățile autorităților
- **Modificări legislative**: legi noi sau modificate, publicate în Monitorul Oficial al României
- **Standarde din industrie** (ISO 27001, SOC 2) și **transferuri transfrontaliere** (decizii de adecvare, clauze standard noi)

### Mod de lucru

1. **Abonează-te la comunicările autorităților** și urmărește publicațiile juridice
2. **Ține un calendar al reglementărilor**: termene, date de intrare în vigoare, etape de conformare; `~~legislație` are o unealtă pentru modificările care urmează să intre în vigoare (`upcoming_changes`)
3. **Informează echipa juridică** despre schimbările importante pentru activitățile de prelucrare

### Criterii de escaladare

Escaladează către jurist senior sau conducere când:
- O reglementare sau un ghid nou afectează direct activitatea principală
- O acțiune de control din sectorul organizației arată o atenție sporită a autorităților
- Se apropie un termen de conformare care cere schimbări organizaționale
- Un mecanism de transfer pe care se bazează organizația este contestat sau invalidat
- O autoritate începe o anchetă sau un control care vizează organizația (de exemplu ANSPDCP, Consiliul Concurenței, ANPC)

## Sfaturi

1. **Fii specific**: „Vrem să trimitem e-mail tuturor utilizatorilor" este mai bine decât „campanie de marketing".
2. **Precizează geografia**: cerințele diferă dacă sunt vizate persoane din afara României sau a SEE.
3. **Menționează datele**: ce date personale sunt implicate? De aici decurg majoritatea cerințelor.
