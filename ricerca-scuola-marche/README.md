# Ricerca scuola — Marche (a.s. 2026/27) — parziale

Nomine docenti dai bollettini SIDI degli Ambiti Territoriali marchigiani, con gli stessi script di
`ricerca-scuola-sicilia/`. Ascoli Piceno e Fermo hanno un solo Ambito e **i codici delle scuole di Fermo
cominciano con AP** (193 plessi su 193); quelli di Pesaro e Urbino con **PS**.

## Stato al 22/12/2026

| Ambito | Fonte | Stato |
|---|---|---|
| Ancona | `istruzione-ancona.it` | bollettini II–XXI e successivi; manca il I e le conferme di continuità (una pagina dell'elenco file non risponde) |
| Ascoli Piceno-Fermo | sito dell'Ambito (WordPress) | turni 1–8, 10–17, 19 e conferme di continuità (31/08 + integrazione 1/09). Manca il 9 (download non riuscito) e il 18 (non tra i file). Rettifiche e la lista di continuità del 28/08, poi sostituita, esclusi |
| Pesaro e Urbino | `usppesarourbino.it` | **solo 3 bollettini** tra i file del sito: 15/09 (senza numero di turno), turno 6, turno 12 |
| Macerata | `uspmc.sinp.net` | **non incluso**: il sito non ha risposto il 21 e il 22/12/2026 |

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i PDF non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 1.835 | AP-FM 1.407, AN 380, PS 48 |
| `anagrafe_scuole_statali_marche_2026-27.csv` | 1.561 | Plessi statali delle 5 province |
| `riepilogo_*.csv` | | Totali |

## Numeri chiave

- **1.376 nomine da GPS/GAE** e 459 conferme di continuità (Ascoli-Fermo).
- 1.319 al 30/06, 72 al 31/08, 444 spezzoni (2.767 ore); **1.284 su sostegno**.
- Comuni: Fermo 232, San Benedetto del Tronto 217, Ascoli Piceno 210, Porto Sant'Elpidio 173, Ancona 113.

## Note sui file

I PDF di Ascoli-Fermo non hanno intestazione di tabella e ogni riga sta in una cella: si leggono con
`CONTENUTO=1`, dal testo di `pdftotext -layout` diviso in record. I bollettini di Ancona numerati in romano
sono stati rinominati `bollettino-turno-II` ecc. `script/fonti.py` abbina ogni file usato all'allegato
pubblicato lo stesso giorno (`fonti_documenti.csv`).

## Rifare le tabelle

```
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py AN lavoro/an/nomine.csv lavoro/an/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py AP+FM lavoro/apfm/nomine.csv lavoro/apfm/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py PS lavoro/pu/nomine.csv lavoro/pu/fin/*
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
