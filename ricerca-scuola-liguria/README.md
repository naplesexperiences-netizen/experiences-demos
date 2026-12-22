# Ricerca scuola — Liguria (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei quattro Ambiti Territoriali della Liguria (`istruzione<provincia>.gov.it`,
CMS Spaggiari: una pagina per turno, allegati su `cspace.spaggiari.eu` o `tools.php?act=downloadFile`),
con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Stato |
|---|---|
| Savona | 17 turni (28/08 → 17/12) e conferme di continuità; alcuni bollettini sono export SIDI in CSV |
| La Spezia | 14 turni (28/08 → 07/12) e conferme di continuità |
| Imperia | 14 turni e conferme di continuità; il primo turno è un PDF quasi illeggibile (5 righe) |
| Genova | **parziale**: turni V–XI e XXVI–XXXVI; le pagine dei turni I–IV non sono state trovate e per i turni XII–XXV è pubblicato solo il decreto, senza l'elenco |

I file delle graduatorie (GPS definitive) e i decreti sono scartati. Le rettifiche **non sono applicate**.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 2.479 | SV 1.072, SP 872, GE 268, IM 267 |
| `anagrafe_scuole_statali_liguria_2026-27.csv` | 1.267 | Plessi statali delle 4 province |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 61 file usati con l'URL dell'allegato.

## Numeri chiave

- **1.827 nomine da GPS/GAE** e **652 conferme di continuità sul sostegno**.
- 1.792 al 30/06, 266 al 31/08, 421 spezzoni (4.029 ore).
- **1.770 su sostegno** (71%); GUI 1.034.
- Comuni: La Spezia 564, Savona 376, Genova 211, Albenga 122, Alassio 99.
