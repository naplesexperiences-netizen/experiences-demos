# Ricerca scuola — Puglia (a.s. 2026/27) — parziale: Foggia e parte di Taranto

Nomine docenti dai bollettini SIDI degli Ambiti Territoriali pugliesi, con gli stessi script di
`ricerca-scuola-sicilia/`. Gli Ambiti sono cinque: Bari (che copre anche la provincia BAT, codici scuola `BT`),
Brindisi, Foggia, Lecce, Taranto.

## Stato al 21/12/2026

| Ambito | Sito | Stato |
|---|---|---|
| Foggia | www.ustfoggia.it | **fatto**: turni I–VIII (31/08 → 9/12) e conferme di continuità sul sostegno (28/08) |
| Bari e BAT | www.uspbari.it/usp | ha risposto una volta, poi connessione chiusa |
| Brindisi | www.istruzionebrindisi.it | connessione chiusa |
| Taranto | www.usptaranto.it | **parziale**: turni 6–10, 12 e 13 (20/10 → 16/12), scaricati il 21/12 quando il sito ha risposto a tratti. Mancano i turni 1–5 e 11 (pagine dell'elenco file non raggiungibili) e le conferme di continuità |
| Lecce | (probabilmente usplecce.it) | connessione chiusa |

Non si è provato ad aggirare i blocchi. Lo stesso giorno non rispondevano neanche i siti degli Ambiti
calabresi, lucani e di Caserta.

## Privacy

Come per la Sicilia: le colonne cognome, nome e data di nascita non vengono mai lette, i PDF non sono nel repo,
il codice scuola deve avere la sigla di una provincia pugliese e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 2.572 | Foggia: 1.958 nomine da GPS/GAE e 511 conferme di continuità sul sostegno; Taranto: 103 nomine (7 turni) |
| `anagrafe_scuole_statali_puglia_2026-27.csv` | 3.201 | Plessi statali di tutte le 6 province (anagrafe MIM 2026/27) |
| `riepilogo_istituti_2026-27.csv`, `riepilogo_comuni_2026-27.csv`, `riepilogo_classi_2026-27.csv` | | Totali |

`fonti_documenti.csv` elenca i 10 bollettini di Foggia e i 7 di Taranto usati.

## Numeri chiave (Foggia)

- **1.958 nomine**: 1.396 al 30/06, 172 al 31/08, 390 spezzoni (4.301 ore). 1.829 da GPS, 64 da GAE;
  **1.206 su sostegno** (62%).
- Comuni con più righe: Foggia 813, Cerignola 373, Manfredonia 144, San Severo 122, Lucera 100.
- Informatica A041: 9 nomine (4 al 31/08, 4 spezzoni, 1 al 30/06).

## Numeri chiave (Taranto, turni 6–13 senza l'11)

- **103 nomine**: 66 al 30/06, 5 al 31/08, 32 spezzoni (329 ore); **85 su sostegno**. Il turno 10 (4/12) da solo ne ha 63.
- Comuni: Taranto 37, Massafra 12, Martina Franca 10, Castellaneta 8, Grottaglie 7.

## Note sui file

Taranto il 4/12 ha pubblicato tre file del turno 10 (`…-27.pdf`, `-1.pdf`, `-2.pdf`): solo il primo si è
scaricato, quindi le righe del turno 10 potrebbero non essere la versione definitiva. Il turno 12 è caricato due
volte con file identici: se ne usa uno. Il numero di turno viene dal nome del file (`Bollettino-TURNO-N`).


Foggia pubblica per ogni turno `ESITI.pdf`, `DISPONIBILITA.pdf` e `RISERVE.pdf` (allegati al post, non linkati
nel testo: elenco preso da `wp/v2/media`). Il 23/09 ci sono due file esiti: si usa `ESITI-2.pdf`, quello allegato
al post del III turno; `ESITI-1.pdf` contiene le stesse righe più 8 ed è una versione precedente.

## Rifare le tabelle

```
python3 -I script/estrai_bollettini_sidi.py FG lavoro/fg/nomine.csv lavoro/fg/pdf/*     # Bari: BA+BT
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
