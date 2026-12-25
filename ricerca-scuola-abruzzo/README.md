# Ricerca scuola — Abruzzo (a.s. 2026/27)

Nomine docenti dai bollettini SIDI dei tre Ambiti Territoriali abruzzesi (Chieti-Pescara, L'Aquila, Teramo),
con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Fonte | Stato |
|---|---|---|
| Chieti | `istruzionechietipescara.it` (WordPress, file dal 15/08) | turni 1–12 e conferme di continuità sul sostegno (lista rettificata) |
| Pescara | stesso sito | turni 1 e 3–12 e conferme di continuità (rettificata). **Turno 2 escluso**: nel PDF i codici scuola sono troncati (9 caratteri) |
| L'Aquila | sito dell'Ambito (WordPress) | turni 1, 2, 3, 5, 6, 7, 10, 11 e continuità. **Esclusi i turni 4, 8, 9**: testo illeggibile o righe senza codice scuola. Del turno 5 si usa la versione "-1", che contiene l'altra |
| Teramo | `csateramo.it/wpusp` (archivio "nomine"; l'API dei file non risponde) | turni 1–16 (28/08 → 17/12), abbinati al turno dal titolo della notizia |

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i PDF non sono nel repo, il codice scuola
deve avere la sigla della provincia e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 5.283 | CH 1.855, PE 1.258, AQ 1.256, TE 914 |
| `anagrafe_scuole_statali_abruzzo_2026-27.csv` | 1.439 | Plessi statali delle 4 province (anagrafe MIM 2026/27) |
| `riepilogo_istituti_2026-27.csv`, `riepilogo_comuni_2026-27.csv`, `riepilogo_classi_2026-27.csv` | | Totali |

`fonti_documenti.csv` elenca i 50 file usati con l'URL dell'allegato.

## Numeri chiave

- **3.558 nomine da GPS/GAE** e **1.725 conferme di continuità sul sostegno**.
- 4.522 al 30/06, 94 al 31/08, 651 spezzoni (7.173 ore); 16 righe di Teramo senza contratto leggibile.
- **4.195 su sostegno** (79%).
- Comuni: Pescara 590, L'Aquila 373, Avezzano 308, Lanciano 306, Chieti 302.

## Note sui file

- Alcuni PDF di Teramo, L'Aquila e Pescara non hanno colonne separabili: con `CONTENUTO=1` l'estrattore
  legge il testo di `pdftotext -layout` diviso in record (dalla riga che comincia con la classe di concorso
  alla successiva) e prende solo classe, GPS/GAE, contratto, cattedra e posto. I codici scuola senza un
  record leggibile sono contati e scartati.
- I file con nomi generici ("Bollettino-DEFINITIVO-2.pdf") sono stati rinominati con il turno della notizia
  (`file_usato`).

## Rifare le tabelle

```
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py CH+PE lavoro/chpe/nomine.csv lavoro/chpe/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py AQ lavoro/aq/nomine.csv lavoro/aq/fin/*
CONTENUTO=1 python3 -I script/estrai_bollettini_sidi.py TE lavoro/te/nomine.csv lavoro/te/fin/*
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
