# Ricerca scuola — Toscana (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei dieci Ambiti Territoriali della Toscana, con gli stessi script di
`ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Fonte | Stato |
|---|---|---|
| Firenze | `ust.fi.it` (WordPress) | 24 turni (31/08 → 21/12) e conferme di continuità |
| Pistoia | `ufficioscolasticoprovinciale.pistoia.it` | turni I–XVII (xlsx) e conferme di continuità |
| Livorno | `ustli.it` (Joomla, allegati per articolo) | 26 bollettini (28/08 → 16/12) in ordine di pubblicazione; date dai metadati dei PDF |
| Prato | `ufficioscolasticoprovinciale.prato.it` | 19 turni (31/08 → 18/12) e conferme |
| Siena | `uspsi.it` | 20 turni (27/08 → 17/12) e conferme |
| Lucca | `ustlucca.it` | 8 bollettini definitivi (31/08 → 18/12) |
| Grosseto | `ufficioscolasticogrosseto.it/uff7` (Joomla) | 17 turni (31/08 → 21/12); il bollettino dell'XI turno non è leggibile |
| Massa-Carrara | `ustms.it` | 12 bollettini; 2 PDF senza testo leggibile |
| Pisa | `usp-pi.it` | **parziale**: 11 bollettini, la conferma di continuità non si è scaricata |
| Arezzo | `arezzoistruzione.it/usparezzo` (Joomla) | **parziale**: bollettini 2–10, manca il 1° turno (pagina d'archivio non raggiungibile) |

Le rettifiche pubblicate dopo i turni **non sono applicate**. I file uguali o contenuti in un altro file
sono scartati in automatico (sovrapposizione ≥ 90%).

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 11.844 | FI 3.651, PT 1.497, LI 1.464, PO 1.240, SI 1.097, LU 1.087, GR 648, MS 633, PI 275, AR 252 |
| `anagrafe_scuole_statali_toscana_2026-27.csv` | 3.200 | Plessi statali delle 10 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 168 file usati con l'URL dell'allegato.

## Numeri chiave

- **9.916 nomine da GPS/GAE** e **1.928 conferme di continuità sul sostegno**.
- 9.031 al 30/06, 612 al 31/08, 2.192 spezzoni (19.981 ore).
- **7.639 su sostegno** (64%); GUI 2.534.
- Comuni: Firenze 1.590, Prato 1.085, Livorno 637, Pistoia 586, Lucca 341, Siena 336.

## Rifare le tabelle

```
CONTENUTO=1 ORDINE=1 python3 -I script/estrai_bollettini_sidi.py FI lavoro/fi/nomine.csv lavoro/fi/fin/*
# (stesso comando per AR GR LI LU MS PI PT PO SI)
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
