# Ricerca scuola — Umbria (a.s. 2026/27)

Nomine docenti dai bollettini SIDI di Perugia e Terni, pubblicati in xlsx dall'Ufficio Scolastico Regionale
(`istruzione.umbria.it`, file dal 15/08), con gli stessi script di `ricerca-scuola-sicilia/`.

## Stato al 22/12/2026

| Ambito | Stato |
|---|---|
| Perugia | serie "NN-Bollettino_TotaleNomine": turni 1, 2, 4, 6–14, 16–28 (26/08 → 21/12). **Esclusi 3, 5 e 15**: ripetono quasi riga per riga il file successivo (192/193, 53/54, 202/209 righe uguali). Manca il 2bis del 31/08 (download non riuscito) e le conferme di continuità, che tra i file non ci sono |
| Terni | serie "Bollettino-totale-nomine": 13 bollettini (3/09 → 16/12), numerati in ordine di pubblicazione, e le conferme di continuità sul sostegno (29/08). Tre file di fine agosto quasi uguali al primo bollettino (603–621 righe su 627 in comune) sono stati lasciati fuori; il file del 13/11 non ha tabella |

Le due serie si distinguono dalla sigla dei codici scuola (tutti PG o tutti TR in ogni file).

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i file non sono nel repo.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 5.049 | PG 3.804, TR 1.245 |
| `anagrafe_scuole_statali_umbria_2026-27.csv` | 968 | Plessi statali di Perugia e Terni |
| `riepilogo_*.csv` | | Totali |

## Numeri chiave

- **4.637 nomine da GPS/GAE** e 412 conferme di continuità (solo Terni).
- 4.192 al 30/06, 200 al 31/08, 657 spezzoni (7.892 ore); GUI 1.288 (graduatorie d'istituto, molto più che nel Sud).
- **3.917 su sostegno** (78%).
- Comuni: Perugia 1.254, Terni 736, Foligno 334, Assisi 289, Spoleto 220.

## Rifare le tabelle

```
python3 -I script/estrai_bollettini_sidi.py PG lavoro/nomine_pg.csv lavoro/pg/*      # file rinominati turno-N
ORDINE=1 python3 -I script/estrai_bollettini_sidi.py TR lavoro/nomine_tr.csv lavoro/tr/*
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/nomine_*.csv
```
