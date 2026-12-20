# Ricerca scuola — Sicilia (a.s. 2026/27)

Tabelle sulle supplenze dei docenti nelle 9 province siciliane, ricavate dai bollettini pubblici
degli Ambiti Territoriali (siti `pa.`, `ct.`, `me.`, `ag.`, `cl-en.`, `rg.`, `sr.`, `tp.usr.sicilia.it`;
per Palermo anche l'albo pretorio online), dal 28/08 al 18/12/2026.
Stessa impostazione delle cartelle della Campania (`ricerca-scuola-napoli/`, `-salerno/`, `-caserta/`).
Le tabelle alimentano il sito `ricerca-scuola-sud/cerca/`.

## Privacy

I bollettini contengono cognome, nome e spesso data di nascita. Gli script **non leggono mai** quelle colonne:
prendono le colonne per nome d'intestazione e tengono solo classe, graduatoria, fascia, posizione, punteggio,
scuola, contratto, ore, tipo di cattedra e di posto. PDF, xlsx e zip non sono nel repo (`pdf/` e `lavoro/` sono in
`.gitignore`). Il codice scuola è accettato solo se ha la sigla della provincia e contiene una cifra, quindi
un cognome non può finire nella colonna `cod_scuola`. Da `fonti_documenti.csv` sono tolti i provvedimenti
su una singola persona, che hanno il nome nel nome del file.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 17.266 | Una riga per nomina da GPS/GAE (13.259) o conferma di continuità sul sostegno (4.007) |
| `anagrafe_scuole_statali_sicilia_2026-27.csv` | 5.188 | Plessi statali (anagrafe MIM 2026/27) |
| `riepilogo_istituti_2026-27.csv` | 822 | Totali per istituto |
| `riepilogo_comuni_2026-27.csv` | 269 | Totali per comune |
| `riepilogo_classi_2026-27.csv` | 789 | Totali per provincia e classe di concorso |

`fonti_documenti.csv` elenca i 394 allegati trovati negli articoli sulle nomine, con la colonna `usato` (101 usati).

## Copertura per provincia

| Provincia | Righe | Cosa c'è | Cosa manca |
|---|---:|---|---|
| Palermo | 6.101 | Turni I–X (il I nella versione rettificata del 31/08; I–IV dall'albo online), conferme di continuità | — |
| Catania | 4.564 | 12 turni su 13, conferme di continuità | il 4° turno (file non scaricabile), una revoca |
| Messina | 1.644 | Turni I–X (il IX rettificato) | conferme di continuità non trovate |
| Siracusa | 1.254 | Bollettini 1–6 (xlsx) | — |
| Trapani | 1.146 | Bollettini 1, 2, 4–9 | il 3° e le conferme di continuità sono PDF senza tabella |
| Ragusa | 976 | 13 pubblicazioni (un file per ordine di scuola), conferme di continuità | le rettifiche parziali |
| Agrigento | 678 | Turni I–XI (il I rettificato), conferme di continuità | — |
| Caltanissetta | 537 | 11 turni (zip con xlsx, separati da Enna per nome file) | — |
| Enna | 366 | 11 turni | — |

`n_turno` è il numero scritto nel nome del file (II-turno, ottavo, bollettino-5) quando c'è, altrimenti l'ordine
di pubblicazione; per Ragusa è sempre l'ordine di pubblicazione. I file pubblicati lo stesso giorno contano
come un solo turno.

## Numeri chiave

- **13.259 nomine** da GPS/GAE: 10.853 al 30/06, 329 al 31/08, 2.077 spezzoni (23.244 ore).
  10.459 da GPS, 1.520 da GAE, 826 da graduatorie GUI; **8.568 su sostegno** (65%).
- **4.007 conferme di continuità** sul sostegno (Palermo 2.110, Catania 1.625, Ragusa 235, Agrigento 37).
- Classi con più nomine: ADEE 3.251, ADMM 2.054, ADSS 1.805, ADAA 1.453, EEEE 933.
- Comuni con più righe: Palermo 3.093, Catania 1.996, Messina 729, Bagheria 545, Siracusa 465, Carini 357,
  Vittoria 318, Trapani 303.
- Informatica A041: 73 nomine (48 al 30/06, 22 spezzoni, 3 al 31/08).

## Limiti

- **Niente ATA**: ogni provincia pubblica i posti ATA in un formato diverso; non sono ancora estratti.
- Le **rettifiche parziali** (poche righe che correggono un bollettino) non sono conteggiate. Sono tenute
  solo quelle che sostituiscono l'intero bollettino (elenco in `lavoro/<prov>/tenere.txt`, fuori dal repo).
- Le colonne graduatoria e fascia del II turno di Agrigento non si leggono (testo sovrapposto nel PDF):
  restano vuote, il resto della riga è corretto.
- 2.218 righe sono agganciate all'anagrafe tramite l'istituto e non il plesso (codice non presente nell'anagrafe 2026/27).
- Le supplenze date direttamente dalle scuole (graduatorie d'istituto, interpelli) non passano dagli Ambiti e non sono qui.

## Rifare le tabelle

Per ogni provincia: bollettini in `lavoro/<prov>/pdf/` (zip scompattati, un file per ordine di scuola), poi

```
python3 -I script/estrai_bollettini_sidi.py PA lavoro/pa/nomine.csv lavoro/pa/pdf/*      # ORDINE=1 per numerare solo per data
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
python3 -I script/fonti_documenti.py lavoro fonti_documenti.csv
```
