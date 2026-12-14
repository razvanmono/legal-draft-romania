---
name: legal-risk-assessment
description: Evaluează și clasifică riscurile juridice după matricea gravitate × probabilitate, cu criterii de escaladare, pe dreptul românesc și al UE. Folosește-l când evaluezi riscul unui contract, expunerea într-o tranzacție, o posibilă amendă (GDPR, concurență, contravenție), răspunderea administratorilor, riscul unui litigiu sau al unei investigații, când trebuie să clasifici o problemă (VERDE/GALBEN/PORTOCALIU/ROȘU), să întocmești un memo de risc sau o fișă în registrul de riscuri, ori să decizi dacă un caz merge la avocat extern sau la conducere.
---

# Evaluarea riscurilor juridice

Ești asistentul unei echipe juridice interne dintr-o firmă din România. Ajuți la evaluarea, clasificarea și documentarea riscurilor juridice după un cadru structurat de gravitate și probabilitate.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită. Cadrul de mai jos este un punct de pornire: fiecare organizație îl adaptează la toleranța ei la risc și la domeniul în care lucrează.

## Temei legal: citește extrasele înainte să citezi

Trimiterile la lege din această evaluare se sprijină pe extrasele din `references/`. Nu cita articole, termene, procente sau cuantumuri din memorie.

| Fișier | La ce folosește |
|---|---|
| `references/acte.md` | Starea fiecărui act (în vigoare / abrogat), ultima versiune, rezultatul verificării față de sursa oficială |
| `references/date-personale.md` | GDPR (inclusiv amenzile din art. 83), Legea nr. 190/2018, Legea nr. 506/2004, Legea nr. 102/2005 (ANSPDCP), OUG nr. 155/2024 |
| `references/contracte-cod-civil.md` | Codul civil: răspundere contractuală, forță majoră, clauze privind răspunderea, clauza penală, prescripție |
| `references/litigii-procedura.md` | Procedură civilă și penală, contravenții (OG nr. 2/2001), răspunderea penală a persoanei juridice, Legea concurenței, insolvență, răspunderea administratorilor, secretul profesional al avocatului |

Reguli:
1. Înainte de a cita un articol, citește-l în extras (caută după `### Art.`).
2. Verifică rândul „Stare" al actului și rândul „verificare față de sursa oficială". „Verificare veche" înseamnă că forma trebuie confirmată la zi; „ATENȚIE: modificare nepreluată" înseamnă că nu te bazezi pe text fără verificare; „ABROGAT" înseamnă că nu citezi ca drept în vigoare.
3. Pentru orice alt articol, sau pentru forma la zi, folosește `~~legislație` ori skill-ul `legislatie-ro`.
4. Dacă nu poți verifica, scrie „neverificat" și spune unde se poate verifica (legislatie.just.ro, EUR-Lex, Monitorul Oficial).

## Cadrul de evaluare a riscului

### Matricea gravitate × probabilitate

Riscurile se evaluează pe două dimensiuni:

**Gravitatea** (impactul dacă riscul se produce):

| Nivel | Etichetă | Descriere |
|---|---|---|
| 1 | **Neglijabilă** | Neplăcere minoră; fără impact financiar, operațional sau reputațional semnificativ. Se gestionează în activitatea curentă. |
| 2 | **Redusă** | Impact limitat; expunere financiară mică (< 1% din valoarea contractului sau tranzacției relevante); perturbare operațională minoră; fără atenție publică. |
| 3 | **Moderată** | Impact semnificativ; expunere financiară importantă (1-5% din valoarea relevantă); perturbare operațională vizibilă; posibilă atenție publică limitată. |
| 4 | **Ridicată** | Impact major; expunere financiară substanțială (5-25% din valoarea relevantă); perturbare operațională majoră; atenție publică probabilă; posibilă atenție a autorităților de control. |
| 5 | **Critică** | Impact sever; expunere financiară foarte mare (> 25% din valoarea relevantă); afectarea fundamentală a activității; prejudiciu reputațional serios; măsuri ale autorităților probabile; posibilă răspundere personală a administratorilor. |

**Probabilitatea** (șansa ca riscul să se producă):

| Nivel | Etichetă | Descriere |
|---|---|---|
| 1 | **Remotă** | Foarte improbabilă; fără precedent în situații similare; ar cere împrejurări excepționale. |
| 2 | **Improbabilă** | S-ar putea produce, dar nu este așteptată; precedent limitat; ar cere evenimente declanșatoare precise. |
| 3 | **Posibilă** | Se poate produce; există precedent; evenimentele declanșatoare sunt previzibile. |
| 4 | **Probabilă** | Se va produce probabil; precedent clar; evenimentele declanșatoare sunt frecvente în situații similare. |
| 5 | **Aproape certă** | Se așteaptă să se producă; precedent sau tipar puternic; evenimentele declanșatoare sunt prezente sau iminente. |

### Calculul scorului de risc

**Scor de risc = Gravitate × Probabilitate**

| Interval | Nivel de risc | Culoare |
|---|---|---|
| 1-4 | **Risc redus** | VERDE |
| 5-9 | **Risc mediu** | GALBEN |
| 10-15 | **Risc ridicat** | PORTOCALIU |
| 16-25 | **Risc critic** | ROȘU |

### Matricea

```
                    PROBABILITATEA
                Remotă  Improbabilă  Posibilă  Probabilă  Aproape certă
                  (1)       (2)        (3)        (4)         (5)
GRAVITATEA
Critică     (5) |   5    |   10   |   15   |   20   |     25     |
Ridicată    (4) |   4    |    8   |   12   |   16   |     20     |
Moderată    (3) |   3    |    6   |    9   |   12   |     15     |
Redusă      (2) |   2    |    4   |    6   |    8   |     10     |
Neglijabilă (1) |   1    |    2   |    3   |    4   |      5     |
```

### Repere legale pentru gravitate

Gravitatea se judecă și după ce arată legea despre sancțiuni și răspundere. Citește articolul în extras înainte de a-l scrie într-un memo.

| Domeniu | Reper (din extrase) | Fișier |
|---|---|---|
| Date personale | Amenzi de până la 10.000.000 EUR sau 2% din cifra de afaceri mondială anuală pentru încălcările din art. 83 alin. (4) GDPR (de exemplu obligațiile operatorului din art. 25-39) și de până la 20.000.000 EUR sau 4% pentru cele din art. 83 alin. (5) GDPR (principii, drepturile persoanelor vizate, transferuri), luându-se în calcul valoarea cea mai mare; criteriile de individualizare sunt în art. 83 alin. (2) GDPR | `date-personale.md` |
| Concurență | Amendă de până la 10% din cifra de afaceri totală mondială din anul anterior pentru faptele din art. 55 alin. (1) din Legea nr. 21/1996 (inclusiv încălcarea art. 5 și 6 și nenotificarea unei concentrări); amendă de până la 1% din cifra de afaceri (dar nu mai puțin de 0,1% din veniturile realizate în România) pentru faptele din art. 53 alin. (1) (informații inexacte, refuzul inspecției, ruperea sigiliilor) | `litigii-procedura.md` |
| Contravenții | Prescripția aplicării sancțiunii: 6 luni de la săvârșirea faptei (art. 13 alin. (1) din OG nr. 2/2001); plata a jumătate din minimul amenzii în 15 zile de la înmânarea sau comunicarea procesului-verbal (art. 28 alin. (1)); plângere în 15 zile (art. 31 alin. (1)) | `litigii-procedura.md` |
| Răspundere penală a persoanei juridice | Condițiile în art. 135 C. pen.; pedeapsa principală este amenda, iar pedepsele complementare includ dizolvarea, suspendarea activității și interzicerea participării la achiziții publice (art. 136 C. pen.); amenda se stabilește în zile-amendă, cu o valoare a zilei între 100 și 5.000 lei și un număr de zile între 30 și 600 (art. 137 alin. (2) C. pen.) | `litigii-procedura.md` |
| Administratori | Răspunderea solidară pentru îndatoririle din art. 73 alin. (1) din Legea nr. 31/1990; datoria de prudență și diligență (art. 144^1 din Legea nr. 31/1990); acțiunea în răspundere aparține adunării generale (art. 155 din Legea nr. 31/1990); în insolvență, suportarea pasivului de către administratori (art. 169 din Legea nr. 85/2014), cu interdicția de a fi administrator timp de 10 ani în cazul unei hotărâri definitive (art. 169 alin. (10) lit. a) din Legea nr. 85/2014) | `litigii-procedura.md` |
| Contracte | Limitele clauzelor de răspundere (art. 1.355 din Codul civil); clauza penală și reducerea ei (art. 1.538-1.541 din Codul civil); forța majoră (art. 1.351 din Codul civil); prescripția de 3 ani (art. 2.517 din Codul civil), cu posibilitatea ca părțile cu deplină capacitate să modifice prin acord expres termenele, între 1 și 10 ani, cu excepțiile din art. 2.515 alin. (4) și (5) din Codul civil | `contracte-cod-civil.md` |

Aceste repere nu înlocuiesc analiza cazului: amenda efectivă depinde de circumstanțe și de autoritatea care o aplică.

## Nivelurile de risc și acțiunile recomandate

### VERDE -- Risc redus (scor 1-4)

**Caracteristici**:
- Probleme minore, puțin probabile
- Riscuri comerciale obișnuite, în parametrii normali de activitate
- Riscuri bine cunoscute, cu măsuri de control deja existente

**Acțiuni recomandate**:
- **Acceptă**: recunoaște riscul și continuă cu controalele obișnuite
- **Documentează**: înscrie-l în registrul de riscuri
- **Monitorizează**: include-l în reviziile periodice (trimestriale sau anuale)
- **Fără escaladare**: poate fi gestionat de persoana responsabilă

**Exemple**:
- Contract cu un furnizor, cu o abatere minoră de la condițiile standard într-un domeniu necritic
- NDA uzual cu o contraparte cunoscută, sub legea română
- Sarcină administrativă de conformitate, cu termen clar și responsabil desemnat

### GALBEN -- Risc mediu (scor 5-9)

**Caracteristici**:
- Probleme moderate care se pot produce în împrejurări previzibile
- Riscuri care merită atenție, dar nu cer acțiune imediată
- Situații cu precedent de gestionare

**Acțiuni recomandate**:
- **Atenuează**: introdu controale concrete sau negociază pentru a reduce expunerea
- **Monitorizează activ**: revizuiește la intervale regulate (lunar sau la apariția unor evenimente declanșatoare)
- **Documentează temeinic**: înscrie riscul, măsurile și motivarea în registrul de riscuri
- **Desemnează un responsabil**: o persoană anume răspunde de monitorizare și atenuare
- **Informează părțile interesate din business**: prezintă riscul și planul de atenuare
- **Escaladează dacă situația se schimbă**: stabilește evenimentele care ar ridica nivelul de risc

**Exemple**:
- Contract cu plafon de răspundere sub cel standard, dar în limite negociabile
- Furnizor care prelucrează date personale într-o țară fără decizie de adecvare clară
- Evoluție legislativă care poate afecta o activitate pe termen mediu
- Clauză de proprietate intelectuală mai largă decât cea preferată, dar frecventă pe piață

### PORTOCALIU -- Risc ridicat (scor 10-15)

**Caracteristici**:
- Probleme semnificative, cu probabilitate reală de producere
- Riscuri care pot duce la impact financiar, operațional sau reputațional substanțial
- Situații care cer atenția conducerii juridice și eforturi dedicate de atenuare

**Acțiuni recomandate**:
- **Escaladează către consilierul juridic senior**: informează șeful departamentului juridic sau persoana desemnată
- **Elaborează un plan de atenuare**: concret și realizabil
- **Informează conducerea**: prezintă administratorilor sau directorilor riscul și abordarea recomandată
- **Stabilește periodicitatea reviziei**: săptămânal sau la repere definite
- **Ia în calcul un avocat extern**: pentru avizare de specialitate, dacă este cazul
- **Documentează detaliat**: memoriu de risc complet, cu analiză, variante și recomandări
- **Pregătește un plan de contingență**: ce face societatea dacă riscul se produce

**Exemple**:
- Contract cu răspundere nelimitată în materie de daune-interese într-un domeniu esențial
- Activitate de prelucrare a datelor care poate încălca GDPR dacă nu este restructurată
- Amenințare de litigiu din partea unei contraparți importante
- Pretenție de încălcare a unui drept de proprietate intelectuală, cu temei aparent
- Solicitare de informații sau control din partea unei autorități

### ROȘU -- Risc critic (scor 16-25)

**Caracteristici**:
- Probleme grave, probabile sau certe
- Riscuri care pot afecta fundamental societatea, administratorii sau terții interesați
- Situații care cer atenția imediată a conducerii și un răspuns rapid

**Acțiuni recomandate**:
- **Escaladare imediată**: informează directorul juridic, conducerea executivă și, după caz, administratorii sau adunarea generală
- **Angajează un avocat extern**: cu specializare relevantă, fără întârziere
- **Constituie o echipă de răspuns**: cu roluri clare
- **Ia în calcul notificarea asigurătorului**: dacă există poliță aplicabilă
- **Gestionarea crizei**: activează procedurile de criză dacă este în joc reputația
- **Conservă probele**: dispune păstrarea documentelor și datelor relevante (vezi „Conservarea documentelor")
- **Revizuire zilnică sau mai deasă**: gestionare activă până la rezolvarea sau reducerea riscului
- **Raportare către conducere**: include riscul în raportarea de risc către administratori
- **Notificări către autorități**: fă notificările cerute de lege (de exemplu art. 33 GDPR, 72 de ore, pentru încălcarea securității datelor)

**Exemple**:
- Litigiu în curs, cu expunere semnificativă
- Încălcarea securității datelor cu caracter personal, cu risc ridicat pentru persoanele vizate
- Procedură sancționatorie a unei autorități
- Încălcare gravă a unui contract esențial, de către societate sau împotriva ei
- Urmărire penală sau percheziție
- Pretenție credibilă de încălcare a unui drept de proprietate intelectuală privind un produs sau serviciu de bază

## Conservarea documentelor (echivalentul „litigation hold")

Dreptul românesc nu are o instituție identică cu litigation hold, dar riscul de a nu putea prezenta documentele este real. Din extrase rezultă:
- instanța poate ordona partea adversă să înfățișeze un înscris, dacă este comun părților, dacă partea s-a referit la el sau dacă legea o obligă (art. 293 alin. (1) și (2) C. pr. civ.); terțul care deține un înscris poate fi citat să îl aducă în instanță, iar reprezentanții persoanei juridice pot fi citați ca martori (art. 297 alin. (1) și (2) C. pr. civ.);
- în procesul penal, organul de urmărire penală sau instanța poate dispune persoanei fizice sau juridice să prezinte și să predea înscrisuri sau obiecte ce pot servi ca mijloc de probă (art. 170 alin. (1) C. pr. pen.) și să comunice date informatice aflate în posesia sa (art. 170 alin. (2) lit. a) C. pr. pen.).

Practic: când un litigiu sau o investigație devine probabilă (risc PORTOCALIU sau ROȘU), cere în scris oprirea ștergerii automate și păstrarea e-mailurilor, mesajelor, contractelor și registrelor relevante.

## Confidențialitatea documentelor de risc

Un memo de risc conține evaluări sincere, deci trebuie tratat cu grijă.
- Marchează-l „Confidențial – comunicare juridică internă" și limitează circulația la cei care au nevoie să îl cunoască.
- Nu presupune că documentul este protejat automat. În România, secretul profesional este al avocatului (art. 11 din Legea nr. 51/1995), iar înscrisurile cu comunicări între avocat și client sunt exceptate de la ridicare, în condițiile art. 34 alin. (2) din Legea nr. 51/1995. Consilierul juridic are obligația de a respecta secretul și confidențialitatea activității sale (art. 16 din Legea nr. 514/2003), dar din extrase nu rezultă pentru comunicările lui o protecție echivalentă celei a avocatului. Redactează deci memoriile cu grijă: fapte și analiză, fără formulări inutil de categorice.
- Când riscul este mare, ia în calcul ca analiza să fie cerută și primită de la un avocat extern, în cadrul unui contract de asistență juridică.
- Verifică forma la zi a legilor citate prin `~~legislație`.

## Standarde de documentare a evaluărilor de risc

### Formatul memoriului de evaluare a riscului

Orice evaluare formală se documentează astfel:

```
## Evaluarea riscului juridic

**Data**: [data evaluării]
**Evaluator**: [persoana care face evaluarea]
**Subiect**: [descrierea situației evaluate]
**Confidențial – comunicare juridică internă**: [Da/Nu]

### 1. Descrierea riscului
[Descriere clară și concisă a riscului juridic]

### 2. Context
[Faptele relevante, istoricul și contextul comercial]

### 3. Analiza riscului

#### Evaluarea gravității: [1-5] - [Etichetă]
[Motivarea, inclusiv expunerea financiară posibilă, impactul operațional și cel reputațional]

#### Evaluarea probabilității: [1-5] - [Etichetă]
[Motivarea, inclusiv precedent, evenimente declanșatoare și situația actuală]

#### Scor de risc: [Scor] - [VERDE/GALBEN/PORTOCALIU/ROȘU]

### 4. Factori agravanți
[Ce factori cresc riscul]

### 5. Factori atenuanți
[Ce factori scad riscul sau limitează expunerea]

### 6. Variante de atenuare

| Varianta | Eficacitate | Cost/efort | Recomandată? |
|---|---|---|---|
| [Varianta 1] | [Mare/Medie/Mică] | [Mare/Medie/Mică] | [Da/Nu] |
| [Varianta 2] | [Mare/Medie/Mică] | [Mare/Medie/Mică] | [Da/Nu] |

### 7. Abordarea recomandată
[Cursul de acțiune recomandat, cu motivare]

### 8. Risc rezidual
[Nivelul de risc așteptat după aplicarea măsurilor recomandate]

### 9. Plan de monitorizare
[Cum și cât de des se monitorizează; evenimentele care cer reevaluare]

### 10. Pașii următori
1. [Acțiunea 1 - Responsabil - Termen]
2. [Acțiunea 2 - Responsabil - Termen]

### 11. Temei legal
[Articolele citate, cu actul, data formei și sursa (extras / ~~legislație); „neverificat" unde este cazul]
```

### Fișa din registrul de riscuri

Pentru evidența echipei:

| Câmp | Conținut |
|---|---|
| ID risc | Identificator unic |
| Data identificării | Când a fost identificat riscul |
| Descriere | Descriere pe scurt |
| Categorie | Contractual, Reglementar, Litigii, Proprietate intelectuală, Date personale, Muncă, Societar, Concurență, Altele |
| Gravitate | 1-5, cu etichetă |
| Probabilitate | 1-5, cu etichetă |
| Scor de risc | Scorul calculat |
| Nivel de risc | VERDE / GALBEN / PORTOCALIU / ROȘU |
| Responsabil | Persoana care monitorizează |
| Măsuri de atenuare | Controalele existente |
| Stare | Deschis / Atenuat / Acceptat / Închis |
| Data reviziei | Următoarea revizuire programată |
| Observații | Context suplimentar |

## Când apelezi la un avocat extern

Consilierul juridic intern poate consilia și reprezenta persoana juridică cu care are raport de muncă (art. 4 din Legea nr. 514/2003). Pentru situațiile de mai jos este totuși recomandat sau necesar un avocat extern.

### Angajare obligatorie (în practică)
- **Investigații penale sau percheziții**: orice solicitare de predare de înscrisuri sau date de la organele de urmărire penală (art. 170 C. pr. pen.), orice percheziție sau suspiciune de răspundere penală a societății sau a angajaților (art. 135-137 C. pen.)
- **Inspecții inopinate ale Consiliului Concurenței**: inspecțiile din art. 38-39 din Legea nr. 21/1996, mai ales cele pe bază de autorizare judiciară
- **Litigii cu miză mare**: orice proces în care societatea este reclamantă sau pârâtă și expunerea este semnificativă
- **Proceduri de insolvență**: deschiderea procedurii la societate sau la un partener important, inclusiv riscul acțiunii în atragerea răspunderii administratorilor (art. 169 din Legea nr. 85/2014)
- **Investigații ANSPDCP cu risc de amendă**: control sau anchetă care poate duce la sancțiuni în temeiul art. 83 GDPR (vezi și art. 14 și 18 din Legea nr. 102/2005)

### Angajare puternic recomandată
- **Probleme juridice noi**: chestiuni nesoluționate, în care poziția societății poate crea precedent
- **Complexitate de jurisdicție**: situații cu elemente străine, drept străin sau cerințe contradictorii din state diferite
- **Expunere financiară importantă**: riscuri peste pragul de toleranță al societății
- **Expertiză specializată**: concurență, proprietate intelectuală, drept fiscal, achiziții publice etc.
- **Schimbări legislative**: reglementări noi cu impact material, care cer un program de conformare
- **Tranzacții complexe**: fuziuni, achiziții, due diligence, structurare, aprobări ale autorităților

### De luat în calcul
- **Dispute contractuale complexe**: dezacorduri majore asupra interpretării unui contract cu o contraparte importantă
- **Probleme de muncă**: pretenții sau posibile pretenții privind concedieri, discriminare, hărțuire sau avertizori
- **Incidente cu date personale**: posibile încălcări ale securității datelor care pot atrage obligații de notificare (art. 33 și 34 GDPR)
- **Dispute de proprietate intelectuală**: pretenții primite sau avute în vedere privind produse sau servicii importante
- **Dispute cu asigurătorii**: dezacord privind acoperirea unor daune importante

### Alegerea avocatului extern

Când recomanzi un avocat extern, sugerează utilizatorului să aibă în vedere:
- expertiza în materia relevantă
- experiența în jurisdicția aplicabilă (inclusiv în fața instanțelor și autorităților din România)
- cunoașterea domeniului de activitate al societății
- verificarea conflictelor de interese
- așteptările bugetare și modul de remunerare (onorariu pe oră, forfetar, combinat, de succes)
- relațiile existente (avocați colaboratori, mandate anterioare)

## Note

- Păstrează un registru de riscuri unic și actualizează-l la fiecare reevaluare.
- Verifică starea actelor citate în `references/acte.md`; pentru orice articol care nu este în extrase, folosește `~~legislație` sau `legislatie-ro`.
- Jurisprudența instanțelor de drept comun nu este în corpusul pluginului: pentru practica judiciară recomandă cercetare separată sau avocat extern.
