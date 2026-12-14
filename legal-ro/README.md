# Legal RO: plugin juridic pe drept românesc

Un plugin pentru echipa juridică internă a unei firme din România, gândit pentru Cowork și Claude Code. Analizează contracte, triază NDA-uri, face verificări de conformitate, pregătește briefinguri și răspunsuri-tip, toate raportate la legislația României și la playbook-ul organizației tale.

Este o adaptare a pluginului [Legal](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal) de la Anthropic (versiunea 1.3.0). Pozițiile implicite din original reflectă dreptul american; aici au fost rescrise pe drept românesc și al Uniunii Europene, iar trimiterile la lege vin din corpusul [lexifina/romania-law](https://github.com/lexifina/romania-law).

> **Atenție:** Pluginul sprijină munca juridică, dar nu oferă consultanță juridică. Analizele generate de AI trebuie verificate de un avocat sau de un consilier juridic înainte de a fi folosite la o decizie. Textele de lege provin dintr-o evidență neoficială; autentic este doar Monitorul Oficial al României, Partea I.

## Ce e diferit față de pluginul original

- **Limba**: instrucțiunile, rapoartele și clauzele propuse sunt în română, cu terminologia Codului civil (clauză penală, rezoluțiune, reziliere, denunțare unilaterală, persoană împuternicită de operator).
- **Dreptul aplicat**: Codul civil, Codul de procedură civilă, Codul muncii, Legea societăților nr. 31/1990, GDPR și Legea nr. 190/2018, legislația consumatorului, Legea concurenței, Legea nr. 8/1996, Legea nr. 214/2024 privind semnătura electronică și altele. Noțiunile fără corespondent în România (discovery, litigation hold, subpoena, jury waiver, work-for-hire, CCPA) au fost înlocuite cu instituțiile românești echivalente.
- **Text de lege verificat**: fiecare skill are un dosar `references/` cu articolele pe care se sprijină, copiate cuvânt cu cuvânt din corpus, cu starea fiecărui act și data ultimei verificări.
- **Conector de legislație**: serverul MCP public Global law (Lexifina) este preconfigurat pentru orice articol care nu e în extrase, pentru forma în vigoare la o dată și pentru istoricul modificărilor.
- **Skill nou**: `legislatie-ro`, pentru căutarea și citarea legislației.

## Pentru cine

- **Consilier juridic comercial**: negociere de contracte, relația cu furnizorii, sprijin la tranzacții
- **Juridic de produs**: termeni și condiții, politici de confidențialitate, proprietate intelectuală
- **Protecția datelor și conformitate**: GDPR, acorduri de prelucrare, cereri ale persoanelor vizate, relația cu ANSPDCP și ANPC
- **Sprijin în litigii**: notificări, solicitări ale instanțelor și autorităților, popriri, pregătirea dosarelor

## Pornire rapidă

### 1. Configurează playbook-ul

Playbook-ul conține pozițiile standard ale organizației: ce accepți fără discuție, ce negociezi și ce escaladezi. Creează un fișier `legal.local.md`:

- **Cowork**: salvează-l în orice dosar partajat cu Cowork. Pluginul îl găsește singur.
- **Claude Code**: salvează-l în dosarul `.claude/` al proiectului.

```markdown
# Playbook juridic

## Poziții la analiza contractelor

### Limitarea răspunderii
- Poziție standard: plafon reciproc egal cu prețul plătit sau datorat în ultimele 12 luni
- Interval acceptabil: 6-24 de luni
- Nu se poate limita: prejudiciul material cauzat cu intenție sau din culpă gravă (art. 1.355 alin. (1) din Codul civil)
- Escaladare: răspundere nelimitată, limitare doar în favoarea celeilalte părți, includerea beneficiului nerealizat fără plafon

### Clauza penală și penalitățile de întârziere
- Poziție standard: penalități de 0,1% pe zi din suma neplătită la scadență, reciproce
- Acceptabil: 0,05%-0,2% pe zi; plafon la valoarea obligației principale
- Escaladare: penalități numai în sarcina noastră, penalități fără plafon peste 0,2% pe zi, clauze care exclud dobânda penalizatoare între profesioniști (calificate abuzive de art. 14 din Legea nr. 72/2013)

### Termene de plată
- Poziție standard: 30 de zile calendaristice de la primirea facturii
- Acceptabil: până la 60 de zile calendaristice (limita din art. 5 alin. (1) din Legea nr. 72/2013 între profesioniști)
- Escaladare: peste 60 de zile, clauze despre data emiterii sau primirii facturii (nulitate absolută, art. 5 alin. (3))

### Clauze standard și clauze neuzuale
- Când contractăm pe formularul nostru: clauzele enumerate de art. 1.203 din Codul civil (limitarea răspunderii, denunțare unilaterală, suspendarea executării, reînnoire tacită, legea aplicabilă, clauză compromisorie, derogări de competență) se acceptă expres, în scris, de cealaltă parte
- Când contractăm pe formularul celeilalte părți: verificăm ce clauze neuzuale ni se cer acceptate expres

### Proprietate intelectuală
- Poziție standard: fiecare parte își păstrează drepturile preexistente; rezultatele comandate ni se cesionează
- Cerință: cesiunea drepturilor patrimoniale de autor indică drepturile transmise, modalitățile de utilizare, durata, întinderea și remunerația (art. 42 din Legea nr. 8/1996)
- Escaladare: cesiune asupra tuturor operelor viitoare, licențe perpetue și irevocabile asupra materialelor noastre

### Protecția datelor
- Poziție standard: acord de prelucrare conform art. 28 GDPR pentru orice prelucrare în numele nostru
- Cerințe: notificarea subîmputerniciților, ștergerea sau returnarea datelor la încetare, notificarea incidentelor în cel mult 24-48 de ore
- Escaladare: lipsa acordului de prelucrare, transfer în afara SEE fără garanții

### Durată și încetare
- Poziție standard: un an, cu denunțare unilaterală cu preaviz de 30 de zile
- Acceptabil: durată multianuală cu drept de denunțare după perioada inițială
- Escaladare: reînnoire tacită fără termen de notificare, lipsa oricărui drept de încetare

### Legea aplicabilă și soluționarea litigiilor
- Preferat: legea română; instanțele de la sediul nostru
- Acceptabil: arbitraj la Curtea de Arbitraj Comercial Internațional de pe lângă CCIR; legea altui stat membru UE pentru parteneri externi
- Escaladare: lege din afara UE, arbitraj într-un sediu îndepărtat, alegerea instanței în contracte cu consumatori

## NDA-uri
- Obligații reciproce
- Durată: 2-3 ani; 5 ani pentru secrete comerciale
- Excepții standard: informații publice, cunoscute anterior, dezvoltate independent, primite legal de la terți, dezvăluiri cerute de lege sau de o autoritate
- Clauză penală: acceptabilă dacă e reciprocă și proporționată
- Fără clauze de neconcurență sau de exclusivitate în NDA

## Semnare
- Cine semnează: reprezentantul legal înregistrat la ONRC sau un împuternicit cu procură
- Semnătură electronică: calificată pentru actele la care forma scrisă e cerută de lege; pentru restul, conform acordului dintre părți (art. 4 din Legea nr. 214/2024)

## Modele de răspuns
Indică aici căile către modelele tale sau definește-le direct în fișier.
```

Cifrele de mai sus sunt un punct de plecare. Înlocuiește-le cu pozițiile reale ale organizației tale.

### 2. Conectează uneltele

Pluginul dă cele mai bune rezultate când are acces la uneltele pe care le folosești deja. Sunt preconfigurate Global law (legislație), Slack, Box, Egnyte, Atlassian, DocuSign, Google Calendar și Gmail. Vezi [CONNECTORS.md](CONNECTORS.md).

## Skill-uri

| Skill | Ce face |
|-------|---------|
| `/legislatie-ro` | Caută, citește și citează legislația României: textul unui articol, forma la o dată, istoricul modificărilor |
| `/review-contract` | Analizează un contract clauză cu clauză față de playbook, marchează abaterile și propune reformulări |
| `/triage-nda` | Triază rapid un NDA: VERDE (aprobare standard), GALBEN (verificare juridică), ROȘU (probleme serioase) |
| `/compliance-check` | Verifică o inițiativă sau o funcționalitate: reglementări aplicabile, aprobări, riscuri |
| `/legal-response` | Generează un răspuns pe baza modelelor: cereri ale persoanelor vizate, solicitări ale autorităților, popriri, notificări |
| `/vendor-check` | Arată ce contracte există cu un furnizor și ce lipsește |
| `/signature-request` | Pregătește un document pentru semnare: verificări, cine semnează, ce tip de semnătură e necesar |
| `/brief` | Briefing zilnic, pe o temă sau la un incident |
| `legal-risk-assessment` | Cadru de evaluare a riscului juridic: gravitate, probabilitate, escaladare |
| `meeting-briefing` | Pregătirea ședințelor cu relevanță juridică și urmărirea acțiunilor |

## De unde vine textul de lege

| Sursă | Când se folosește |
|---|---|
| Dosarele `references/` din fiecare skill | Articolele cele mai folosite, disponibile fără rețea |
| Conectorul Global law (`https://global-law.lexifina.com/mcp`) | Orice alt articol, forma la zi, forma la o dată, istoricul |
| Portalul legislativ, EUR-Lex, Monitorul Oficial | Confirmarea finală |

Extrasele au fost generate din `lexifina/romania-law`, commit `25d609d` din 10 decembrie 2026. Fișierul `references/acte.md` din fiecare skill arată, pentru fiecare act, starea și data ultimei verificări față de sursa oficială. La data generării:

- majoritatea actelor aveau verificarea mai veche decât pragul de 7 zile al corpusului, deci forma trebuie confirmată înainte de folosire;
- pentru OUG nr. 34/2014 și Legea nr. 363/2007 sursa oficială raporta o modificare (OUG nr. 18/2026) care nu era încă preluată în corpus;
- Legea nr. 455/2001 privind semnătura electronică este abrogată din 8 octombrie 2024 și înlocuită de Legea nr. 214/2024.

### Limitele corpusului

- Nu conține anexele legilor (de exemplu lista clauzelor abuzive din anexa Legii nr. 193/2000) și nici titlurile de capitole.
- Din jurisprudență are deciziile Curții Constituționale, deciziile obligatorii ale ÎCCJ (RIL și HP), hotărâri CEDO și CJUE privind România. Practica instanțelor de drept comun lipsește aproape complet.
- Actele UE sunt în forma publicată în Jurnalul Oficial, fără consolidare.
- Arată textul în vigoare la o dată, nu și regulile tranzitorii.

## Actualizarea extraselor

Extrasele se regenerează cu scriptul din dosarul `build/` al repo-ului (în afara pluginului): `extrase.json` spune ce articole intră în fiecare skill, iar `build_extrase.py` le copiază dintr-o clonă a corpusului. După regenerare, crește versiunea din `.claude-plugin/plugin.json` și republică pluginul.

## Structura

```
legal-ro/
├── .claude-plugin/plugin.json
├── .mcp.json
├── CONNECTORS.md
├── LICENSE
├── README.md
└── skills/
    ├── legislatie-ro/        SKILL.md + references/
    ├── review-contract/      SKILL.md + references/
    ├── triage-nda/           SKILL.md + references/
    ├── compliance-check/     SKILL.md + references/
    ├── legal-response/       SKILL.md + references/
    ├── legal-risk-assessment/ SKILL.md + references/
    ├── meeting-briefing/     SKILL.md + references/
    ├── brief/                SKILL.md + references/
    ├── signature-request/    SKILL.md + references/
    └── vendor-check/         SKILL.md + references/
```

## Licență și surse

- Pluginul original: Anthropic, licență Apache 2.0 (vezi [LICENSE](LICENSE)). Această versiune modifică toate skill-urile, adaugă skill-ul `legislatie-ro`, dosarele `references/` și conectorul Global law.
- Textele de lege: texte oficiale ale actelor normative românești (sursa: Portalul legislativ al Ministerului Justiției, https://legislatie.just.ro), neprotejate de dreptul de autor potrivit art. 9 lit. b) din Legea nr. 8/1996. Textele Uniunii Europene: © Uniunea Europeană, reutilizate în temeiul Deciziei 2011/833/UE a Comisiei.
- Organizarea corpusului și tabelele practice: Lexifina, domeniu public (CC0 1.0). Ministerul Justiției și Lexifina nu girează acest plugin.
