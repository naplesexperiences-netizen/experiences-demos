# Ricerca scuola — Lazio (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei cinque Ambiti Territoriali del Lazio, con gli stessi script di
`ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Fonte | Stato |
|---|---|---|
| Roma | `atpromaistruzione.it/atp` (WordPress) | turni 1–14 (28/08 → 11/12) e conferme di continuità sul sostegno (5 file identici, uno usato) |
| Latina | `usplatina.it/wp` | turni 1–10 (29/08 → 25/11) e conferme di continuità |
| Frosinone | `uspistruzione.fr.it/wp2` | bollettini 1–16 (27/08 → 16/12), conferme di continuità e integrazione |
| Viterbo | `provveditoratostudiviterbo.it` (pagine statiche, archivio 2026) | turni 1–19 (28/08 → 18/12) e conferme di continuità; date dai decreti di pubblicazione |
| Rieti | `usp-rieti.it` | 12 bollettini (28/08 → 20/11) in ordine di pubblicazione, conferme di continuità |

Le rettifiche e revoche pubblicate dopo i turni (Latina, Frosinone) **non sono applicate**: le tabelle
riportano le nomine come uscite dai bollettini.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 25.094 | RM 17.168, LT 3.451, FR 1.968, VT 1.637, RI 870 |
| `anagrafe_scuole_statali_lazio_2026-27.csv` | 4.036 | Plessi statali delle 5 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 76 file usati con l'URL dell'allegato.

## Numeri chiave

- **19.493 nomine da GPS/GAE** e **5.601 conferme di continuità sul sostegno**.
- 21.627 al 30/06, 491 al 31/08, 2.976 spezzoni (19.135 ore).
- **18.674 su sostegno** (74%); GUI 5.588.
- Comuni: Roma 10.446, Latina 1.000, Aprilia 533, Pomezia 467, Viterbo 412, Fiumicino 392.

## Rifare le tabelle

```
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py RM lavoro/rm/nomine.csv lavoro/rm/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py LT lavoro/lt/nomine.csv lavoro/lt/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py FR lavoro/fr/nomine.csv lavoro/fr/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py VT lavoro/vt/nomine.csv lavoro/vt/fin/*
CONTENUTO=1 ORDINE=1 python3 -I script/estrai_bollettini_sidi.py RI lavoro/ri/nomine.csv lavoro/ri/fin/*
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
