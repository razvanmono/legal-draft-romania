---
name: brief
description: Generează briefinguri contextuale pentru munca juridică - sinteza zilei, cercetare pe o temă sau răspuns la un incident. Folosește-l când începi ziua și vrei o privire de ansamblu asupra elementelor cu relevanță juridică din e-mail, calendar și contracte (inclusiv modificările legislative și termenele care curg), când cercetezi o întrebare juridică în sursele interne și în textul de lege, sau când o situație în desfășurare (încălcarea securității datelor, incident cibernetic, amenințare de litigiu, control al unei autorități, solicitare a organelor de urmărire penală, poprire, proces-verbal de contravenție) cere context rapid și primele termene.
argument-hint: "[daily | topic <întrebare> | incident]"
---

# /brief -- Briefing pentru echipa juridică

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Generează briefinguri contextuale pentru munca juridică. Are trei moduri: briefing zilnic, briefing pe o temă și briefing de incident.

**Important**: Această comandă sprijină munca juridică, dar nu oferă consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită.

## Temei legal: citește extrasele înainte să citezi

| Fișier | La ce folosește |
|---|---|
| `references/acte.md` | Starea actelor (în vigoare / abrogat), ultima versiune, verificarea față de sursa oficială |
| `references/date-personale.md` | GDPR (termenul cererilor persoanelor vizate, notificarea încălcărilor), Legea nr. 102/2005 (controlul ANSPDCP), OUG nr. 155/2024 (incidente cibernetice) |
| `references/litigii-procedura.md` | Procedură civilă (înscrisuri, poprire), procedură penală (predarea de înscrisuri), contravenții (OG nr. 2/2001), procedură fiscală, Legea concurenței |

Reguli:
1. Înainte de a cita un articol, citește-l în extras (caută după `### Art.`).
2. Verifică rândul „Stare" și rândul „verificare față de sursa oficială". „Verificare veche" înseamnă că forma trebuie confirmată la zi; „ATENȚIE: modificare nepreluată" înseamnă că nu te bazezi pe text fără verificare; „ABROGAT" înseamnă că nu citezi ca drept în vigoare.
3. Pentru orice alt articol sau pentru forma la zi, folosește `~~legislație` sau skill-ul `legislatie-ro`. Nu cita din memorie.
4. Dacă nu poți verifica, scrie „neverificat" și spune unde se poate verifica (legislatie.just.ro, EUR-Lex, Monitorul Oficial).

## Invocare

```
/brief daily              # Briefingul dimineții cu elementele relevante juridic
/brief topic [întrebare]  # Briefing de cercetare pe o întrebare juridică
/brief incident [subiect] # Briefing rapid pe o situație în desfășurare
```

Dacă nu este specificat modul, întreabă utilizatorul ce tip de briefing are nevoie.

## Moduri

---

### Briefingul zilnic

Sinteza de dimineață a tot ce trebuie să știe un membru al echipei juridice ca să înceapă ziua.

#### Surse de scanat

Verifică fiecare sursă conectată pentru elemente relevante juridic:

**E-mail (`~~email`, dacă este conectat):**
- Cereri noi de contracte sau de avizare
- Întrebări sau rapoarte de conformitate
- Răspunsuri ale contrapărților în negocieri active
- Elemente semnalate sau urgente din căsuța echipei juridice
- Comunicări de la avocați externi
- Comunicări de la autorități (ANSPDCP, ANPC, Consiliul Concurenței, ANAF, instanțe) și buletine de noutăți juridice

**Calendar (`~~calendar`, dacă este conectat):**
- Ședințele de azi care cer pregătire juridică (AGA, consiliu de administrație, analiza unei tranzacții, apeluri cu furnizori)
- Termenele săptămânii (expirări de contracte, termene procedurale, termene de răspuns)
- Ședințele recurente ale echipei juridice

**Chat (`~~chat`, dacă este conectat):**
- Mesajele din timpul nopții din canalele echipei juridice
- Mesaje directe cu cereri de sprijin juridic
- Mențiuni ale unor subiecte relevante (contract, conformitate, date personale, NDA, termeni și condiții)
- Escaladări sau cereri urgente

**Gestiunea contractelor (`~~CLM`, dacă este conectat):**
- Contracte care așteaptă avizare sau semnare
- Date de expirare apropiate (următoarele 30 de zile)
- Contracte încheiate recent

**CRM (`~~CRM`, dacă este conectat):**
- Tranzacții care ajung în stadii ce cer implicarea juridică
- Oportunități noi semnalate pentru avizare juridică

**Legislație (`~~legislație`, dacă este conectat):**
- Pentru actele care intră în vigoare în perioada următoare, folosește `upcoming_changes` (jurisdicția „romania")
- Pentru ce a intrat în vigoare recent, folosește `laws_between`
- Dacă `~~legislație` nu este conectat, scrie la rubrică „neverificat" și trimite la Monitorul Oficial și la portalul legislativ

#### Termene de urmărit

- Termene procedurale din dosare și corespondență cu instanțele
- Răspunsuri datorate autorităților
- Cererile persoanelor vizate: operatorul răspunde fără întârzieri nejustificate și în cel mult o lună de la primirea cererii, cu posibilitate de prelungire cu două luni în condițiile art. 12 alin. (3) GDPR (verifică textul și motivarea prelungirii în extras)
- Termene de plată, de notificare sau de atacare care curg din documente primite (proces-verbal de contravenție, poprire, hotărâre a adunării generale)

#### Format de ieșire

```
## Briefing juridic zilnic -- [Data]

### Urgent / Necesită acțiune
[Elemente care cer atenție imediată, în ordinea urgenței]

### Fluxul de contracte
- **În așteptarea avizării tale**: [număr și listă]
- **În așteptarea răspunsului contrapărții**: [număr și listă]
- **Termene apropiate**: [elemente cu scadență în această săptămână]

### Solicitări noi
[Cereri de avizare a contractelor, cereri de NDA, întrebări de conformitate primite de la ultimul briefing]

### Calendar azi
[Ședințe cu relevanță juridică și pregătirea necesară]

### Activitatea echipei
[Mesaje sau actualizări importante din canalele echipei juridice]

### Termenele săptămânii
[Termene procedurale, răspunsuri către autorități, cereri ale persoanelor vizate]

### Modificări legislative
[Acte care intră în vigoare în perioada următoare (upcoming_changes) și ce a intrat recent în vigoare (laws_between); „neverificat" dacă ~~legislație nu este conectat, cu trimitere la Monitorul Oficial]

### Surse indisponibile
[Surse neconectate sau care au returnat erori]
```

---

### Briefingul pe temă

Cercetare și briefing pe o întrebare sau o temă juridică, în sursele disponibile.

#### Flux de lucru

1. Primește întrebarea de la utilizator
2. Caută în sursele conectate:
   - **Documente** (`~~cloud storage`): memorii interne, analize anterioare, ghiduri, precedente
   - **E-mail** (`~~email`): comunicări anterioare pe temă
   - **Chat** (`~~chat`): discuțiile echipei pe temă
   - **Gestiunea contractelor** (`~~CLM`): contracte sau clauze conexe
   - **Textul de lege**: citit din extrase sau prin `~~legislație`, după regulile skill-ului `legislatie-ro` (citat exact, data formei, sursa)
3. Sintetizează constatările într-un briefing structurat, separând ce spune legea de interpretare

#### Format de ieșire

```
## Briefing pe temă: [Tema]

### Rezumat
[Rezumat executiv de 2-3 propoziții]

### Context
[Contextul și istoricul din sursele interne]

### Situația actuală
[Poziția sau abordarea actuală a organizației, pe baza documentelor disponibile]

### Ce spune legea
> „[citat exact]"
> art. [...] din [act], forma în vigoare la [data]; sursa: [extras / ~~legislație]; verificat față de sursa oficială la [data sau „neverificat"]

### Interpretare și considerații
[Aplicarea la situație, cu gradul de siguranță; separat clar de textul legii]

### Precedent intern
[Decizii, memorii sau poziții anterioare găsite în sursele interne]

### Lipsuri
[Ce informații lipsesc sau ce surse nu au fost disponibile]

### Pașii următori recomandați
[Ce ar trebui să facă utilizatorul cu aceste informații]
```

#### Note importante
- Briefingurile pe temă sintetizează ce este disponibil în sursele conectate; nu înlocuiesc cercetarea juridică formală
- Jurisprudența instanțelor de drept comun nu este în corpusul legislativ al pluginului (sunt doar deciziile Curții Constituționale și ale ÎCCJ în anumite proceduri): pentru practica judiciară recomandă o platformă de cercetare juridică sau un avocat extern
- Notează întotdeauna limitele surselor consultate

---

### Briefingul de incident

Briefing rapid pentru situații în desfășurare care cer atenție juridică imediată (încălcări ale securității datelor, incidente cibernetice, amenințări de litigiu, controale ale autorităților, litigii de proprietate intelectuală).

#### Flux de lucru

1. Primește subiectul sau descrierea incidentului
2. Scanează rapid sursele conectate pentru context:
   - **E-mail** (`~~email`): comunicări despre incident
   - **Chat** (`~~chat`): discuții în timp real și escaladări
   - **Documente** (`~~cloud storage`): politici relevante, planuri de răspuns, polițe de asigurare
   - **Calendar** (`~~calendar`): ședințe de răspuns programate
   - **Gestiunea contractelor** (`~~CLM`): contracte afectate, clauze de despăgubire, cerințe de asigurare
3. Compilează un briefing de incident ușor de pus în practică

#### Scenarii frecvente și primele termene (din extrase)

| Situația | Primele termene și reguli | Fișier |
|---|---|---|
| **Încălcarea securității datelor personale** | Notificarea ANSPDCP fără întârzieri nejustificate și, dacă este posibil, în cel mult 72 de ore de la luarea la cunoștință, cu explicație motivată dacă termenul este depășit (art. 33 alin. (1) GDPR); conținutul minim al notificării (art. 33 alin. (3) GDPR) și evidența tuturor încălcărilor (art. 33 alin. (5) GDPR). Informarea persoanelor vizate când riscul este ridicat (art. 34 GDPR) | `date-personale.md` |
| **Incident de securitate cibernetică** (entități vizate de OUG nr. 155/2024) | Pentru incidentul semnificativ: avertizare timpurie în cel mult 24 de ore, raportarea incidentului în cel mult 72 de ore, raport final în cel mult o lună de la notificare (art. 15 alin. (7) OUG nr. 155/2024); raportare în cel mult 6 ore pentru informații care arată un impact transfrontalier (art. 15 alin. (3)); definiția incidentului semnificativ în art. 15 alin. (6). Verifică dacă societatea este entitate esențială sau importantă | `date-personale.md` |
| **Amenințare de litigiu sau notificare primită** | Evaluează riscul (skill-ul `legal-risk-assessment`); termenele procedurale și de prescripție se verifică în extrase sau prin `~~legislație`; conservarea probelor (vezi mai jos) | `litigii-procedura.md` |
| **Control sau solicitare a unei autorități** | ANSPDCP: investigații, inclusiv inopinate, cu acces la incinte și documente (art. 14 alin. (2) din Legea nr. 102/2005), cu program între 8,00 și 18,00 (art. 14 alin. (8)), amendă cominatorie de până la 3.000 lei pe zi de întârziere pentru refuzul de a furniza informații (art. 18 alin. (2)). Organul fiscal: obligația de a furniza informații (art. 58 C. pr. fisc.), prezentarea de înscrisuri și reținerea lor pe cel mult 30 de zile (art. 64 alin. (1) și (3) C. pr. fisc.). Consiliul Concurenței: inspecții (art. 38) și inspecții cu autorizare judiciară (art. 39 din Legea nr. 21/1996) | `date-personale.md`, `litigii-procedura.md` |
| **Solicitare a organelor de urmărire penală** | Predarea de înscrisuri, obiecte sau date informatice de către persoana fizică sau juridică (art. 170 alin. (1) și (2) C. pr. pen.) | `litigii-procedura.md` |
| **Poprire primită (societatea este terț poprit)** | Termen de 5 zile de la comunicarea popririi pentru consemnarea sumelor sau indisponibilizare (art. 787 alin. (1) C. pr. civ.); terțul poprit nu poate face contestație împotriva popririi (art. 787 alin. (5)) | `litigii-procedura.md` |
| **Proces-verbal de contravenție** | Plata a jumătate din minimul amenzii în cel mult 15 zile de la înmânare sau comunicare (art. 28 alin. (1) OG nr. 2/2001); plângere în 15 zile (art. 31 alin. (1)); prescripția aplicării sancțiunii: 6 luni de la săvârșirea faptei (art. 13 alin. (1)) | `litigii-procedura.md` |

Termenele se numără de la momentul prevăzut de text (luarea la cunoștință, comunicarea, înmânarea). Notează în briefing data și ora de la care curg.

#### Format de ieșire

```
## Briefing de incident: [Subiect]
**Întocmit**: [data și ora]
**Clasificare**: [evaluarea gravității, dacă se poate stabili]
**Confidențial – comunicare juridică internă**

### Sinteza situației
[Ce se știe despre incident]

### Cronologie
[Rezumat cronologic al evenimentelor, din sursele disponibile; data și ora luării la cunoștință]

### Considerații juridice imediate
[Obligații de notificare cu termenele lor, obligații de conservare a probelor, aspecte de confidențialitate]

### Termene care curg
| Termen | De la | Temei legal (din extras) | Responsabil |
|---|---|---|---|
| [ex. notificare ANSPDCP, 72 de ore] | [data/ora] | [art. 33 alin. (1) GDPR] | [nume] |

### Acorduri relevante
[Contracte, polițe de asigurare sau alte acorduri care pot fi implicate]

### Răspunsul intern
[Ce activități de răspuns au avut loc deja, din e-mail și chat]

### Contacte-cheie
[Persoane de contact interne și externe identificate în surse]

### Acțiuni imediate recomandate
1. [Cea mai urgentă acțiune]
2. [A doua prioritate]
3. [etc.]

### Informații lipsă
[Ce nu se știe încă și trebuie stabilit]

### Surse verificate
[Ce s-a căutat și ce nu a fost disponibil]
```

#### Note importante pentru briefingurile de incident
- Viteza contează. Întocmește rapid briefingul cu informațiile disponibile, fără să aștepți informații complete
- Semnalează imediat obligațiile de conservare a documentelor: când se profilează un litigiu sau o investigație, cere oprirea ștergerii automate. Din extrase rezultă că instanța poate ordona înfățișarea unui înscris (art. 293 și art. 297 C. pr. civ.) și că în procesul penal înscrisurile și datele informatice pot fi cerute (art. 170 C. pr. pen.)
- Notă de confidențialitate: marchează briefingul „Confidențial – comunicare juridică internă". În România secretul profesional este al avocatului (art. 11 din Legea nr. 51/1995), iar protecția comunicărilor juristului intern este mai restrânsă, deci redactează briefingul cu grijă și limitează circulația. Pentru analiza strategică, ia în calcul un avocat extern
- Dacă incidentul poate implica date personale, semnalează imediat termenul de 72 de ore din art. 33 alin. (1) GDPR și verifică dacă este nevoie și de informarea persoanelor vizate (art. 34 GDPR)
- Recomandă angajarea unui avocat extern dacă situația este importantă (investigație penală, inspecție inopinată, expunere mare)

## Note generale

- Dacă sursele sunt indisponibile, notează lipsurile vizibil, ca utilizatorul să știe ce nu a fost verificat
- La briefingurile zilnice, învață în timp preferințele utilizatorului (ce i se pare util, ce vrea să fie filtrat)
- Briefingurile trebuie să fie ușor de pus în practică: fiecare element are un pas următor clar sau un motiv de a fi inclus
- Păstrează briefingurile concise. Trimite la sursele originale în loc să le reproduci integral
