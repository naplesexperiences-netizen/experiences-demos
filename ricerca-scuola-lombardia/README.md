# Ricerca scuola — Lombardia (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei 12 Ambiti Territoriali della Lombardia, pubblicati sul portale del
Ministero (`www.mim.gov.it/web/<provincia>/`, allegati in `/documents/...`), con gli stessi script di
`ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Righe | Bollettini (date) | Note |
|---|---:|---:|---|
| Milano | 9.071 | 9 | conferme di continuità; manca il 2° turno |
| Brescia | 3.723 | 13 | conferme di continuità; manca il 4° turno |
| Bergamo | 2.899 | 21 | |
| Pavia | 1.466 | 14 | alcuni turni mancanti |
| Cremona | 1.360 | 11 | conferme di continuità |
| Como | 1.237 | 6 | conferme di continuità e scorrimenti 6–10 |
| Lodi | 1.056 | 2 | **parziale**: pubblicazioni fino all'11/09 |
| Lecco | 986 | 26 | conferme di continuità e scorrimenti |
| Varese | 834 | 14 | |
| Mantova | 761 | 12 | conferme di continuità |
| Sondrio | 542 | 11 | quasi solo conferme di continuità; il primo bollettino dà poche righe |
| Monza e Brianza | 406 | 10 | **parziale**: manca il primo turno |

Le rettifiche pubblicate dopo i turni **non sono applicate**. Gli archivi zip con l'export SIDI sono letti
solo dal file `Bollettino_TotaleNomine.csv`.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 24.341 | Una riga per nomina |
| `anagrafe_scuole_statali_lombardia_2026-27.csv` | 6.457 | Plessi statali delle 12 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 156 file usati con l'URL dell'allegato.

## Numeri chiave

- **20.479 nomine da GPS/GAE** e **3.862 conferme di continuità sul sostegno**.
- 15.151 al 30/06, 4.468 al 31/08, 4.675 spezzoni (49.883 ore).
- **13.080 su sostegno** (54%); GPS 13.909, GUI 3.924.
- Comuni: Milano 3.505, Brescia 644, Bergamo 544, Cremona 435, Lodi 366, Pavia 355.
