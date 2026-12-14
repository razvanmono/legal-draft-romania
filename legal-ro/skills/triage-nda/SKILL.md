---
name: triage-nda
description: Triază rapid un NDA primit și îl clasifică VERDE (aprobare standard), GALBEN (necesită verificare juridică) sau ROȘU (analiză juridică completă), pe baza dreptului românesc. Folosește-l când sosește un NDA nou de la vânzări sau dezvoltare de afaceri, când verifici dacă conține clauze ascunse de neconcurență, exclusivitate, nesolicitare a angajaților sau cesiune de drepturi, când lipsesc excepțiile standard de la confidențialitate, când ai de aprobat un NDA în limita delegării de competență sau când trebuie să decizi dacă documentul e de fapt un NDA.
argument-hint: "<fișierul sau textul NDA>"
---

# /triage-nda -- Triajul preliminar al unui NDA

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Triază NDA-ul: @$1

Evaluează rapid NDA-urile primite față de criteriile standard de triaj și clasifică-le pentru rutare: aprobare standard, verificare juridică sau analiză juridică completă.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită.

## Utilizare

```
/triage-nda
```

## Temei legal: citește extrasele înainte să citezi

Trimiterile la lege din raport se sprijină pe extrasele din `references/`, copiate cuvânt cu cuvânt din corpusul de legislație. Nu cita articole din memorie.

| Fișier | La ce folosește în acest skill |
|---|---|
| `references/acte.md` | Starea fiecărui act, data ultimei versiuni și a ultimei verificări față de sursa oficială |
| `references/confidentialitate-concurenta-pi.md` | Obligația de confidențialitate în negocieri, secretul comercial și dobândirea lui legală (Legea nr. 11/1991, OUG nr. 25/2019), neconcurență și confidențialitate în Codul muncii, Legea concurenței nr. 21/1996, avertizori (Legea nr. 361/2022) |
| `references/contracte-cod-civil.md` | Clauza penală, contractul pe durată nedeterminată, clauze neuzuale, daune-interese |
| `references/competenta-arbitraj.md` | Legea aplicabilă, alegerea instanței, clauza compromisorie |

Reguli:
1. Înainte de a cita un articol, citește-l în extras și citează în forma „art. 1.184 din Codul civil", „art. 21 alin. (3) din Codul muncii".
2. Verifică în `acte.md` rândurile „Stare" și „verificare față de sursa oficială"; dacă apare „verificare veche" sau „ATENȚIE: modificare nepreluată", spune că forma trebuie confirmată la zi.
3. Pentru orice alt articol sau pentru forma la zi folosește `~~legislație` (sau skill-ul `legislatie-ro`). Dacă nu poți verifica, scrie „neverificat". Nu inventa numere de articole.

**Context legal util în triaj:**
- Obligația de confidențialitate există și fără NDA, în negocieri: partea care primește o informație confidențială în cursul negocierilor nu o poate divulga sau folosi în interes propriu, indiferent dacă se încheie contractul (art. 1.184 din Codul civil). NDA-ul precizează și întărește, nu creează de la zero obligația.
- Secretul comercial este definit în art. 1^1 lit. e) din Legea nr. 11/1991: informații secrete, cu valoare comercială prin faptul că sunt secrete, care au făcut obiectul unor măsuri rezonabile de păstrare a secretului. Dobândirea lui e legală, printre altele, prin descoperire sau creare independentă și prin analiza, studierea, dezasamblarea sau testarea unui produs făcut public ori aflat legal în posesia celui care l-a dobândit (art. 3 alin. (1) lit. a) și b) din OUG nr. 25/2019). De aici vin excepțiile standard de mai jos.
- Notă: art. 2 lit. a) și b) din OUG nr. 25/2019 trimit la art. 1^1 lit. d) și e) din Legea nr. 11/1991, iar în extras secretul comercial figurează la lit. e) (lit. d) este „poziția superioară de negociere"). Pentru definiție citează art. 1^1 lit. e) și confirmă prin `~~legislație`.

## Fluxul de lucru

### Pasul 1: Primește NDA-ul

Acceptă NDA-ul în orice formă:
- **Fișier**: PDF, DOCX sau alt format
- **Link**: către NDA într-un sistem documentar (`~~cloud storage` sau `~~CLM`)
- **Text lipit** direct

Dacă nu există niciun NDA, cere-l utilizatorului.

### Pasul 2: Încarcă playbook-ul pentru NDA

Caută criteriile de triaj pentru NDA în setările locale (de exemplu `legal.local.md`). Playbook-ul definește:
- Cerința de reciprocitate sau unilateralitate
- Duratele acceptabile
- Excepțiile obligatorii
- Prevederile interzise
- Cerințele specifice organizației

**Dacă nu există playbook pentru NDA:**
- Folosește valori implicite rezonabile și spune clar că le folosești
- Valori implicite:
  - Obligații reciproce (cu excepția cazului în care organizația doar dezvăluie informații)
  - Durată: 2-3 ani standard, până la 5 ani pentru secrete comerciale
  - Excepții standard obligatorii: informații publice, deja cunoscute, dezvoltate independent, primite legal de la un terț, dezvăluire cerută de lege
  - Fără clauze de nesolicitare a angajaților sau de neconcurență
  - Fără clauză de „reziduuri" (informații reținute în memorie) sau, dacă există, strict limitată
  - Legea aplicabilă și instanța rezonabile comercial

### Pasul 3: Verificare rapidă

Evaluează NDA-ul sistematic, pe fiecare criteriu.

#### 1. Structura acordului
- [ ] **Tipul stabilit**: reciproc, unilateral (partea care dezvăluie) sau unilateral (partea care primește)
- [ ] **Potrivit contextului**: reciproc pentru discuții exploratorii, unilateral pentru dezvăluiri într-un singur sens
- [ ] **Act separat**: NDA-ul este un acord de sine stătător, nu o secțiune de confidențialitate dintr-un contract comercial mai larg

#### 2. Definiția informațiilor confidențiale
- [ ] **Domeniu rezonabil**: nu e prea larg (evită „toate informațiile, de orice fel, marcate sau nu ca fiind confidențiale")
- [ ] **Marcare**: dacă se cere, e realizabilă (confirmarea în scris în 30 de zile de la o dezvăluire orală e uzuală)
- [ ] **Excepții prevăzute**: vezi „Excepții standard"
- [ ] **Fără includeri problematice**: nu definește ca fiind confidențiale informații publice sau dezvoltate independent

#### 3. Obligațiile părții care primește
- [ ] **Standard de diligență**: diligență rezonabilă sau cel puțin cea aplicată propriilor informații confidențiale
- [ ] **Limitarea utilizării**: doar în scopul stabilit
- [ ] **Limitarea dezvăluirii**: doar persoanelor care au nevoie să știe și sunt ținute de obligații similare
- [ ] **Fără obligații împovărătoare**: nimic nepractic (criptarea tuturor comunicărilor, registre fizice)

#### 4. Excepții standard
Toate trebuie să fie prezente:
- [ ] **Informații publice**: devenite sau care sunt publice fără culpa părții care primește (în logica definiției secretului comercial din art. 1^1 lit. e) din Legea nr. 11/1991: informația cunoscută general sau ușor accesibilă nu e secretă)
- [ ] **Deținere anterioară**: informații deja cunoscute părții care primește înainte de dezvăluire
- [ ] **Dezvoltare independentă**: informații obținute prin descoperire sau creare independentă, fără folosirea informațiilor confidențiale (art. 3 alin. (1) lit. a) din OUG nr. 25/2019)
- [ ] **Primire de la un terț**: informații primite legal de la un terț, fără restricții; verifică și excepția pentru analiza sau testarea unui produs făcut public (art. 3 alin. (1) lit. b) din OUG nr. 25/2019, inginerie inversă)
- [ ] **Dezvăluire cerută de lege, de o instanță sau de o autoritate**: dezvăluirea rămâne permisă, cu notificarea părții care a dezvăluit când legea permite (art. 3 alin. (2) din OUG nr. 25/2019: dezvăluirea impusă sau permisă de lege e legală)

#### 5. Dezvăluiri permise
- [ ] **Angajați**: cu cei care au nevoie să știe
- [ ] **Colaboratori și consultanți**: contractori, consultanți, avocați, auditori, în condiții similare de confidențialitate
- [ ] **Afiliați**: dacă e necesar scopului comercial
- [ ] **Cerințe legale**: dezvăluiri cerute de lege sau de autorități

#### 6. Durată
- [ ] **Durata acordului**: rezonabilă pentru relația comercială (1-3 ani)
- [ ] **Supraviețuirea confidențialității**: 2-5 ani după încetare; mai mult pentru secrete comerciale, cât timp informația îndeplinește condițiile art. 1^1 lit. e) din Legea nr. 11/1991
- [ ] **Fără durată nedeterminată**: contractul încheiat pe durată nedeterminată poate fi denunțat de oricare parte cu preaviz rezonabil, iar clauza contrară sau stipularea unei prestații în schimbul denunțării se consideră nescrisă (art. 1.277 din Codul civil); verifică dacă NDA-ul încearcă să excludă denunțarea sau să impună obligații fără limită de timp

#### 7. Restituire și distrugere
- [ ] **Declanșare**: la încetare sau la cerere
- [ ] **Domeniu rezonabil**: restituirea sau distrugerea informațiilor și a copiilor
- [ ] **Excepție de păstrare**: copii cerute de lege sau de politicile interne de arhivare și backup
- [ ] **Certificare**: o declarație de distrugere e rezonabilă; o declarație pe propria răspundere autentificată e împovărătoare

#### 8. Remedii
- [ ] **Măsuri provizorii**: recunoașterea faptului că încălcarea poate produce un prejudiciu greu de reparat și că instanța poate dispune măsuri provizorii (echivalentul „injunctive relief") este uzuală; nu promite un rezultat, instanța decide
- [ ] **Clauza penală**: este valabilă în dreptul român: creditorul poate cere penalitatea fără să dovedească prejudiciul (art. 1.538 alin. (4) din Codul civil), dar nu poate cere și executarea în natură, decât în cazul penalității pentru neexecutarea la timp (art. 1.538 alin. (2), art. 1.539), iar instanța o poate reduce doar în cazurile din art. 1.541 alin. (1), orice stipulație contrară fiind nescrisă (art. 1.541 alin. (3)). Semnalează penalitățile fixe mari, cumulate cu daune-interese sau fără plafon
- [ ] **Reciprocitate**: remediile se aplică egal ambelor părți (în NDA reciproc)

#### 9. Prevederi problematice de semnalat
- [ ] **Fără neconcurență sau exclusivitate între societăți**: un NDA nu trebuie să împiedice părțile să poarte discuții similare cu alții; astfel de restricții pot ridica o problemă pe art. 5 alin. (1) din Legea concurenței nr. 21/1996 (sunt interzise înțelegerile care au ca obiect sau efect împiedicarea, restrângerea ori denaturarea concurenței); verifică prin `~~legislație` și cere avizul juridic
- [ ] **Neconcurență impusă unui salariat sau colaborator persoană fizică**: pentru salariat, clauza de neconcurență are condiții stricte: produce efecte numai dacă prevede concret activitățile interzise, indemnizația lunară, perioada, terții și aria geografică (art. 21 alin. (2) din Codul muncii), indemnizația este de cel puțin 50% din media veniturilor salariale brute din ultimele 6 luni (art. 21 alin. (3)), durata maximă este de 2 ani de la încetare (art. 22 alin. (1)) și nu poate interzice absolut exercitarea profesiei (art. 23 alin. (1)); clauza de confidențialitate din contractul de muncă este reglementată de art. 26. Pentru un colaborator persoană fizică, tratează clauza ca ROȘU și verifică temeiul prin `~~legislație`
- [ ] **Fără nesolicitarea angajaților** în NDA
- [ ] **Fără standstill** sau restricții similare (în afara contextului unei tranzacții de achiziție)
- [ ] **Fără clauză de „reziduuri"** (folosirea liberă a informațiilor reținute în memorie) sau strict limitată la idei generale și know-how reținut fără ajutorul documentelor, fără secrete comerciale și fără licență de proprietate intelectuală. Nu e instituție reglementată în dreptul român: analizează-o ca limitare a obligației de confidențialitate
- [ ] **Fără cesiune sau licență de proprietate intelectuală** ascunsă: NDA-ul nu trebuie să transmită drepturi (pentru cerințele unei cesiuni, vezi `review-contract`)
- [ ] **Fără drept de audit** nejustificat
- [ ] **Fără clauze care ar împiedica raportarea unor încălcări ale legii**: drepturile și măsurile din Legea nr. 361/2022 nu pot face obiectul unei renunțări sau limitări prin contract, iar orice tranzacție prin care se urmărește limitarea lor e nulă de drept (art. 27 din Legea nr. 361/2022). Dezvăluirile cerute de lege, de o instanță sau de o autoritate rămân permise

#### 10. Legea aplicabilă și competența
Citește `references/competenta-arbitraj.md`.
- [ ] **Instanță rezonabilă**: instanțele române sau un for previzibil. Părțile pot alege în scris o altă instanță decât cea competentă teritorial, în afara competenței exclusive (art. 126 alin. (1) din Codul de procedură civilă)
- [ ] **Coerență**: legea aplicabilă și instanța în aceeași jurisdicție sau în jurisdicții apropiate. Pentru obligații contractuale, legea aplicabilă se determină potrivit dreptului Uniunii Europene (art. 2.640 alin. (1) din Codul civil)
- [ ] **Fără arbitraj obligatoriu** (în NDA-uri standard): litigiul în instanță e de regulă preferabil. Clauza compromisorie se încheie în scris, sub sancțiunea nulității (art. 548 alin. (1) din Codul de procedură civilă), trebuie să arate modalitatea de numire a arbitrilor (art. 550 alin. (1)), iar dacă e clauză standard are nevoie de acceptare expresă, în scris (art. 1.203 din Codul civil)

### Pasul 4: Clasifică

#### VERDE -- Aprobare standard

**Toate** condițiile de mai jos trebuie îndeplinite:
- NDA-ul e reciproc (sau unilateral în direcția potrivită)
- Toate excepțiile standard sunt prezente
- Durata se încadrează în standard (1-3 ani, supraviețuire 2-5 ani)
- Fără nesolicitare, neconcurență sau exclusivitate
- Fără clauză de reziduuri sau strict limitată
- Instanța și legea aplicabilă rezonabile
- Remedii standard (fără penalități disproporționate)
- Dezvăluirile permise includ angajați, colaboratori și consultanți
- Restituirea și distrugerea includ excepția de păstrare pentru cerințe legale
- Definiția informațiilor confidențiale are un domeniu rezonabil

**Rutare**: aprobare prin delegarea de competență standard. Nu e nevoie de verificare juridică.
- **Acțiune**: se poate trece la semnare conform delegării de competență

#### GALBEN -- Necesită verificare juridică

**Una sau mai multe** dintre situațiile de mai jos, fără ca NDA-ul să fie fundamental problematic:
- Definiția e mai largă decât cea preferată, dar nu nerezonabilă
- Durata e mai lungă decât standardul, dar în limite de piață (de exemplu 5 ani durata acordului, 7 ani supraviețuirea)
- Lipsește o excepție standard care se poate adăuga ușor
- Clauză de reziduuri strict limitată
- Legea sau instanța acceptabile, dar nepreferate
- Asimetrie minoră într-un NDA reciproc
- Marcare cerută, dar realizabilă
- Restituirea nu are excepție expresă de păstrare (probabil subînțeleasă, dar de adăugat)
- Prevederi neobișnuite, dar nevătămătoare (de exemplu obligația de a notifica o posibilă încălcare)
- Clauză penală moderată și proporțională, cu plafon

**Rutare**: semnalează problemele concrete pentru verificare juridică. De regulă se rezolvă cu modificări minore, într-o singură trecere.

#### ROȘU -- Probleme semnificative

**Una sau mai multe** dintre situațiile de mai jos:
- **Unilateral când e necesar reciproc** (sau în sens greșit)
- **Lipsa excepțiilor critice** (mai ales dezvoltarea independentă și dezvăluirea cerută de lege)
- **Nesolicitare sau neconcurență** în NDA; neconcurență impusă unui salariat sau colaborator persoană fizică fără respectarea art. 21-24 din Codul muncii
- **Exclusivitate sau standstill** fără context comercial adecvat, cu risc pe art. 5 alin. (1) din Legea nr. 21/1996
- **Durată nerezonabilă** (10 ani sau mai mult ori nedeterminată, fără justificare de secret comercial)
- **Definiție prea largă**, care poate cuprinde informații publice sau dezvoltate independent
- **Clauză largă de reziduuri**, care creează de fapt o licență de folosire a informațiilor confidențiale
- **Cesiune sau licență de proprietate intelectuală** ascunsă în NDA
- **Clauză penală disproporționată**, fără plafon, cumulată cu daune-interese sau care exclude reducerea judiciară
- **Drept de audit** fără domeniu și notificare rezonabile
- **Arbitraj obligatoriu sau instanță foarte nefavorabilă**, mai ales dacă a fost inclusă fără acceptare expresă în scris (art. 1.203 din Codul civil)
- **Clauze care ar împiedica raportări către autorități** (art. 27 din Legea nr. 361/2022)
- **Documentul nu e de fapt un NDA** (conține condiții comerciale substanțiale, exclusivitate sau alte obligații dincolo de confidențialitate)

**Rutare**: analiză juridică completă. Nu semna. Cere negociere, contrapropunere cu formularul propriu de NDA sau refuz.

### Pasul 5: Raportul de triaj

```
## Raport de triaj NDA

**Clasificare**: [VERDE / GALBEN / ROȘU]
**Părți**: [denumirile părților]
**Tip**: [Reciproc / Unilateral (dezvăluitor) / Unilateral (primitor)]
**Durată**: [durata]
**Legea aplicabilă și instanța**: [...]
**Baza analizei**: [Playbook / Valori implicite]

## Rezultatele verificării

| Criteriu | Stare | Observații |
|---|---|---|
| Obligații reciproce | [CONFORM/ATENȚIE/NECONFORM] | [detalii] |
| Definiția | [CONFORM/ATENȚIE/NECONFORM] | [detalii] |
| Durata | [CONFORM/ATENȚIE/NECONFORM] | [detalii] |
| Excepții standard | [CONFORM/ATENȚIE/NECONFORM] | [detalii] |
| [etc.] | | |

## Probleme identificate

### [Problema 1 -- GALBEN/ROȘU]
**Ce**: [descriere]
**Risc**: [ce se poate întâmpla]
**Temei legal**: [articol din extras, cu mențiunea „neverificat" dacă e cazul]
**Soluție propusă**: [text sau abordare, în limba NDA-ului]

[Repetă pentru fiecare problemă]

## Recomandare

[Pasul următor: aprobare, trimitere la verificare cu observații, refuz sau contrapropunere]

## Pașii următori

1. [Acțiune 1]
2. [Acțiune 2]
```

### Pasul 6: Sugestie de rutare

| Clasificare | Acțiune recomandată | Termen tipic |
|---|---|---|
| VERDE | Aprobă și trimite la semnare conform delegării de competență | În aceeași zi |
| GALBEN | Trimite la persoana desemnată cu problemele semnalate | 1-2 zile lucrătoare |
| ROȘU | Implică juristul sau avocatul pentru analiza completă; pregătește o contrapropunere sau formularul propriu | 3-5 zile lucrătoare |

Pentru GALBEN și ROȘU:
- Identifică persoana sau rolul care trebuie să verifice (dacă organizația are reguli de rutare)
- Include un rezumat scurt al problemelor
- Dacă organizația are un formular propriu de NDA, recomandă-l ca contrapropunere pentru NDA-urile ROȘII

## Probleme frecvente și poziții standard

### Definiție prea largă a informațiilor confidențiale
**Poziția standard**: informații nepublice, comunicate în legătură cu scopul stabilit, cu excepții clare.
**Redline**: restrânge definiția la informațiile marcate sau identificate ca fiind confidențiale ori pe care o persoană rezonabilă le-ar înțelege ca atare, după natura lor și împrejurările dezvăluirii.

### Lipsa excepției pentru dezvoltarea independentă
**Poziția standard**: obligatorie, pentru informațiile obținute prin descoperire sau creare independentă, fără referire la informațiile confidențiale (vezi art. 3 alin. (1) lit. a) din OUG nr. 25/2019).
**Risc dacă lipsește**: pretenții că produsele sau funcțiile dezvoltate intern provin din informațiile contrapărții; în plus, folosirea unui secret comercial prin încălcarea unui acord de confidențialitate e ilegală (art. 4 alin. (3) lit. b) din OUG nr. 25/2019).
**Redline**: adaugă excepția standard.

### Nesolicitarea angajaților
**Poziția standard**: nu aparține unui NDA; are loc în contracte de muncă, de achiziție sau comerciale specifice.
**Redline**: șterge clauza. Dacă contrapartea insistă, limitează la solicitarea țintită (nu recrutarea generală) și la o durată scurtă (12 luni). Dacă vizează salariați, verifică art. 21-24 din Codul muncii.

### Clauza largă de reziduuri
**Poziția standard**: respinge. Dacă e necesară: (a) doar idei generale, know-how sau tehnici reținute în memoria persoanelor autorizate; (b) fără secrete comerciale și informații brevetabile; (c) fără licență de proprietate intelectuală.
**Risc**: echivalează cu o licență de folosire a informațiilor confidențiale în orice scop.

### Obligație de confidențialitate fără limită de timp
**Poziția standard**: 2-5 ani de la dezvăluire sau de la încetare, oricare dintre ele e mai lungă; pentru secretele comerciale, cât timp informația îndeplinește condițiile art. 1^1 lit. e) din Legea nr. 11/1991. Vezi și art. 1.277 din Codul civil pentru contractele pe durată nedeterminată.
**Redline**: înlocuiește obligația nelimitată cu o durată determinată și prevede o regulă separată pentru secretele comerciale.

### Clauză penală în NDA
**Poziția standard**: acceptabilă doar dacă e proporțională, plafonată și reciprocă; nu se cumulează cu daunele-interese fără limită. Amintește că instanța o poate reduce doar în cazurile din art. 1.541 alin. (1) din Codul civil.

## Note

- Dacă documentul nu e de fapt un NDA (are denumirea de NDA, dar conține condiții comerciale substanțiale), semnalează imediat ROȘU și recomandă analiza completă a contractului cu `review-contract`.
- Pentru NDA-urile care fac parte dintr-un contract mai larg (o secțiune de confidențialitate dintr-un contract-cadru), contextul contractului general poate schimba analiza.
- Dacă NDA-ul e în altă limbă decât româna, analizează-l în română și propune reformulările în limba lui.
- Este un instrument de triaj: un jurist trebuie să verifice orice punct în care utilizatorul are dubii.
