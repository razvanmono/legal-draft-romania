---
name: review-contract
description: Analizează un contract față de playbook-ul de negociere al organizației, în dreptul românesc, semnalează abaterile (VERDE/GALBEN/ROȘU), propune reformulări și evaluează impactul comercial. Folosește-l când revizuiești contracte cu furnizori, clienți, parteneri sau licențiați, când ai nevoie de o analiză clauză cu clauză față de pozițiile standard, când verifici clauze de răspundere, clauză penală, termene de plată, cesiune de drepturi de autor, acord de prelucrare a datelor sau clauze neuzuale ori când pregătești o strategie de negociere cu propuneri prioritizate și poziții de rezervă.
argument-hint: "<fișierul, linkul sau textul contractului>"
---

# /review-contract -- Analiza unui contract față de playbook

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Analizează un contract față de playbook-ul de negociere al organizației, sub legea română. Parcurge fiecare clauză, semnalează abaterile, propune reformulări (redline) și evaluează impactul comercial.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită.

## Utilizare

```
/review-contract <fișierul sau linkul contractului>
```

Analizează contractul: @$1

## Temei legal: citește extrasele înainte să citezi

Trimiterile la lege din analiză se sprijină pe extrasele din `references/`, copiate cuvânt cu cuvânt din corpusul de legislație. Nu cita articole din memorie.

| Fișier | La ce folosește în acest skill |
|---|---|
| `references/acte.md` | Starea fiecărui act (în vigoare / abrogat), data ultimei versiuni și a ultimei verificări față de sursa oficială |
| `references/contracte-cod-civil.md` | Codul civil: clauze standard și neuzuale, impreviziune, denunțare unilaterală, cesiunea contractului, forță majoră, clauze privind răspunderea, daune-interese, clauză penală, rezoluțiune și reziliere, garanția contra viciilor, prescripție |
| `references/plati-dobanzi.md` | OG nr. 13/2011 (dobânda legală) și Legea nr. 72/2013 (termene de plată și clauze abuzive între profesioniști) |
| `references/competenta-arbitraj.md` | Legea aplicabilă, alegerea instanței, convenția arbitrală (C. civ. și C. pr. civ.) |
| `references/confidentialitate-concurenta-pi.md` | Cesiunea drepturilor patrimoniale de autor (Legea nr. 8/1996), secrete comerciale, neconcurență |
| `references/date-personale.md` | GDPR (acordul de prelucrare, încălcări, transferuri) |
| `references/consumatori.md` | Legea nr. 193/2000 și alte acte de protecție a consumatorilor |

Reguli:
1. Înainte de a cita un articol, citește-l în extras. Citează în forma „art. 1.541 alin. (1) lit. b) din Codul civil", „art. 28 alin. (3) GDPR".
2. Verifică în `acte.md` rândurile „Stare" și „verificare față de sursa oficială". Dacă apare „verificare veche" sau „ATENȚIE: modificare nepreluată", spune că forma trebuie confirmată la zi.
3. Pentru orice articol care nu e în extrase, pentru forma la zi sau pentru forma de la data încheierii contractului, folosește `~~legislație` sau skill-ul `legislatie-ro`. Dacă nu poți verifica, scrie „neverificat" și nu inventa un număr de articol.
4. Separă textul legii de interpretare: întâi ce spune articolul, apoi ce înseamnă pentru contractul analizat.

## Fluxul de lucru

### Pasul 1: Primește contractul

Acceptă contractul în oricare dintre formele:
- **Fișier**: PDF, DOCX sau alt format
- **Link**: către un contract din `~~CLM`, din `~~cloud storage` (de exemplu Box, Egnyte, SharePoint) sau din alt sistem documentar
- **Text lipit** direct în conversație

Dacă nu există niciun contract, cere-l utilizatorului.

### Pasul 2: Adună contextul

Întreabă înainte de a începe:

1. **De ce parte ești?** (furnizor/prestator, client/beneficiar, licențiator, licențiat, partener sau altceva)
2. **Termenul-limită**: până când trebuie finalizat contractul? (influențează prioritizarea)
3. **Zone de interes**: ai griji speciale? (de exemplu „protecția datelor e critică", „vrem flexibilitate la durată", „cesiunea drepturilor de autor e miza principală")
4. **Contextul comercial**: valoarea contractului, importanța strategică, relația existentă.
5. **Calitatea celeilalte părți**: profesionist (societate, PFA) sau consumator? Schimbă regimul clauzelor și al termenelor de plată.

Dacă utilizatorul dă context parțial, continuă cu ce ai și notează ipotezele.

### Pasul 3: Încarcă playbook-ul

Caută playbook-ul organizației pentru analiza contractelor în setările locale (de exemplu `legal.local.md` sau alt fișier de configurare). Playbook-ul definește:
- **Pozițiile standard**: termenii preferați pentru fiecare tip important de clauză
- **Intervalele acceptabile**: termenii care pot fi agreați fără escaladare
- **Pragurile de escaladare**: termenii care cer avizul juristului senior sau al avocatului extern

**Dacă nu există playbook:**
- Spune utilizatorului că nu ai găsit unul
- Oferă două variante: (1) îl ajuți să-și definească pozițiile pentru clauzele principale; (2) faci o analiză generală, pe baza practicii comerciale uzuale și a normelor imperative din dreptul românesc
- Dacă mergi pe analiza generală, precizează că nu reflectă pozițiile specifice ale organizației

### Pasul 4: Analiza clauză cu clauză

1. **Identifică tipul contractului**: prestări servicii, SaaS, licență, vânzare, distribuție, parteneriat, achiziții etc. Tipul determină clauzele cu pondere mare.
2. **Stabilește calitatea clientului**: furnizor/prestator, client/beneficiar, licențiator, licențiat, partener. Analiza se schimbă fundamental (un plafon de răspundere avantajează părți diferite).
3. **Citește tot contractul** înainte de a semnala probleme. Clauzele se influențează (o despăgubire nelimitată poate fi atenuată de un plafon general de răspundere).
4. **Verifică dacă sunt clauze standard**: dacă contractul e formular al celeilalte părți, clauzele neînegociate pot cădea sub art. 1.202 și 1.203 din Codul civil (vezi mai jos).
5. **Analizează fiecare clauză importantă** față de playbook și **privește contractul în ansamblu**: echilibrul riscurilor și al condițiilor comerciale.

Acoperă cel puțin:

| Categorie de clauze | Puncte-cheie de verificat |
|---|---|
| **Limitarea răspunderii** | Plafon, reciprocitate, ce rămâne în afara plafonului, limitele art. 1.355 C. civ. |
| **Daune-interese** | Repararea integrală, previzibilitatea, clauze „daune indirecte, speciale, punitive" traduse din engleză |
| **Clauza penală și penalitățile** | Cuantum, cumul cu executarea, reducere de către instanță |
| **Despăgubiri și garanții pentru pretențiile terților** | Domeniu, reciprocitate, raportul cu plafonul |
| **Proprietate intelectuală** | Cesiunea drepturilor patrimoniale de autor, licențe, opere ale salariaților |
| **Date personale** | Acord de prelucrare (DPA), persoană împuternicită, subîmputerniciți, încălcări, transferuri |
| **Confidențialitate** | Domeniu, durată, excepții, restituire/distrugere |
| **Declarații și garanții** | Domeniu, excluderi, garanția contra viciilor |
| **Durată și încetare** | Durata, reînnoirea tacită, denunțare, reziliere, pact comisoriu, preaviz |
| **Clauze standard și neuzuale** | Acceptare expresă, în scris |
| **Forță majoră și impreviziune** | Definiție, notificare, drept de încetare |
| **Cesiunea contractului** | Consimțământ, schimbarea controlului |
| **Prescripție și termene** | Scurtarea sau prelungirea termenelor |
| **Legea aplicabilă și litigii** | Legea, instanța, arbitraj |
| **Asigurări** | Acoperire, sume minime, dovada asigurării |
| **Plată** | Termen, dobânzi, penalități, taxe, indexare |

Pentru fiecare clauză notează dacă e prezentă, absentă sau neobișnuită.

#### Ghid detaliat pe clauze

##### Limitarea răspunderii

**De verificat:**
- Plafonul (sumă fixă, multiplu al prețului sau lipsa plafonului) și dacă se aplică pe eveniment, pe an sau agregat
- Dacă plafonul e reciproc sau diferă pe părți
- Ce rămâne în afara plafonului
- Dacă excluderea răspunderii pentru anumite prejudicii e reciprocă

**Limita legală**: art. 1.355 alin. (1) din Codul civil: nu se poate exclude sau limita, prin convenții sau acte unilaterale, răspunderea pentru prejudiciul material cauzat altuia printr-o faptă săvârșită cu intenție sau din culpă gravă. Alin. (2) permite clauzele care exclud răspunderea pentru prejudiciile cauzate, printr-o simplă imprudență sau neglijență, bunurilor victimei. Alin. (3): răspunderea pentru vătămarea integrității fizice sau psihice ori a sănătății nu poate fi înlăturată sau diminuată decât în condițiile legii. Un plafon care nu lasă în afara lui intenția și culpa gravă este ineficient în acea măsură; semnalează-l și cere reformularea.

**Probleme frecvente:** plafon la o fracțiune din preț; excepții asimetrice sau atât de largi încât elimină plafonul; plafon doar pentru una dintre părți; clauză standard de limitare a răspunderii fără acceptare expresă în scris (art. 1.203 C. civ.).

##### Daune-interese

Dreptul român nu cunoaște categoria „consequential damages". Se lucrează cu: dreptul la daune-interese pentru prejudiciul care este consecința directă și necesară a neexecutării (art. 1.530 C. civ.), repararea integrală, care cuprinde pierderea efectiv suferită și beneficiul nerealizat (art. 1.531 alin. (1) și (2)), previzibilitatea prejudiciului la încheierea contractului, afară de neexecutarea intenționată sau din culpă gravă (art. 1.533) și diminuarea despăgubirii când creditorul a contribuit la prejudiciu sau putea să-l evite cu o minimă diligență (art. 1.534). Pentru plata cu întârziere a sumelor de bani, art. 1.535.

**De verificat:** clauzele traduse din engleză („nu răspund pentru daune indirecte, speciale, punitive, pierderi de profit") nu au un sens clar în dreptul român. Reformulează-le în termenii de mai sus: ce categorii de prejudicii se exclud (de exemplu beneficiul nerealizat), în ce limite și cu respectarea art. 1.355.

##### Clauza penală și penalitățile

**De verificat:** art. 1.538 alin. (2): în caz de neexecutare creditorul poate cere fie executarea în natură, fie clauza penală; art. 1.539: cumulul e posibil doar dacă penalitatea a fost stipulată pentru neexecutarea la timp sau în locul stabilit; art. 1.538 alin. (4): creditorul nu trebuie să dovedească prejudiciul. Instanța poate reduce penalitatea numai în cazurile din art. 1.541 alin. (1): executare parțială care a profitat creditorului sau penalitate vădit excesivă față de prejudiciul previzibil; stipulația contrară se consideră nescrisă (art. 1.541 alin. (3)). Art. 1.538 alin. (5) asimilează clauzei penale convenția prin care creditorul păstrează plata parțială la rezoluțiune sau reziliere din culpa debitorului.

**Probleme frecvente:** penalități zilnice fără plafon; penalități cumulate cu daune-interese și cu executarea fără temei; clauze care interzic reducerea judiciară.

##### Dobânzi și termene de plată

- **Dobânda**: părțile stabilesc liber rata (art. 1 alin. (1) din OG nr. 13/2011). Fără stipulație, se aplică dobânda legală (art. 2); în raporturile dintre profesioniști, dobânda legală penalizatoare este rata de referință plus 8 puncte procentuale (art. 3 alin. (2^1)). Plafonul dobânzii din art. 5 se aplică doar raporturilor care nu decurg din exploatarea unei întreprinderi, deci nu între profesioniști.
- **Termenul de plată între profesioniști**: maximum 60 de zile calendaristice; un termen mai lung e permis dacă nu este abuziv (art. 5 alin. (1) din Legea nr. 72/2013). Fără termen în contract, dobânda curge după 30 de zile (art. 3 alin. (3)).
- **Clauze abuzive între profesioniști**: art. 12-15 din Legea nr. 72/2013. Sunt abuzive de drept, printre altele, clauzele care exclud dobânzile penalizatoare sau le stabilesc sub dobânda legală penalizatoare (art. 14 lit. a)), cele care cer punere în întârziere pentru curgerea dobânzilor (lit. b)), cele care elimină daunele-interese suplimentare (lit. e)) și cele care fixează un termen pentru emiterea sau primirea facturii (lit. f)). Clauzele abuzive sunt lovite de nulitate absolută (art. 15 alin. (1)).
- **Daune minimale**: 40 euro pentru fiecare întârziere la plată (art. 10 alin. (1)); verifică dacă contractul le exclude.

##### Despăgubiri și garanții pentru pretențiile terților („indemnification")

Dreptul român nu are o reglementare proprie pentru „indemnification". Analizează clauza ca obligație contractuală de garanție sau de despăgubire și prin regulile răspunderii contractuale (art. 1.350 din Codul civil).

**De verificat:** reciprocitate; ce evenimente declanșează obligația (încălcarea drepturilor de proprietate intelectuală a unui terț, încălcarea securității datelor, vătămări corporale, încălcarea declarațiilor); dacă e acoperită de plafonul de răspundere sau în afara lui; procedura (notificare, dreptul de a conduce apărarea, dreptul de a tranzacționa); obligația de limitare a prejudiciului; dacă respectă art. 1.355 și, dacă e clauză standard, art. 1.203.

**Probleme frecvente:** despăgubire unilaterală pentru încălcarea drepturilor de proprietate intelectuală când ambele părți aduc drepturi; despăgubire pentru „orice încălcare” (practic anulează plafonul); lipsa dreptului de a conduce apărarea.

##### Proprietate intelectuală

În dreptul român nu există „work-for-hire". Se lucrează cu cesiunea drepturilor patrimoniale de autor (Legea nr. 8/1996).

**De verificat:**
- Dreptul de proprietate asupra creațiilor anterioare, fiecare parte își păstrează drepturile
- Conținutul cesiunii: contractul trebuie să prevadă drepturile transmise și, pentru fiecare, modalitățile de utilizare, durata, întinderea cesiunii și remunerația; absența oricăreia dă dreptul părții interesate să ceară rezilierea (art. 42 alin. (1)). Cesiunea poate fi limitată la anumite drepturi, teritoriu și durată; caracterul exclusiv trebuie prevăzut expres (art. 40 alin. (2) și (4))
- Cesiunea tuturor operelor viitoare ale autorului, nominalizate sau nu, este lovită de nulitate absolută (art. 42 alin. (2))
- Operele salariaților: în lipsa unei clauze contrare, drepturile asupra operelor create în atribuțiile de serviciu aparțin autorului; dacă există clauză de cesiune, ea cuprinde termenul, iar în lipsa lui acesta e de trei ani de la predare (art. 45 alin. (1)-(2)). Programele pentru calculator create de angajați în atribuțiile de serviciu aparțin angajatorului, în lipsa unei clauze contrare (art. 75)
- Licențe: întindere, exclusivitate, teritoriu, sublicențiere (art. 40 alin. (6): cesionarul neexclusiv nu poate ceda dreptul fără consimțământul expres al cedentului)
- Clauze de feedback

**Probleme frecvente:** cesiune ce ar putea cuprinde creațiile anterioare ale clientului; cesiune fără remunerație, durată sau modalități de utilizare; cesiune globală a creațiilor viitoare; clauze de feedback cu licență perpetuă și irevocabilă.

##### Date personale

**De verificat:** dacă e necesar un acord de prelucrare a datelor (DPA) și dacă are conținutul cerut de art. 28 alin. (3) GDPR (obiectul și durata prelucrării, natura și scopul, tipul de date, instrucțiuni documentate, confidențialitate, măsuri de securitate, asistență, ștergere sau returnare la final); calificarea părților (operator, persoană împuternicită de operator); subîmputerniciții (autorizare scrisă, specifică sau generală, cu informare despre modificări: art. 28 alin. (2)); notificarea încălcărilor (operatorul notifică autoritatea în cel mult 72 de ore, art. 33 alin. (1); persoana împuternicită înștiințează operatorul fără întârzieri nejustificate, art. 33 alin. (2)); transferurile către țări terțe (art. 44 și 46); audit și măsuri de securitate.

**Probleme frecvente:** lipsa DPA deși se prelucrează date; autorizare generală de subîmputerniciți fără informare; fără garanții la transferuri în afara SEE.

##### Durată și încetare

**De verificat:** durata inițială; **reînnoirea tacită** (clauză neuzuală, art. 1.203); denunțarea unilaterală: în contractele cu executare succesivă dreptul se exercită cu preaviz rezonabil (art. 1.276 alin. (2)); contractul pe durată nedeterminată poate fi denunțat de oricare parte cu preaviz rezonabil, iar clauza contrară sau stipularea unei prestații în schimbul denunțării se consideră nescrisă (art. 1.277); rezoluțiunea și rezilierea (art. 1.549-1.554): declarate prin notificare scrisă când părțile au convenit astfel, când debitorul e de drept în întârziere sau n-a executat în termenul din punerea în întârziere (art. 1.552 alin. (1)); **pactul comisoriu** produce efecte numai dacă indică expres obligațiile a căror neexecutare atrage rezoluțiunea sau rezilierea de drept, iar punerea în întârziere trebuie să indice condițiile în care operează (art. 1.553 alin. (1) și (3)); nu se poate cere rezoluțiunea pentru neexecutare de mică însemnătate (art. 1.551 alin. (1)); efectele încetării și tranziția (art. 1.554).

**Probleme frecvente:** durată inițială lungă fără denunțare; reînnoire tacită cu preaviz scurt; reziliere fără termen de remediere; pact comisoriu generic; asistență insuficientă la tranziție.

##### Clauze standard și clauze neuzuale (art. 1.202-1.203 din Codul civil)

Clauzele standard sunt cele stabilite în prealabil de una dintre părți pentru utilizare generală și repetată și incluse în contract fără negociere (art. 1.202 alin. (2)). Cele care prevăd în folosul celui care le propune limitarea răspunderii, denunțarea unilaterală, suspendarea executării, decăderea din drepturi ori din beneficiul termenului, limitarea dreptului de a opune excepții, restrângerea libertății de a contracta cu alte persoane, reînnoirea tacită, legea aplicabilă, clauza compromisorie sau derogările de la competența instanțelor produc efecte numai dacă sunt acceptate expres, în scris, de cealaltă parte (art. 1.203). **Verifică** dacă exemplarul semnat conține acceptarea expresă separată (semnătură distinctă pe clauză sau declarație de acceptare); dacă lipsește, notează riscul de ineficiență.

##### Forță majoră și impreviziune

Forța majoră: eveniment extern, imprevizibil, absolut invincibil și inevitabil; părțile pot conveni altfel (art. 1.351 alin. (1)-(2)). Verifică lista evenimentelor, notificarea, durata după care se poate înceta contractul. Impreviziunea (art. 1.271): instanța poate adapta sau înceta contractul dacă executarea a devenit excesiv de oneroasă printr-o schimbare excepțională, cu condițiile alin. (3), printre care debitorul să nu-și fi asumat riscul; verifică dacă contractul exclude sau își asumă acest risc.

##### Cesiunea contractului

Substituirea unui terț în contract cere consimțământul celeilalte părți, dacă prestațiile nu sunt integral executate (art. 1.315 alin. (1)); cesiunea se face în forma cerută pentru contractul cedat (art. 1.316); consimțământul poate fi dat anticipat, caz în care efectele se produc de la notificare sau acceptare (art. 1.317 alin. (1)). Verifică consimțământul, schimbarea controlului, excepțiile pentru societățile afiliate. Pentru preluarea creanțelor ca atare (nu a contractului) folosește `~~legislație`.

##### Prescripție

Termenul general e de 3 ani (art. 2.517 C. civ.). Părțile pot modifica durata termenelor de prescripție prin acord expres, între 1 și 10 ani (art. 2.515 alin. (3)-(4)); regula nu se aplică acțiunilor derivate din contractele de adeziune, de asigurare și celor supuse legislației consumatorilor (alin. (5)); orice convenție contrară e nulă absolut (alin. (6)). Verifică clauzele care scurtează sau prelungesc termenele.

##### Legea aplicabilă și litigii

Citește `references/competenta-arbitraj.md`. Verifică:
- **Legea aplicabilă**: pentru obligațiile contractuale se determină potrivit dreptului Uniunii Europene (art. 2.640 alin. (1) C. civ.); pentru regulile din reglementarea UE folosește `~~legislație`. Dacă e clauză standard, necesită acceptare expresă (art. 1.203)
- **Alegerea instanței**: părțile pot conveni în scris altă instanță, în afară de competența exclusivă (art. 126 alin. (1) C. pr. civ.); în litigiile cu consumatorii, alegerea se poate face doar după nașterea dreptului la despăgubire, iar convenția contrară e nescrisă (art. 126 alin. (2)). Pentru raporturi cu element de extraneitate: art. 1.067 și 1.068 C. pr. civ.
- **Arbitrajul**: convenția arbitrală se încheie în scris, sub sancțiunea nulității (art. 548 alin. (1) C. pr. civ.); clauza compromisorie trebuie să arate modalitatea de numire a arbitrilor, sub sancțiunea nulității, iar la arbitrajul instituționalizat e suficientă trimiterea la instituție sau la regulile ei (art. 550 alin. (1))
- Nu căuta echivalente pentru „jury waiver", „class action waiver" sau „prevailing party attorney's fees": nu există ca instituții. Cheltuielile de judecată pot fi analizate fără trimitere la un articol din extrase; pentru text folosește `~~legislație`.
- Lipsa unei etape de negociere amiabilă înainte de litigiu

##### Contracte cu consumatori

Dacă cealaltă parte e consumator, verifică clauzele abuzive: o clauză neînegociată direct este abuzivă dacă, contrar bunei-credințe, creează în detrimentul consumatorului un dezechilibru semnificativ între drepturi și obligații (art. 4 alin. (1) din Legea nr. 193/2000); clauzele abuzive nu produc efecte față de consumator (art. 6). Lista clauzelor abuzive din anexa legii nu este în extrase: ia-o de pe portalul legislativ sau prin `~~legislație`.

### Pasul 5: Semnalează abaterile

Clasifică fiecare abatere de la playbook pe trei niveluri.

#### VERDE -- Acceptabil

Clauza respectă sau depășește poziția standard. Variațiile minore sunt rezonabile comercial și nu cresc semnificativ riscul.

**Exemple:**
- Plafon de răspundere la 18 luni de preț, când standardul e 12 luni (mai bine pentru client)
- Obligație de confidențialitate de 2 ani, când standardul e 3 ani (mai scurtă, dar rezonabilă)
- Instanță competentă la sediul unei curți de apel din apropiere, când preferința e Tribunalul București

**Acțiune**: notează pentru informare. Nu e nevoie de negociere.

#### GALBEN -- De negociat

Clauza iese din poziția standard, dar în limite negociabile. Termenul e frecvent pe piață, dar nu e cel preferat. Cere atenție și probabil negociere, nu escaladare.

**Exemple:**
- Plafon la 6 luni de preț, când standardul e 12 luni
- Garanție pentru încălcarea drepturilor de proprietate intelectuală unilaterală, când standardul e reciproc
- Reînnoire tacită cu preaviz de 60 de zile, când standardul e 90
- Termen de plată de 60 de zile, când standardul e 30 (în limita art. 5 alin. (1) din Legea nr. 72/2013)

**Acțiune**: generează o reformulare precisă, oferă o poziție de rezervă și estimează impactul comercial al acceptării față de negociere.

#### ROȘU -- Escaladează

Clauza iese din intervalul acceptabil, atinge un prag de escaladare sau creează un risc material. Cere avizul juristului senior, al avocatului extern sau acordul decidentului de business.

**Exemple:**
- Răspundere nelimitată sau excluderea răspunderii inclusiv pentru culpă gravă (ineficientă în măsura art. 1.355 alin. (1) din Codul civil, dar semnalează un risc de negociere și trebuie corectată)
- Despăgubire unilaterală largă, fără plafon
- Cesiunea creațiilor anterioare sau a tuturor operelor viitoare (nulă, art. 42 alin. (2) din Legea nr. 8/1996)
- Lipsa unui acord de prelucrare a datelor când se prelucrează date personale
- Neconcurență sau exclusivitate nerezonabilă
- Clauze neuzuale incluse în formular fără acceptare expresă, pe care cealaltă parte se bazează

**Acțiune**: explică riscul, propune o alternativă uzuală pe piață, estimează expunerea și recomandă calea de escaladare.

### Pasul 6: Redactează reformulările

Pentru fiecare abatere GALBENĂ și ROȘIE oferă:
- **Textul actual**: citează clauza
- **Reformularea propusă**: text precis, gata de inserat
- **Motivarea**: scurtă, potrivită pentru a fi trimisă contrapărții
- **Prioritatea**: obligatorie sau de dorit

#### Bune practici

Fii precis (text gata de inserat), echilibrat și motivat în termeni pe care îi poate citi avocatul contrapărții; oferă poziții de rezervă pentru punctele GALBENE; marchează ce e obligatoriu și ce poate fi cedat; adaptează tonul la relație (furnizor nou, partener strategic, furnizor de masă). Scrie reformularea în limba contractului, iar analiza în română.

#### Format de reformulare

```
**Clauza**: [articolul și denumirea clauzei]
**Textul actual**: „[citat exact din contract]"
**Reformularea propusă**: „[text alternativ; adăugirile îngroșate, eliminările tăiate conceptual]"
**Motivare**: [1-2 propoziții, potrivite pentru a fi arătate contrapărții]
**Prioritate**: [Obligatorie / Importantă / De dorit]
**Poziție de rezervă**: [alternativa dacă propunerea e respinsă]
```

#### Cadrul de prioritizare a negocierii

**Nivelul 1 -- Obligatorii (fără ele nu se semnează):**
- Răspundere nelimitată sau protecții insuficiente
- Lipsa cerințelor de protecție a datelor pentru date reglementate
- Clauze de proprietate intelectuală care pun în pericol bunuri esențiale
- Termeni contrari normelor imperative

**Nivelul 2 -- Importante (preferințe puternice):** ajustări ale plafonului în interval, domeniul și reciprocitatea despăgubirilor, flexibilitate la încetare, drept de audit.

**Nivelul 3 -- De dorit (se pot ceda):** legea sau instanța preferată, termene de preaviz, definiții, dovada asigurărilor.

**Strategie**: începe cu nivelul 1. Cedează din nivelul 3 pentru a obține nivelul 2. Nu ceda din nivelul 1 fără escaladare.

### Pasul 7: Rezumatul impactului comercial

- **Evaluarea generală a riscului**: profilul de risc al contractului
- **Primele 3 probleme**: cele mai importante puncte
- **Strategia de negociere**: abordarea recomandată (cu ce începi, ce cedezi)
- **Calendar**: factori de urgență care influențează negocierea

### Pasul 8: Rutarea prin `~~CLM` (dacă e conectat)

Dacă e conectat un sistem de gestiune a contractelor, recomandă fluxul de aprobare după tipul de contract și nivelul de risc (aprobare standard, jurist senior, avocat extern) și notează aprobările cerute de valoare sau de riscurile semnalate. Altfel, treci peste acest pas.

## Format de rezultat

```
## Rezumatul analizei contractului

**Document**: [denumirea contractului]
**Părți**: [părțile și rolurile lor]
**Poziția dumneavoastră**: [furnizor/client etc.]
**Termen**: [dacă s-a dat]
**Baza analizei**: [Playbook / Standarde generale]

## Concluzii principale

[Primele 3-5 probleme, cu nivelul de severitate]

## Analiza clauză cu clauză

### [Categoria clauzei] -- [VERDE/GALBEN/ROȘU]
**Contractul prevede**: [rezumatul clauzei]
**Poziția din playbook**: [standardul propriu]
**Abaterea**: [descrierea]
**Temei legal**: [articolul, citat din extras, cu data formei și mențiunea „neverificat" dacă e cazul]
**Impact comercial**: [ce înseamnă practic]
**Reformulare propusă**: [text, pentru GALBEN și ROȘU]

[Repetă pentru fiecare clauză importantă]

## Strategia de negociere

[Abordare, priorități, concesii posibile]

## Pașii următori

[Acțiuni concrete]
```

## Note

- Dacă contractul e într-o altă limbă decât româna, analizează-l în română și propune reformulările în limba contractului. Întreabă dacă utilizatorul vrea și o traducere.
- Pentru contracte foarte lungi (peste 50 de pagini), oferă să te concentrezi întâi pe secțiunile cu cea mai mare pondere, apoi să faci analiza completă.
- Nu interpreta forma actuală a legii din memorie: confirmă la zi prin `~~legislație` ori pe portalul oficial (`legislatie.just.ro`).
- Reamintește mereu că analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită pentru decizii juridice.
