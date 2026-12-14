---
name: signature-request
description: Pregătește și rutează un document pentru semnare electronică în România — parcurge lista de verificare dinaintea semnării (denumire, CUI, reprezentant legal sau împuternicit, formă, tip de semnătură electronică, clauze neuzuale, exemplare), stabilește ordinea semnării și trimite la execuție. Folosește-l când un contract e finalizat și gata de semnat, când verifici cine are putere de reprezentare, dacă actul cere formă autentică sau semnătură calificată, când verifici anexele și blocurile de semnătură înainte de trimitere sau când configurezi un circuit de semnare secvențial ori paralel.
argument-hint: "<documentul sau contractul de trimis la semnat>"
---

# /signature-request -- Rutarea documentelor pentru semnare electronică

> Dacă vezi denumiri necunoscute de tip `~~categorie` sau vrei să știi ce unelte sunt conectate, vezi [CONNECTORS.md](../../CONNECTORS.md).

Pregătește un document pentru semnare electronică: verifică completitudinea, stabilește ordinea semnării și rutează-l la execuție.

**Important**: Sprijini munca juridică, dar nu oferi consultanță juridică. Analiza trebuie verificată de un avocat sau consilier juridic înainte de a fi folosită. Verifică ca documentul să fie în forma finală înainte de trimiterea la semnat.

## Utilizare

```
/signature-request $ARGUMENTS
```

Pregătește pentru semnare: @$1

## Temei legal: citește extrasele înainte să citezi

Trimiterile la lege din verificare se sprijină pe extrasele din `references/`, copiate cuvânt cu cuvânt din corpusul de legislație.

| Fișier | La ce folosește în acest skill |
|---|---|
| `references/acte.md` | Starea fiecărui act, data ultimei versiuni și a ultimei verificări față de sursa oficială |
| `references/semnare-reprezentare.md` | Forma contractului (C. civ.), puterea de reprezentare a persoanei juridice, mandatul, Legea nr. 31/1990, Legea nr. 214/2024 și eIDAS (semnătura electronică), proba înscrisurilor (C. pr. civ.), ștampila (OG nr. 17/2015) |

Reguli:
1. Înainte de a cita un articol, citește-l în extras. Citează în forma „art. 4 alin. (3) din Legea nr. 214/2024".
2. Verifică în `acte.md` rândurile „Stare" și „verificare față de sursa oficială". Legea nr. 214/2024 figurează „neverificat", iar eIDAS are o modificare nepreluată în corpus: confirmă forma la zi prin `~~legislație` (sau skill-ul `legislatie-ro`) înainte de a te baza pe ea.
3. Pentru orice articol care nu e în extras, folosește `~~legislație`. Dacă nu poți verifica, scrie „neverificat". Nu inventa numere de articole.

## Fluxul de lucru

### Pasul 1: Primește documentul

Acceptă documentul în orice formă:
- **Fișier**: PDF, DOCX
- **Link**: către un document din `~~cloud storage` sau `~~CLM`
- **Referință**: „contractul-cadru cu Acme pe care l-am finalizat ieri"

### Pasul 2: Lista de verificare dinaintea semnării

```markdown
## Lista de verificare dinaintea semnării

**Document și părți**
- [ ] Documentul e în forma finală, agreată (fără modificări deschise)
- [ ] Toate anexele sunt atașate
- [ ] Denumirea exactă a părților, CUI, număr de înregistrare la registrul comerțului și sediul sunt corecte
- [ ] Datele sunt corecte sau lăsate libere pentru data semnării
- [ ] Au fost obținute aprobările interne necesare
- [ ] Documentul a fost verificat de juristul competent

**Cine semnează și puterea de reprezentare**
- [ ] Semnează reprezentantul legal, verificat într-un certificat constatator ONRC recent (cine reprezintă societatea și dacă acționează singur sau împreună), sau un împuternicit cu procură
- [ ] Limitele puterilor: persoana juridică își exercită drepturile prin organele sale de administrare (art. 209 C. civ.), iar actele lor, în limitele puterilor conferite, sunt actele persoanei juridice (art. 218 alin. (1)); în raporturile cu terții societatea e angajată chiar dacă actul depășește puterile din actul constitutiv, în afară de cazul în care dovedește că terțul le cunoștea (art. 218 alin. (2)); limitările puterilor conferite de lege organelor sunt inopozabile terților (art. 55 din Legea nr. 31/1990)
- [ ] Societate pe acțiuni sau cu răspundere limitată: dreptul de a reprezenta aparține fiecărui administrator, afară de stipulație contrară în actul constitutiv (art. 75 din Legea nr. 31/1990, aplicabil și SRL prin art. 197 alin. (3)); administratorii nu pot transmite reprezentarea decât dacă li s-a acordat expres (art. 71); consiliul de administrație reprezintă societatea, de regulă prin președinte, iar numele persoanelor împuternicite se înregistrează la registrul comerțului (art. 143^2 alin. (1) și (5)); directorul general reprezintă societatea dacă i s-au delegat atribuțiile de conducere (art. 143^2 alin. (4)); membrii directoratului reprezintă societatea doar împreună, în lipsa unei stipulații contrare (art. 153^3 alin. (2)); directorii: art. 143^1
- [ ] Împuternicit prin procură: puterea de reprezentare poate rezulta dintr-un act juridic (art. 1.295 C. civ.); mandatul general acoperă doar acte de conservare și administrare, iar pentru acte de dispoziție, tranzacții sau compromisuri e nevoie de împuternicire expresă (art. 2.016 alin. (1)-(2)); dacă actul cere o anumită formă, mandatul trebuie dat în aceeași formă (art. 2.013 alin. (2)); contractul încheiat fără împuternicire sau cu depășirea puterilor nu produce efecte între reprezentat și terț (art. 1.309 alin. (1))
- [ ] Acte de dispoziție ale societății: sunt valabile în temeiul puterilor reprezentanților legali, fără procură specială autentică (art. 70^1 din Legea nr. 31/1990), dar verifică și hotărârile organelor statutare și actul constitutiv (art. 70)
- [ ] Se acordă atenție răspunderii personale: faptele ilicite ale organelor atrag și răspunderea personală și solidară a celor care le-au săvârșit (art. 219 alin. (2) C. civ.)

**Forma actului**
- [ ] Actul cere o formă specială? Contractul solemn se încheie cu îndeplinirea formalităților legii (art. 1.174 alin. (3) C. civ.); lipsa formei cerute de lege atrage nulitatea absolută (art. 1.242 alin. (1)); orice modificare respectă forma cerută pentru încheierea contractului (art. 1.243); convențiile care strămută sau constituie drepturi reale supuse înscrierii în cartea funciară se încheie în formă autentică (art. 1.244). Altfel, contractul se încheie prin simplul acord de voințe (art. 1.178)
- [ ] Dacă legea cere formă autentică, mergi la notar: semnătura electronică nu ține loc de autentificare (art. 4 alin. (11) din Legea nr. 214/2024)

**Tipul de semnătură electronică**
- [ ] Semnătura electronică calificată produce aceleași efecte ca semnătura olografă (art. 4 alin. (1) din Legea nr. 214/2024; art. 25 alin. (2) eIDAS)
- [ ] Semnătura avansată (cerințe în art. 26 eIDAS) produce efectele semnăturii olografe în cazurile din art. 4 alin. (5): certificat de la un prestator calificat sau de la o autoritate publică din România, recunoașterea documentului de către cel căruia i se opune, ori acord distinct al părților, semnat olograf sau calificat (între profesioniști, și avansat)
- [ ] Semnătura simplă produce aceleași efecte doar în cazurile din art. 4 alin. (9): acte evaluabile în bani sub jumătate din salariul minim brut pe economie, recunoaștere, ori acord scris între profesioniști
- [ ] Când legea cere forma scrisă ca **condiție de validitate**, e nevoie de semnătură calificată sau de o avansată cu efectele celei olografe (art. 4 alin. (3)); când o cere ca **condiție de probă**, ajunge și avansată sau simplă, în condițiile alin. (9) (art. 4 alin. (4))
- [ ] Platformele de tip `~~e-signature` oferă de regulă semnătură simplă sau avansată: verifică dacă actul cere calificată, iar dacă se folosește o semnătură mai slabă, dacă există acordul distinct din art. 4 alin. (5) lit. c) sau (9) lit. c)

**Clauze neuzuale și probă**
- [ ] Dacă documentul e formular standard, clauzele neuzuale (limitarea răspunderii, denunțarea unilaterală, reînnoirea tacită, legea aplicabilă, clauza compromisorie etc.) produc efecte numai dacă sunt acceptate expres, în scris (art. 1.203 C. civ.): verifică dacă există semnătura sau acceptarea separată pe acele clauze
- [ ] Exemplare: contractul sinalagmatic sub semnătură privată are putere doveditoare dacă e făcut în atâtea exemplare originale câte părți cu interese contrare sunt, cu mențiunea numărului lor (art. 274 C. pr. civ.); formula „bun și aprobat" cu suma în litere se cere pentru înscrisul prin care o singură parte se obligă să plătească o sumă de bani (art. 275)
- [ ] Data certă: data înscrisului sub semnătură privată e opozabilă terților doar de la data la care a devenit certă (art. 278)
- [ ] Înscrisurile pe suport informatic: art. 266-268 și 282-284 C. pr. civ. (admise ca probă; documentul face deplină dovadă între părți, până la proba contrară, iar dacă tehnologia nu garantează integritatea poate servi doar ca început de dovadă: art. 284); păstrează jurnalul de audit și certificatul de finalizare al platformei

**Ștampila**
- [ ] Ștampila nu e obligatorie: potrivit art. V din OG nr. 17/2015 (în extras figurează ca „Art. 5"; este articolul V al ordonanței), persoanele fizice, persoanele juridice de drept privat și entitățile fără personalitate juridică nu au obligația de a aplica ștampila pe contracte și alte înscrisuri depuse sau emise ori încheiate în relația cu instituțiile sau autoritățile publice (alin. (1)) și nici pe documentele emise în relația dintre ele (alin. (2)); pentru persoanele juridice de drept public, vezi alin. (2^1)-(2^3) din extras
```

### Pasul 3: Configurează semnarea

Adună detaliile semnării:
- **Semnatari**: cine semnează? (nume, e-mail, funcție, calitatea în care semnează: reprezentant legal sau împuternicit)
- **Ordinea semnării**: secvențială sau paralelă?
- **Aprobare internă**: trebuie să aprobe cineva înainte să semneze contrapartea?
- **Destinatari în copie**: cine primește un exemplar al documentului semnat?
- **Tipul de semnătură** cerut pentru acest act (vezi lista de mai sus)

### Pasul 4: Rutează pentru semnare

**Dacă `~~e-signature` este conectat:**
- Creează plicul sau cererea de semnare
- Stabilește câmpurile de semnare și ordinea
- Adaugă parafele sau câmpuri de dată, dacă e nevoie
- Alege nivelul de semnătură potrivit actului (calificată dacă actul o cere)
- Trimite la semnat

**Dacă nu este conectat:**
- Generează un document cu instrucțiuni de semnare
- Oferă documentul în format pentru semnătură olografă sau semnare electronică manuală
- Listează toți semnatarii, cu datele de contact

## Rezultat

```markdown
## Cerere de semnare: [Titlul documentului]

### Detalii document
- **Tip**: [contract-cadru / NDA / SOW / act adițional etc.]
- **Părți**: [Partea A] și [Partea B]
- **Pagini**: [X]
- **Formă și tip de semnătură cerute**: [consensual / formă scrisă / autentic; calificată / avansată / simplă]

### Verificare înainte de semnare: [CONFORM / PROBLEME IDENTIFICATE]
[Probleme de rezolvat înainte de trimitere, cu temeiul legal citat din extras]

### Configurarea semnării
| Ordine | Semnatar | E-mail | Calitate |
|---|---|---|---|
| 1 | [Nume] | [e-mail] | [reprezentant legal / împuternicit al Părții A] |
| 2 | [Nume] | [e-mail] | [reprezentant legal / împuternicit al Părții B] |

### Destinatari în copie
- [Nume] — [e-mail]

### Stare
[Trimis la semnat / Gata de trimis / De rezolvat înainte]

### Pașii următori
- [Ce urmează după trimitere]
- [Termenul estimat]
- [Reminder dacă nu se semnează în X zile]
- [Arhivare: exemplarul semnat și jurnalul de audit în `~~cloud storage` sau `~~CLM`]
```

## Sfaturi

1. **Verifică atent denumirea persoanei juridice**: cea mai frecventă greșeală la semnare este o denumire, un CUI sau un sediu greșit; compară cu certificatul constatator.
2. **Verifică puterea de reprezentare** a fiecărui semnatar: cere certificatul constatator ONRC recent și, dacă semnează un împuternicit, procura cu limitele ei.
3. **Alege semnătura potrivită actului**: dacă ai dubii dacă actul cere formă autentică sau semnătură calificată, nu trimite la semnat până nu se lămurește.
4. **Păstrează un exemplar**: arhivează imediat exemplarele semnate în `~~cloud storage` sau `~~CLM`.
