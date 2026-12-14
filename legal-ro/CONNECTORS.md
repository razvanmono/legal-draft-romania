# Conectori

## Cum funcționează trimiterile la unelte

Fișierele pluginului folosesc `~~categorie` ca denumire generică pentru unealta pe care o conectează utilizatorul în categoria respectivă. De exemplu, `~~cloud storage` poate însemna Box, Egnyte, Google Drive sau orice alt furnizor de stocare care are un server MCP.

Pluginul **nu depinde de un anumit produs**: descrie fluxurile de lucru pe categorii (stocare, chat, e-mail etc.). Fișierul `.mcp.json` preconfigurează câteva servere MCP, dar merge orice server din aceeași categorie.

## Conectorii acestui plugin

| Categorie | Denumire în text | Servere incluse | Alte opțiuni |
|----------|-------------|-----------------|---------------|
| Legislație | `~~legislație` | Global law (Lexifina) | Portalul legislativ `legislatie.just.ro` și EUR-Lex, consultate manual |
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Stocare în cloud | `~~cloud storage` | Box, Egnyte | Dropbox, SharePoint, Google Drive |
| CLM (gestiunea contractelor) | `~~CLM` | — | Ironclad, Agiloft |
| CRM | `~~CRM` | — | Salesforce, HubSpot |
| E-mail | `~~email` | Gmail | Microsoft 365 |
| Semnătură electronică | `~~e-signature` | DocuSign | Adobe Sign, certSIGN, DigiSign, Trans Sped (semnături calificate) |
| Suită de birou | `~~office suite` | Microsoft 365 | Google Workspace |
| Evidența sarcinilor | `~~project tracker` | Atlassian (Jira/Confluence) | Linear, Asana |

## Despre conectorul Global law

- Adresă: `https://global-law.lexifina.com/mcp` (fără cont și fără cheie). Este un serviciu public al Lexifina, independent de Anthropic și de Ministerul Justiției.
- Doar citește: caută și returnează text de lege din corpusul `lexifina/romania-law` (și din corpusurile altor țări), cu data formei, actul care a făcut ultima modificare și linkul oficial.
- Căutările pleacă spre serverul Lexifina. Nu pune în interogări date cu caracter personal, nume de părți sau conținut confidențial din contracte; caută după act, articol sau noțiune juridică.
- Limite publicate de furnizor: 60 de apeluri pe minut și 10.000 pe zi de la aceeași adresă de rețea.
- Dacă serverul nu răspunde, skill-urile folosesc extrasele din dosarele `references/` și trimit la portalul oficial.
