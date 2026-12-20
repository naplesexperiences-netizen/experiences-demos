# Ricerca scuola — provincia di Caserta (a.s. 2026/27)

Tabelle sulle supplenze dei docenti e sui posti ATA in provincia di Caserta,
ricavate dai documenti pubblici dell'Ufficio scolastico territoriale
(www.uat-caserta.it, sezione news e avvisi, settembre–dicembre 2026).
Stessa impostazione di `ricerca-scuola-napoli/` e `ricerca-scuola-salerno/`.

## Privacy

I bollettini di nomina contengono cognome, nome e data/provincia di nascita.
Gli script **non leggono mai** quelle colonne: estraggono solo classe, graduatoria,
fascia, posizione, punteggio, scuola, contratto e ore. I PDF non sono nel repo
(`pdf/` è in `.gitignore`). Il codice scuola è riconosciuto solo se contiene una
cifra, così un cognome non può finire nella colonna `cod_scuola`.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 1.770 | Una riga per nomina da GPS/GAE nei 9 bollettini (31/08 → 17/12/2026) |
| `disponibilita_supplenze_per_bollettino_2026-27.csv` | 1.518 | Report SIDI "disponibilità per supplenze" allegati a ogni bollettino |
| `disponibilita_ata_2026-27.csv` | 568 | Posti ATA: turni di supplenza t.d. (AT, AA, CS, OPAZAG), immissioni in ruolo, posti dopo i movimenti |
| `anagrafe_scuole_statali_caserta_2026-27.csv` | 858 | Plessi statali (anagrafe MIM 2026/27) |
| `riepilogo_istituti_2026-27.csv` | 138 | Totali per istituto |
| `riepilogo_comuni_2026-27.csv` | 60 | Totali per comune |
| `riepilogo_classi_2026-27.csv` | 117 | Totali per classe di concorso |

`fonti_documenti.csv` elenca i 155 allegati trovati, con la colonna `usato`.

## Numeri chiave

- **1.770 nomine docenti**: 1.189 al 30/06, 47 al 31/08, 534 spezzoni (5.939 ore in tutto).
  1.707 da GPS, 63 da GAE; **1.110 su sostegno** (63%).
- Comuni con più nomine: Aversa 193, Mondragone 129, Castel Volturno 116,
  Sessa Aurunca 114, Caserta 112, Marcianise 99.
- Informatica A041: 12 nomine (5 al 30/06, 7 spezzoni).
- **ATA, supplenze t.d.**: 209 posti CS in 93 istituti, 88 AT, 60 AA, 1 OPAZAG.
  Immissioni in ruolo: 96 CS, 33 AA, 17 AT.

## Limiti

- I report di disponibilità sono i posti **offerti** a ogni bollettino, e coincidono
  quasi con le nomine (es. 17/12: 53 offerti, 53 nominati). Non mostrano i posti
  rimasti scoperti.
- Per CS e AA non sono state trovate le liste del primo turno: i dati partono dai turni
  pubblicati.
- I quadri OF per le utilizzazioni (`*_DISPO_INIZIALI.pdf`, `SS_ORE_RESIDUE_OF_INIZIALI.pdf`)
  sono stati scaricati ma non estratti.
- Due codici non sono nell'anagrafe 2026/27: CEAA046009, CEIC8A2009.
- Le convocazioni dirette delle scuole (MAD, interpelli) non passano dall'UST e non sono qui.

## Rifare le tabelle

```
python3 script/estrai_bollettini.py            # pdf/ → lavoro/nomine.csv
python3 script/estrai_report_disponibilita.py CE lavoro/report.csv pdf/*isponibilit*.pdf
python3 script/estrai_disponibilita_ata.py
python3 script/costruisci_tabelle.py
```
