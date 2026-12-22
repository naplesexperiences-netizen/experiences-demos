# Ricerca scuola — Sardegna (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei 4 Ambiti Territoriali della Sardegna, pubblicati sul portale del
Ministero (`www.mim.gov.it/web/<provincia>/`), con gli stessi script di `ricerca-scuola-sicilia/`.
Le province storiche (Medio Campidano, Sulcis Iglesiente, Gallura, Ogliastra) sono attribuite all'Ambito
di Cagliari, Sassari o Nuoro, come nell'anagrafe del Ministero.

## Stato al 22/12/2026

| Ambito | Righe | Bollettini (date) | Note |
|---|---:|---:|---|
| Sassari | 3.013 | 7 | conferme di continuità e turni fino al VII |
| Cagliari | 2.955 | 4 | **parziale**: conferme e primo turno di fine agosto, poi 17/11 e 15/12 |
| Nuoro | 430 | 16 | conferme di continuità |
| Oristano | 400 | 11 | elenchi incarichi dagli zip dei turni (scartate le disponibilità) |

Decreti, guide e disponibilità sono scartati. Le rettifiche **non sono applicate**.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 6.798 | Una riga per nomina |
| `anagrafe_scuole_statali_sardegna_2026-27.csv` | 1.875 | Plessi statali |
| `riepilogo_*.csv` | | Totali |

`fonti_documenti.csv` elenca i 39 file usati con l'URL dell'allegato.

## Numeri chiave

- **4.828 nomine da GPS/GAE** e **1.970 conferme di continuità sul sostegno**.
- 5.664 al 30/06, 424 al 31/08, 710 spezzoni (8.120 ore).
- **5.278 su sostegno** (78%); GPS 4.633, GUI 1.991.
- Comuni: Sassari 965, Cagliari 697, Olbia 506, Quartu Sant'Elena 272, Alghero 271, Oristano 210.
