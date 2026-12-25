# Ricerca scuola — Veneto (a.s. 2026/27)

Nomine docenti dai bollettini SIDI degli Ambiti Territoriali del Veneto (`<provincia>.istruzioneveneto.gov.it`),
con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Stato |
|---|---|
| Verona | 13 turni (28/08 → 16/12) e conferme di continuità; il sito espone i file solo sotto `/index.php/wp-json/` |
| Treviso | 15 turni (28/08 → 16/12) |
| Padova | 11 turni (28/08 → 10/12) e conferme di continuità |
| Belluno | 16 turni (28/08 → 17/12) e conferme di continuità |
| Rovigo | 16 turni (26/08 → 17/12) e conferme di continuità |
| Venezia | **solo scuole**: i bollettini sono pubblicati solo nell'albo online, non come allegati degli avvisi |
| Vicenza | **solo scuole**: i file trovati negli avvisi erano bollettini del 2021, scartati |

In alcuni PDF (Padova, Verona, Rovigo) il testo non permette di leggere il tipo di contratto o di graduatoria:
le righe ci sono, con quei campi vuoti. Le rettifiche pubblicate dopo i turni **non sono applicate**.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 8.118 | VR 2.896, TV 2.122, PD 1.844, BL 646, RO 610 |
| `anagrafe_scuole_statali_veneto_2026-27.csv` | 3.488 | Plessi statali delle 7 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 76 file usati con l'URL dell'allegato.

## Numeri chiave

- **7.474 nomine da GPS/GAE** e **644 conferme di continuità sul sostegno**.
- 3.671 al 30/06, 893 al 31/08, 1.565 spezzoni (10.106 ore); 1.989 righe senza tipo di contratto leggibile.
- **4.252 su sostegno** (52%).
- Comuni: Verona 967, Padova 564, Treviso 305, Legnago 257, Conegliano 245, Castelfranco Veneto 245.
