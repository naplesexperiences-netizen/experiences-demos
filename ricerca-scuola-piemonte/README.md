# Ricerca scuola — Piemonte (a.s. 2026/27)

Nomine docenti dai bollettini SIDI degli Ambiti Territoriali del Piemonte (`istruzionepiemonte.it/<ambito>/`,
un unico WordPress con un sotto-sito per ufficio), con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Stato |
|---|---|
| Torino | turni 1–4 e 6–15 (29/08 → 11/12), pubblicati come archivi zip con un foglio Excel; manca il turno 5; conferme di continuità non trovate |
| Cuneo | 24 bollettini («fasi») e conferme di continuità; i primi bollettini sono export SIDI in CSV dentro archivi zip |
| Alessandria e Asti | un solo ufficio: 45 file in ordine di pubblicazione, conferme di continuità di Alessandria; la provincia si ricava dal codice scuola |
| Novara | 14 bollettini (28/08 → 16/12) |
| Vercelli | 19 bollettini (28/08 → 27/11) |
| Biella | 12 bollettini e conferme di continuità |
| Verbano-Cusio-Ossola | **parziale**: 13 bollettini e conferme di continuità; 2 file non scaricati |

Le rettifiche pubblicate dopo i turni **non sono applicate**. Quando lo stesso bollettino è pubblicato in PDF e
in Excel si usa una sola versione.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette (nemmeno nei CSV degli archivi zip), i file non
sono nel repo, il codice scuola deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 15.852 | TO 7.435, CN 2.428, AL 1.661, NO 1.380, AT 981, VC 951, BI 691, VB 325 |
| `anagrafe_scuole_statali_piemonte_2026-27.csv` | 3.854 | Plessi statali delle 8 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 148 file usati con l'URL dell'allegato (per gli zip, l'URL dell'archivio).

## Numeri chiave

- **14.662 nomine da GPS/GAE** e **1.190 conferme di continuità sul sostegno**.
- 11.963 al 30/06, 1.310 al 31/08, 2.579 spezzoni (31.090 ore).
- **9.857 su sostegno** (62%); GUI 3.342.
- Comuni: Torino 2.918, Novara 808, Asti 578, Alessandria 505, Vercelli 473, Biella 391.

## Rifare le tabelle

```
CONTENUTO=1 ORDINE=1 python3 -I script/estrai_bollettini_sidi.py TO lavoro/to/nomine.csv lavoro/to/fin/*
CONTENUTO=1 ORDINE=1 python3 -I script/estrai_bollettini_sidi.py AL+AT lavoro/al-at/nomine.csv lavoro/al-at/fin/*
# (stesso comando per CN NO VC BI VB)
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
