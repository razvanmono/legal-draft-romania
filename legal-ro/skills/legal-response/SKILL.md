---
name: legal-response
description: Generează un răspuns la o solicitare juridică frecventă, pe baza șabloanelor configurate, cu verificări de escaladare pentru situațiile în care nu trebuie folosit un răspuns-șablon. Folosește-l pentru cereri ale persoanelor vizate (GDPR), notificări de păstrare a documentelor când se anticipează un litigiu sau o investigație, întrebări de confidențialitate, întrebări juridice ale furnizorilor, cereri de NDA de la echipele de business, solicitări de la instanțe și autorități (adrese pentru înscrisuri, citații, cereri ale organelor de urmărire penală, ale organului fiscal, ale ANSPDCP sau ale Consiliului Concurenței), popriri la care societatea este terț poprit, somații de plată, procese-verbale de contravenție și notificări către asigurător.
argument-hint: "[tipul-solicitării]"
---

# /legal-response -- Generare răspuns din șabloane

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Generează un răspuns la o solicitare juridică frecventă, pe baza șabloanelor configurate. Personalizează răspunsul cu detaliile cazului și include condiții de escaladare pentru situațiile în care nu trebuie folosit un răspuns-șablon.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită. Răspunsurile generate trebuie revizuite de un jurist înainte de trimitere, mai ales comunicările reglementate.

## Temei legal: citește extrasele înainte să citezi

| Fișier din `references/` | La ce folosește |
|---|---|
| `date-personale.md` | GDPR (art. 12, 15, 17, 21, 33, 34), Legea nr. 506/2004, Legea nr. 102/2005 (ANSPDCP) |
| `litigii-procedura.md` | Codul de procedură civilă (înscrisuri, amenzi judiciare, poprire, somație și ordonanță de plată), OG nr. 2/2001 (contravenții), Codul de procedură penală, Codul de procedură fiscală, Legea nr. 21/1996 (inspecții), Legea nr. 51/1995 și Legea nr. 514/2003 (secret profesional) |
| `acte.md` | Starea fiecărui act: în vigoare / abrogat, ultima versiune, verificarea față de sursa oficială |

Înainte de a cita un articol, citește-l în extras (caută după `### Art. N`). Verifică rândul „Stare" și „verificare față de sursa oficială" al actului. Pentru orice alt articol sau pentru forma la zi folosește `~~legislație` sau skill-ul `legislatie-ro`. Nu scrie numere de articol, termene sau cuantumuri din memorie; ce nu poți verifica, marchează „neverificat".

## Invocare

```
/legal-response [tipul-solicitării]
```

Tipuri frecvente:
- `dsr` sau `cerere-persoana-vizata` -- cereri de acces, ștergere, rectificare, opoziție
- `pastrare` sau `conservare` -- notificări de păstrare a documentelor
- `confidentialitate` -- întrebări privind datele personale
- `furnizor` -- întrebări juridice ale furnizorilor
- `nda` -- cereri de NDA de la echipele de business
- `autoritate` -- solicitări de la instanțe și autorități
- `poprire` -- adresă de înființare a popririi
- `somatie` -- somații de plată, ordonanțe de plată, procese-verbale de contravenție
- `asigurator` -- notificări către asigurător
- `custom` -- șablon propriu

Dacă nu se indică tipul, întreabă utilizatorul ce fel de răspuns are nevoie și arată categoriile disponibile.

## Flux de lucru

### Pasul 1: Identifică tipul solicitării

Preia tipul de la utilizator. Dacă e ambiguu, arată categoriile și cere clarificări.

### Pasul 2: Încarcă șablonul

Caută șabloane în setările locale (de exemplu `legal.local.md` sau un director de șabloane).

**Dacă există șabloane configurate**: încarcă șablonul potrivit și identifică variabilele necesare (destinatar, date, detalii).

**Dacă nu există**: anunță utilizatorul, oferă-te să creezi un șablon (vezi Ghidul de creare a șabloanelor) și propune o structură implicită rezonabilă.

### Pasul 3: Verifică condițiile de escaladare

Înainte de a genera orice răspuns, evaluează dacă situația are caracteristici care exclud un răspuns-șablon.

#### Condiții universale de escaladare (pentru toate categoriile)
- Este vorba de un litigiu sau de o investigație potențială
- Solicitarea vine de la o autoritate: instanță, organe de urmărire penală, organ fiscal, ANSPDCP, Consiliul Concurenței sau alt organ de control
- Răspunsul ar putea crea un angajament juridic ori o renunțare la un drept
- Există risc de răspundere penală
- Este implicată sau probabilă atenția presei
- Situația nu are precedent în echipă
- Sunt implicate mai multe jurisdicții cu cerințe contradictorii
- Sunt implicați membri ai conducerii sau ai consiliului de administrație

#### Cereri ale persoanelor vizate
- Cererea vizează sau vine din partea unui minor
- Cererea vine de la o autoritate, nu de la o persoană fizică
- Datele sunt supuse unei păstrări pentru un litigiu sau o investigație
- Solicitantul este angajat sau fost angajat aflat într-un conflict sau litigiu de muncă
- Cererea este neobișnuit de largă sau pare o „expediție de pescuit"
- Datele sunt prelucrate într-o altă jurisdicție cu cerințe specifice
- Sunt vizate categorii speciale de date (sănătate, biometrice, genetice; art. 9 alin. (1) GDPR)

#### Păstrarea documentelor
- Există risc de răspundere penală
- Sfera păstrării este neclară, contestată sau prea largă
- Sunt întrebări dacă anumite date intră în sferă
- Există notificări anterioare pentru același litigiu sau unul conex
- Măsura afectează semnificativ activitatea curentă
- Păstrarea intră în conflict cu o obligație de ștergere (de exemplu limitarea stocării, art. 5 alin. (1) lit. e) GDPR; ștergerea, art. 17 GDPR, cu excepția din art. 17 alin. (3) lit. e))
- Un destinatar contestă sfera notificării

#### Întrebări ale furnizorilor
- Există un litigiu sau o încălcare potențială a contractului
- Furnizorul amenință cu acțiune în justiție sau cu încetarea
- Întrebarea privește conformitatea cu reglementări, nu doar clauze contractuale
- Răspunsul ar putea crea un angajament sau o renunțare
- Răspunsul ar putea afecta o negociere în curs

#### Cereri de NDA
- Contrapartea este concurent
- NDA vizează informații clasificate
- Contextul sugerează o tranzacție de fuziune sau achiziție
- Obiectul este neobișnuit (date pentru antrenarea inteligenței artificiale, date biometrice etc.)

#### Solicitări de la instanțe și autorități, popriri, somații, procese-verbale
- **Necesită ÎNTOTDEAUNA verificarea unui jurist** (șabloanele sunt doar puncte de pornire)
- Probleme de secret profesional sau de confidențialitate (de exemplu art. 294 alin. (1) pct. 2 din Codul de procedură civilă)
- Sunt implicate date ale unor terți
- Probleme transfrontaliere
- Termen nerezonabil sau termen aproape de expirare (vezi Categoriile 6-8)

**Când se detectează o condiție de escaladare**:
1. **Oprește-te**: nu genera un răspuns-șablon
2. **Alertează**: informează utilizatorul că a fost detectată o condiție de escaladare
3. **Explică**: ce condiție și de ce contează
4. **Recomandă**: calea de escaladare potrivită (jurist senior, avocat extern, persoană din echipă)
5. **Oferă**: un proiect pentru analiza juristului, marcat „PROIECT - NUMAI PENTRU ANALIZA JURISTULUI", nu un răspuns final

### Pasul 4: Culege detaliile

**Cerere a persoanei vizate**: numele și datele de contact ale solicitantului; tipul cererii (acces, ștergere, rectificare, portabilitate, opoziție); datele vizate; temeiul legal; data primirii și termenul de răspuns.

**Păstrarea documentelor**: denumirea și numărul de referință al cauzei; persoanele care trebuie să păstreze; sfera (perioadă, tipuri de date, sisteme); avocatul extern; data intrării în vigoare.

**Întrebare a furnizorului**: furnizorul; contractul de referință; întrebarea; clauzele relevante.

**Cerere de NDA**: echipa solicitantă și persoana de contact; contrapartea; scopul; mutual sau unilateral; cerințe speciale.

**Solicitare de la autoritate, poprire, somație, proces-verbal**: emitentul și numărul actului; data comunicării sau înmânării (de aici curg termenele); temeiul invocat; sumele sau documentele vizate; termenul fixat.

### Pasul 5: Generează răspunsul

Completează șablonul cu detaliile culese. Asigură-te că răspunsul:
- Are ton adecvat (profesionist, clar, fără limbaj excesiv de juridic pentru public de business)
- Conține elementele legale necesare tipului de răspuns
- Indică date, termene și obligații concrete
- Oferă pași clari pentru destinatar
- Include avertismentele necesare

Prezintă proiectul utilizatorului pentru revizuire înainte de trimitere.

#### Ghid de personalizare

**Personalizare obligatorie**: nume, date și numere de referință corecte; faptele concrete; reglementarea aplicabilă; termenele calculate din data primirii; semnătura și datele de contact.

**Ajustarea tonului** după destinatar (intern sau extern, persoană fizică sau autoritate), relație, sensibilitate și urgență. Verifică dacă reglementările citate corespund cazului și folosește terminologie juridică adecvată.

### Pasul 6: Crearea unui șablon (dacă nu există)

Parcurge Ghidul de creare a șabloanelor, prezintă șablonul finalizat spre revizuire și sugerează salvarea lui în setările locale.

## Categorii de răspunsuri

### 1. Cereri ale persoanelor vizate

**Subcategorii**: confirmare de primire; cerere de verificare a identității; răspuns de soluționare (acces, ștergere, rectificare, opoziție); refuz parțial sau total motivat; notificare de prelungire.

**Repere legale** (din `date-personale.md`):
- Termen: fără întârzieri nejustificate, cel mult o lună de la primire; prelungire cu două luni, cu informarea persoanei în termen de o lună și motivele (art. 12 alin. (3) GDPR)
- Refuz: informarea persoanei în cel mult o lună despre motive, despre plângerea la autoritatea de supraveghere și calea de atac judiciară (art. 12 alin. (4)); plângerea la ANSPDCP: art. 20 alin. (1) din Legea nr. 102/2005
- Gratuitate, cu excepția cererilor vădit nefondate sau excesive (art. 12 alin. (5)); îndoieli privind identitatea (art. 12 alin. (6))
- Drepturi: acces (art. 15), ștergere cu excepțiile din alin. (3) (art. 17), opoziție, inclusiv la marketing direct (art. 21)

**Structură de șablon**:
```
Subiect: Cererea dumneavoastră privind datele personale - Ref. {{request_id}}

Stimate {{requester_name}},

Am primit cererea dumneavoastră din {{request_date}} de [acces/ștergere/rectificare/opoziție] privind datele cu caracter personal, în temeiul art. [..] din Regulamentul (UE) 2016/679.

[Confirmare / cerere de verificare a identității / soluționare / motivele refuzului]

Vă vom comunica răspunsul pe fond până la {{response_deadline}}.

[Date de contact]
[Informare privind dreptul de a depune plângere la ANSPDCP]
```

### 2. Păstrarea documentelor

Dreptul românesc nu cunoaște procedura de discovery. Obligațiile și riscurile pe care le anticipează o notificare internă de păstrare sunt, în extrase:
- Prezentarea înscrisurilor la cererea instanței: de către partea adversă (art. 293 C. pr. civ.), de către terț (art. 297), de către o autoritate (art. 298); cazurile de respingere, inclusiv secretul legal (art. 294); amendă judiciară pentru neprezentarea unui înscris la termen (art. 187 alin. (1) pct. 2 lit. f)) sau pentru refuzul unei autorități ori al altei persoane de a comunica la termen datele cerute de instanță (lit. g))
- Procesul penal: conservarea datelor informatice la ordonanța procurorului (art. 154 C. pr. pen., alin. (2)-(3): cel mult 60 de zile, prelungibil o dată cu cel mult 30 de zile) și predarea de înscrisuri sau date (art. 170)
- Inspecții ale Consiliului Concurenței: puteri de inspecție (art. 38 din Legea nr. 21/1996), inspecții cu autorizare judiciară (art. 39), amenzi pentru refuz sau documente incomplete (art. 53)

**Subcategorii**: notificare inițială către persoanele care păstrează; reamintire periodică; modificare de sferă; încetare.

**Elemente-cheie**: denumirea și referința cauzei; obligația clară de păstrare; sfera (perioadă, tipuri de date, sisteme, comunicări); interdicția de a șterge, distruge sau modifica; contact; confirmarea primirii.

**Structură de șablon**:
```
Subiect: NOTIFICARE DE PĂSTRARE A DOCUMENTELOR - {{matter_name}} - Acțiune necesară

CONFIDENȚIAL – COMUNICARE JURIDICĂ INTERNĂ

Stimate {{custodian_name}},

Primiți această notificare pentru că puteți deține documente, comunicări sau date relevante pentru cauza de mai sus, în care se anticipează un litigiu sau o investigație.

OBLIGAȚIA DE PĂSTRARE:
Începând de acum, trebuie să păstrați toate documentele și datele electronice privind:
- Obiect: {{hold_scope}}
- Perioadă: de la {{start_date}} până în prezent
- Tipuri de documente: {{document_types}}

NU ștergeți, nu distrugeți, nu modificați și nu aruncați materiale potențial relevante.

[Instrucțiuni pentru sisteme, e-mail, chat, fișiere locale]

Confirmați primirea până la {{acknowledgment_deadline}}.

Pentru întrebări: {{legal_contact}}.
```

### 3. Întrebări despre confidențialitate și date

**Subcategorii**: cookie-uri și tehnologii similare (art. 4 alin. (5) din Legea nr. 506/2004); politica de confidențialitate; împărțirea datelor cu terți; datele minorilor; transferuri transfrontaliere (art. 44 și 46 GDPR).

**Elemente-cheie**: trimitere la nota de informare a organizației; răspunsuri concrete pe practicile actuale; linkuri către documentația relevantă; contactul echipei de confidențialitate (sau al DPO).

### 4. Întrebări juridice ale furnizorilor

**Subcategorii**: stadiul contractului; cerere de modificare; certificări de conformitate; cereri de audit; certificate de asigurare.

**Elemente-cheie**: trimitere la contractul aplicabil; răspunsul concret; rezerve sau limitări; pașii următori și termenul.

### 5. Cereri de NDA

**Subcategorii**: trimiterea NDA-ului standard; acceptarea NDA-ului contrapărții (cu modificări); refuzul motivat; reînnoire sau prelungire.

**Elemente-cheie**: scopul; rezumatul termenilor standard; instrucțiuni de semnare; termene.

### 6. Solicitări de la instanțe și autorități

**Ce poate veni**: adresă a instanței pentru înscrisuri (art. 293, 294, 297, 298 C. pr. civ.); citație; solicitare a organelor de urmărire penală (art. 154, 170 C. pr. pen.); cerere de informații sau de înscrisuri a organului fiscal (art. 58 și 64 din Codul de procedură fiscală: cererea se face în scris și precizează natura informațiilor; reținerea documentelor, cel mult 30 de zile, prelungibil excepțional cu cel mult 90 de zile, art. 64 alin. (3)); control al ANSPDCP (art. 14 și 18 din Legea nr. 102/2005: acces la informații și documente, inclusiv inopinat, art. 14 alin. (2); amenzi cominatorii până la 3.000 lei pe zi de întârziere, art. 18 alin. (2)); inspecție a Consiliului Concurenței (art. 38, 39, 53 din Legea nr. 21/1996).

**Reguli**: (1) verifici autenticitatea actului și emitentul; (2) verifici temeiul legal invocat și întinderea cererii; (3) notezi termenul și data comunicării; (4) nu răspunzi din șablon fără un jurist; (5) nu predai documente acoperite de secret profesional sau confidențialitate legală fără analiză (vezi secțiunea „Confidențialitate").

**Subcategorii**: confirmare de primire; obiecții; cerere de prelungire a termenului; scrisoare de însoțire a documentelor.

**Elemente-cheie**: referința actului și emitentul; obiecții (dacă există); confirmarea păstrării documentelor; termenul de conformare; trimitere la analiza secretului profesional.

**Notă critică**: răspunsurile către autorități cer aproape întotdeauna analiză individualizată. Șabloanele sunt cadre de pornire, nu răspunsuri finale.

### 7. Popriri (societatea ca terț poprit)

Din momentul comunicării adresei de înființare a popririi, sumele și bunurile poprite sunt indisponibilizate, iar terțul poprit nu face nicio altă plată sau operațiune care le-ar diminua (art. 784 alin. (1) C. pr. civ.); indisponibilizarea se întinde și asupra sumelor cu scadențe succesive (alin. (2)). **În 5 zile de la comunicare** (iar pentru sume viitoare, de la scadență), terțul poprit consemnează suma sau indisponibilizează bunurile și trimite dovada executorului judecătoresc; pentru anumite sume (întreținere, alocații pentru copii, despăgubiri pentru vătămări) plătește direct creditorului (art. 787 alin. (1)). Dacă există mai multe popriri, comunică executorului sau creditorilor datele celorlalți (art. 787 alin. (2)). Terțul poprit nu poate face contestație împotriva popririi; își formulează apărările în instanța de validare (art. 787 alin. (5)). Dacă nu își îndeplinește obligațiile, poate fi sesizată instanța pentru validare în cel mult o lună (art. 790 alin. (1)), iar în caz de rea-credință poate fi amendat cu 2.000 - 10.000 lei (art. 790 alin. (9)).

Pentru limitele sumelor urmăribile din salarii și alte venituri, ordinea creditorilor și forma la zi, folosește `~~legislație`.

**Elemente-cheie ale răspunsului către executor**: referința dosarului de executare; data comunicării; sumele consemnate sau bunurile indisponibilizate, cu dovada; eventualele alte popriri. **Escalare**: întotdeauna către jurist, deoarece termenul de 5 zile curge din comunicare.

### 8. Somații de plată și procese-verbale de contravenție

**Somație și ordonanță de plată**: creditorul comunică somația prin executor sau scrisoare recomandată; debitorul este pus în vedere să plătească în 15 zile de la primire (art. 1.015 alin. (1) C. pr. civ.), iar somația întrerupe prescripția (alin. (2)). Procedura vizează creanțe certe, lichide și exigibile, rezultate dintr-un contract civil (art. 1.014 alin. (1)). Dacă nu se plătește, creditorul poate cere ordonanța de plată (art. 1.016). Împotriva ordonanței, debitorul poate formula cerere în anulare în 10 zile de la înmânare sau comunicare (art. 1.024 alin. (1)); cererea nu suspendă executarea (art. 1.024 alin. (5)).

**Proces-verbal de contravenție** (OG nr. 2/2001): contravenientul poate plăti jumătate din minimul amenzii prevăzute de actul normativ, în cel mult 15 zile de la înmânarea sau comunicarea procesului-verbal (art. 28 alin. (1)); plângerea se face în 15 zile de la înmânare sau comunicare (art. 31 alin. (1)). Verifică și prescripția aplicării sancțiunii (6 luni de la săvârșirea faptei, art. 13 alin. (1)) și comunicarea procesului-verbal în cel mult două luni de la aplicarea sancțiunii, altfel executarea se prescrie (art. 14 alin. (1)). Legile speciale pot deroga (de exemplu art. 13 alin. (9) din Legea nr. 506/2004, pentru o contravenție anume); citește actul special.

**Elemente-cheie**: data primirii sau înmânării (de aici curg termenele); alegerea între plata la jumătate din minim și contestare; documente de probă; termenul de plată sau de atac. **Escalare**: întotdeauna către jurist, cu termenele calculate imediat.

### 9. Notificări către asigurător

**Subcategorii**: notificare inițială; informații suplimentare; răspuns la rezerva de acoperire.

**Elemente-cheie**: numărul poliței și perioada de acoperire; descrierea evenimentului; cronologie; confirmarea acoperirii solicitate. Verifică în poliță termenele de notificare.

## Confidențialitate: „Confidențial – comunicare juridică internă"

Notificările și comunicările juridice interne se marchează „Confidențial – comunicare juridică internă". Marcajul nu creează singur o protecție față de o autoritate.
- **Avocatul**: păstrează secretul profesional privind orice aspect al cauzei (art. 11 din Legea nr. 51/1995); actele și lucrările din cabinet sunt inviolabile și sunt exceptate de la ridicare înscrisurile cu comunicări între avocat și client (art. 34 alin. (1)-(2)).
- **Consilierul juridic**: salariat sau funcționar al societății (art. 3 din Legea nr. 514/2003), care asigură consultanță și reprezentare (art. 1 și 4), este obligat la secret și confidențialitate „în condițiile legii" (art. 16) și răspunde pentru încălcarea obligațiilor profesionale (art. 17). Extrasul nu conține o protecție echivalentă cu cea din art. 34 alin. (2) din Legea nr. 51/1995.
- **Concluzie practică**: nu presupune că un document intern este ferit de o autoritate; pentru comunicările sensibile verifică dacă se justifică implicarea unui avocat și escaladează către jurist. Pentru limitele secretului în procesul civil vezi art. 294 alin. (1) pct. 2 C. pr. civ.

## Gestionarea șabloanelor

Fiecare șablon conține: categorie, denumire, caz de utilizare, condiții de escaladare, variabile necesare, corpul șablonului, acțiuni ulterioare, data ultimei revizuiri. Ciclul de viață: creare, revizuire de către echipa juridică, publicare, utilizare, feedback (când șablonul e modificat la utilizare), actualizare la schimbarea legii, retragere.

## Ghid de creare a șabloanelor

1. **Definește cazul de utilizare**: ce solicitare tratează, cât de des apare, cine este destinatarul, cât de urgentă e.
2. **Identifică elementele obligatorii**: informații necesare în fiecare răspuns, reglementări aplicabile, politici interne. Pentru termene și articole folosește extrasele sau `~~legislație`.
3. **Definește variabilele**: `{{requester_name}}`, `{{response_deadline}}`, `{{matter_reference}}`.
4. **Redactează**: limbaj clar, elemente legale complete, subiect pentru e-mail.
5. **Definește condițiile de escaladare**: concrete, nu vagi.
6. **Adaugă metadate**: denumire, categorie, versiune, autor, aprobator, acțiuni ulterioare.

### Formatul șablonului

```markdown
## Șablon: {{template_name}}
**Categorie**: {{category}}
**Versiune**: {{version}} | **Ultima revizuire**: {{date}}
**Aprobat de**: {{approver}}

### Se folosește când
- [Condiția 1]

### NU se folosește când (condiții de escaladare)
- [Condiția 1]

### Variabile
| Variabilă | Descriere | Exemplu |
|---|---|---|
| {{var1}} | [ce reprezintă] | [exemplu] |

### Subiect
[Subiect cu {{variabile}}]

### Corp
[Textul răspunsului cu {{variabile}}]

### Acțiuni ulterioare
1. [Acțiunea 1]

### Note
[Instrucțiuni speciale]
```

## Format de ieșire

```
## Răspuns generat: [Tipul solicitării]

**Către**: [destinatar]
**Subiect**: [subiectul]

---

[Corpul răspunsului]

---

### Verificarea condițiilor de escaladare
[Confirmare că nu s-au detectat condiții de escaladare SAU condițiile semnalate, cu recomandări]

### Temei legal folosit
[Articolele citate, cu actul și fișierul de extras; „neverificat" unde e cazul]

### Acțiuni ulterioare
1. [Acțiuni după trimitere]
2. [Mementouri în calendar]
3. [Cerințe de evidență]
```

## Note

- Prezintă întotdeauna proiectul utilizatorului pentru revizuire înainte de a sugera trimiterea
- Dacă ești conectat la e-mail (`~~email`), oferă-te să creezi un draft cu răspunsul
- Urmărește termenele de răspuns și oferă-te să setezi mementouri în `~~calendar`
- Pentru răspunsuri reglementate (cereri ale persoanelor vizate, solicitări de la autorități, popriri, procese-verbale), notează întotdeauna termenul aplicabil și data de la care curge
- Șabloanele sunt documente vii; sugerează actualizarea lor când utilizatorul modifică un răspuns-șablon
