# Ricerca scuola — Molise (a.s. 2026/27) — parziale: solo Isernia

Nomine docenti dai bollettini SIDI dei due Ambiti Territoriali molisani (Campobasso e Isernia), con gli stessi
script di `ricerca-scuola-sicilia/`. Entrambi gli Ambiti pubblicano sul portale MIM
(`www.mim.gov.it/web/campobasso`, `www.mim.gov.it/web/isernia`); `www.istruzionemolise.it` è "in costruzione".

## Stato al 21/12/2026

| Ambito | Stato |
|---|---|
| Isernia | **parziale**: turni 3, 4, 5, 6, 9 e 10 (18/09 → 4/12), gli unici con il bollettino allegato alla notizia |
| Campobasso | **non incluso**: le notizie dei bollettini (I–IX e continuità) rimandano all'Albo on line, che mostra solo l'ultimo atto; le pagine filtrate dell'Albo rispondono "Access Denied" alle richieste da programma |

Per Isernia mancano i turni 1, 2, 7 e 8 e le conferme di continuità sul sostegno: anche questi sono solo
sull'Albo on line. Non si è provato ad aggirare il blocco.

## Privacy

Le colonne cognome, nome e data di nascita non vengono mai lette, i PDF non sono nel repo, il codice scuola
deve avere la sigla `IS` (o `CB`) e contenere una cifra.

## Tabelle (`tabelle/`)

| File | Righe | Cosa contiene |
|---|---:|---|
| `nomine_supplenze_docenti_2026-27.csv` | 42 | Isernia: nomine da GPS (38) e GAE (4) |
| `anagrafe_scuole_statali_molise_2026-27.csv` | 462 | Plessi statali di Campobasso e Isernia (anagrafe MIM 2026/27) |
| `riepilogo_istituti_2026-27.csv`, `riepilogo_comuni_2026-27.csv`, `riepilogo_classi_2026-27.csv` | | Totali |

`fonti_documenti.csv` elenca i 6 bollettini usati, con la notizia da cui vengono.

## Numeri chiave (Isernia, 6 turni)

- **42 nomine**: 24 al 30/06, 2 al 31/08, 16 spezzoni (174 ore); **31 su sostegno**, soprattutto primaria (ADEE 17).
- Il turno più grande è il 6° (30/10, 27 nomine).
- Comuni: Isernia 18, Venafro 7, Agnone 6, Colli a Volturno 4.

## Note sui file

I bollettini di Isernia hanno le intestazioni di colonna ruotate di 90°: pdfplumber le legge al contrario
("aloucs ecidoC"); l'estrattore ora riconosce anche le intestazioni rovesciate. Alcuni file si chiamano solo
"bollettino nomine": prima dell'estrazione sono stati rinominati con il turno della notizia (`file_usato`).

## Rifare le tabelle

```
python3 -I script/estrai_bollettini_sidi.py IS lavoro/is/nomine.csv lavoro/is/pdf/*
python3 -I script/costruisci_tabelle.py <SCUANAGRAFESTAT20262720260901.csv> lavoro/*/nomine.csv
```
