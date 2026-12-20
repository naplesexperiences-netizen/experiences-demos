# Ricerca scuola — provincia di Salerno, a.s. 2026/27

Tabelle anonime su **supplenze dei docenti**, **cattedre e ore disponibili** e **posti ATA disponibili**
nelle scuole statali della provincia di Salerno. Stesso metodo della cartella `ricerca-scuola-napoli/`.

Dati aggiornati al 17 dicembre 2026 (14° bollettino).

## Da dove vengono i dati

Il sito dell'Ufficio X – Ambito territoriale di Salerno (`uat-salerno.it`) non era raggiungibile durante il lavoro:
connessioni interrotte, certificato scaduto, errori 503. Gli stessi atti sono pubblicati sul portale MIM, nella pagina
dell'ambito: <https://www.mim.gov.it/web/miur-usr-campania/uat-salerno>. L'elenco completo degli
allegati usati è in `fonti_documenti.csv`.

| Fonte | Cosa contiene |
|---|---|
| Bollettini supplenze 1–14 (GPS, GAE, GUI) | nomine dei docenti a tempo determinato |
| Quadro disponibilità docenti per utilizzazioni e assegnazioni provvisorie (4 zip: infanzia, primaria, I e II grado) | cattedre e ore libere dopo la mobilità |
| ATA – disponibilità contratti a T.D. (CS I, II e III convocazione; AA; AT; altri profili) | posti per supplenti ATA |
| ATA – disponibilità per immissioni in ruolo (AA, AT, CS) | posti dati ai nuovi assunti di ruolo |
| ATA – disponibilità per utilizzazioni e assegnazioni provvisorie (provinciali e interprovinciali) | posti per il personale di ruolo |
| Anagrafe scuole statali MIM (`SCUANAGRAFESTAT`, 2026/27) | nomi ufficiali, comuni, istituto di riferimento |
| openpolis `geojson-italy` (provincia 065) | confini dei 158 comuni, in `geo/` |

## Privacy

I bollettini, anche quelli intitolati «privacy», riportano **cognome, nome, data e provincia di nascita** dei
supplenti. I PDF restano fuori dal repository (`.gitignore`). Gli script leggono solo colonne a vocabolario controllato:
codici, numeri e tipologie. Nessun nome né data di nascita finisce nelle tabelle.

Il codice scuola viene accettato solo se ha la forma `SA` + 2 lettere + 6 caratteri, di cui almeno una cifra. Senza
questo controllo un cognome di 10 lettere che inizia per «SA» veniva letto come codice. I file delle disponibilità
(docenti e ATA) non contengono dati personali.

## Tabelle (`tabelle/`)

| File | Righe | Contenuto |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 2.738 | una riga per nomina: bollettino, classe di concorso, graduatoria e fascia, posizione e punteggio, scuola, contratto (al 30/06, al 31/08, spezzone), ore, tipo cattedra e posto |
| `disponibilita_docenti_2026-27.csv` | 2.702 | quadro delle disponibilità: ordine, posto comune/sostegno, classe, scuola, posti, ore, cattedre |
| `disponibilita_ata_2026-27.csv` | 1.063 | posti ATA per procedura, profilo, area (AT), scuola: al 31/08, al 30/06, ore part time |
| `riepilogo_istituti_2026-27.csv` | 172 | totali per istituto (nomine, disponibilità docenti, posti ATA) |
| `riepilogo_comuni_2026-27.csv` | 69 | gli stessi totali per comune, con codice catastale per la mappa |
| `riepilogo_classi_2026-27.csv` | 134 | per classe di concorso: nomine per tipo di contratto e disponibilità |
| `anagrafe_scuole_statali_salerno_2026-27.csv` | 1.311 | plessi statali della provincia |

Ogni tabella è collegata all'anagrafe: `comune`, `cod_catastale`, `cod_istituto`, `istituto` e `aggancio_anagrafe`.
`aggancio_anagrafe` vale `codice` (plesso trovato), `codice istituto` oppure `istituto`. `istituto` indica i codici
di organico, come le sezioni di infanzia `SAAA…`, ricondotti all'istituto con le stesse cifre centrali.

## Cosa dicono i numeri (sintesi)

**Supplenze dei docenti (bollettini 1–14):**
- 2.738 nomine in 171 istituti e 68 comuni:
  - 1.940 al 30/06;
  - 127 al 31/08;
  - 665 spezzoni, per circa 7.700 ore.
- Due nomine su tre (1.804) sono **su sostegno**.
- Comuni con più nomine: Salerno (323), Battipaglia (150), Nocera Inferiore (131), Scafati (126), Sarno (121).

**Disponibilità docenti dopo la mobilità (quadro di agosto):**

| Ordine | Posto comune | Sostegno |
|---|---|---|
| Infanzia | 8 posti e 179 ore | 223 posti e 398 ore |
| Primaria | 8 posti e 595 ore (compresa inglese) | 982 posti e 2.784 ore |
| I grado | 35 posti e 1.246 ore | 492 posti e 1.449 ore |
| II grado | 3.465 ore residue e 205 cattedre | 836 posti e 396 ore |

**Posti ATA per supplenti (contratti a T.D.):**

| Profilo | Al 31/08 | Al 30/06 | Ore di part time | Scuole |
|---|---:|---:|---:|---:|
| Collaboratori scolastici (CS) | 92 | 164 | 433 | 93 |
| Assistenti amministrativi (AA) | 26 | 93 | 454 | 92 |
| Assistenti tecnici (AT) | 17 | 41 | 162 | 40 |
| Altri profili (OPAZAG, CUO) | 6 | 4 | — | — |

- Le righe dei CS sommano le tre convocazioni. Un posto rimasto libero alla prima convocazione può ricomparire nella
  seconda. Per la fotografia iniziale usare solo `fase = I convocazione`.
- Posti ATA per immissioni in ruolo: 131 CS, 40 AA, 20 AT.
- I file delle supplenze ATA non contengono posti di DSGA. I 6 posti DSGA del quadro sono per le assegnazioni
  provvisorie; i posti DSGA rimasti scoperti si coprono con interpelli delle singole scuole, che qui non sono raccolti.

## Come rifare tutto

```bash
# PDF e zip scaricati dal portale MIM in <lavoro>/pdf (vedi fonti_documenti.csv),
# zip estratti in <lavoro>/zip/<nome_zip>/
python3 -I script/estrai_tutti.py <lavoro>/pdf <lavoro>/nomine.csv
python3 -I script/estrai_disponibilita_docenti.py <lavoro>/zip <lavoro>/disp_doc.csv
python3 -I script/estrai_disponibilita_ata.py <lavoro>/pdf <lavoro>/disp_ata.csv
# <lavoro> deve contenere anche SCUANAGRAFESTAT20262720260901.csv e p65.geojson
python3 -I script/costruisci_tabelle.py <lavoro> .
```

`estrai_tutti.py` cerca i bollettini per prefisso numerico del file: la tabella `BOLL` in cima allo script dice quale
file corrisponde a quale bollettino.

## Limiti noti

**Cosa i dati non dicono:**
- Le nomine dicono dove è andato un supplente, **non quali posti sono liberi oggi**. Un posto rifiutato riappare nel
  bollettino successivo: la stessa scuola e classe può comparire più volte.
- Le supplenze conferite direttamente dalle scuole (graduatorie d'istituto, interpelli) e le conferme sul sostegno per
  continuità non sono nelle nomine.
- Le rettifiche ai bollettini non sono applicate.

**Lettura dei PDF:**
- Nel 12° bollettino l'intestazione non si legge: 6 righe ricostruite solo dalla posizione.
- 6 nomine sono senza tipo di contratto e 1 senza classe di concorso, per celle spezzate fra pagine.
- La disponibilità di educazione motoria in primaria è esclusa: il file riporta solo 3 cifre del codice scuola.
- Per il sostegno del II grado il file indica l'istituto per nome. È stato collegato al codice confrontando nome e
  comune; 9 casi sono stati collegati a mano (`MANUALE` in `costruisci_tabelle.py`).

**Interpretazione delle colonne:**
- Nel II grado la colonna «Cattedre esterne» contiene le ore della cattedra nella scuola. Per questo è in
  `ore_cattedra_esterna`, e nei riepiloghi ogni riga conta come una cattedra.
- Le classi `AM..` e `AS..` sono le nuove classi accorpate di I e II grado. Per esempio AM12 sostituisce A022.
