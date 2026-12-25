# Ricerca scuola — Emilia-Romagna (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei nove Ambiti Territoriali dell'Emilia-Romagna
(`<sigla>.istruzioneer.gov.it`), con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Stato |
|---|---|
| Bologna | turni 1–27 (31/08 → 21/12) pubblicati come fogli Google collegati agli avvisi, più la «Fase 0» di conferma della continuità |
| Parma | 27 turni/esiti (28/08 → 14/12) e conferme di continuità |
| Reggio Emilia | 26 bollettini (31/08 → 21/12) |
| Forlì-Cesena | 22 bollettini; 2 PDF stampati come immagine, non leggibili |
| Piacenza | 22 bollettini (28/08 → 02/12) |
| Modena | 20 turni e conferme di continuità per grado (28/08) |
| Ferrara | 19 turni e «turno 0» di conferma |
| Rimini | 15 bollettini (31/08 → 21/12) |
| Ravenna | **parziale**: solo 2 bollettini pubblicati come file (09/09, 30/10) |

Le rettifiche pubblicate dopo i turni **non sono applicate**.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra. Forlì-Cesena ha la sigla **FO** nei codici scuola.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 14.837 | BO 3.296, MO 2.735, RE 2.097, PR 1.491, RN 1.421, FO 1.384, FE 1.252, PC 1.068, RA 93 |
| `anagrafe_scuole_statali_emilia-romagna_2026-27.csv` | 3.022 | Plessi statali delle 9 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 196 file usati con l'URL dell'allegato (per Bologna l'indirizzo del foglio).

## Numeri chiave

- **13.107 nomine da GPS/GAE** e **1.730 conferme di continuità sul sostegno**.
- 9.699 al 30/06, 1.729 al 31/08, 3.150 spezzoni (27.090 ore).
- **8.503 su sostegno** (57%); GUI 2.824.
- Comuni: Bologna 1.128, Reggio Emilia 817, Modena 773, Parma 696, Rimini 593, Piacenza 582.

## Rifare le tabelle

```
CONTENUTO=1 ORDINE=1 python3 -I script/estrai_bollettini_sidi.py BO lavoro/bo/nomine.csv lavoro/bo/fin/*
# (stesso comando per FE FO MO PC PR RA RE RN)
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
