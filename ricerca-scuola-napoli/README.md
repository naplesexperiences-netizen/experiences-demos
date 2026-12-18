# Ricerca scuola Napoli — supplenze, nomine e personale

Dati aperti sulle supplenze del personale docente nella provincia di Napoli, estratti dai
bollettini ufficiali dell'Ambito Territoriale di Napoli (USR Campania) e collegati
all'anagrafe delle scuole del Ministero. Servono per il prototipo di piattaforma sui
trasferimenti dei precari e per articoli e analisi sulle carenze di personale.

**Tutte le tabelle sono anonime**: cognome, nome e data di nascita vengono scartati in
fase di estrazione. I PDF originali (che contengono i nomi) non sono nel repository:
si riscaricano con `script/scarica_pdf.py` nella cartella `pdf/`, esclusa da git.

Estrazione del 18 dicembre 2026.

## Cosa c'è

| File | Righe | Contenuto |
|---|---|---|
| `tabelle/nomine_bollettini_gps.csv` | 37.625 | Una riga per nomina da GAE/GPS/elenchi sostegno, 4 anni scolastici |
| `tabelle/nomine_continuita_sostegno.csv` | 9.195 | Conferme per continuità didattica sul sostegno (2025/26, 2026/27) |
| `tabelle/rettifiche_bollettini.csv` | 233 | Righe dei decreti di rettifica in formato tabellare (parziale) |
| `tabelle/ultimi_nominati_posto_intero.csv` | 295 | Punteggio e posizione dell'ultimo nominato per classe, bollettini 1–7 del 2026/27 |
| `tabelle/riepilogo_per_bollettino.csv` | 31 | Nomine, sostegno, spezzoni e tipo di contratto per bollettino |
| `tabelle/riepilogo_per_comune_anno.csv` | 328 | Lo stesso per comune e anno |
| `tabelle/riepilogo_per_classe_anno.csv` | 496 | Lo stesso per classe di concorso e anno |
| `tabelle/riepilogo_per_scuola_anno.csv` | 4.117 | Lo stesso per scuola (codice meccanografico) e anno |
| `tabelle/anagrafe_scuole_napoli_2021-2027.csv` | 2.926 | Anagrafe delle scuole statali della provincia, unione degli anni 2021/22–2026/27 (vince il più recente) |
| `tabelle/docenti_ruolo_eta_napoli_2024-25.csv` | 32 | Docenti di ruolo per grado, tipo di posto, fascia d'età e genere |
| `fonti_documenti.csv` | — | Ogni PDF usato, con data e URL originale |
| `mappa/` | — | Mappa interattiva (index.html + dati.json + confini comunali) |
| `script/` | — | Estrazione e costruzione delle tabelle, riproducibili |

### Copertura per anno

| Anno | Bollettini | Nomine | Sostegno |
|---|---|---|---|
| 2022/23 | 1–11 | 11.084 | 62% |
| 2023/24 | **assenti** | — | — |
| 2024/25 | 2–7 (manca il 1°, il più grande) | 4.290 | 39% (non confrontabile) |
| 2025/26 | 1–7 | 11.526 | 68% |
| 2026/27 | 1–7 | 10.725 | 71% |

I post del 2023/24 sul sito dell'Ambito esistono ma riportano solo il decreto, senza
l'elenco delle nomine. Il primo bollettino del 2024/25 non è stato trovato.

## Colonne principali di `nomine_bollettini_gps.csv`

- `anno_scolastico`, `documento`, `n_documento`, `data_documento`, `file_origine`: da quale bollettino viene la riga.
- `classe_cod` (es. `ADEE`, `A022`), `classe`: classe di concorso o tipo di posto.
- `tipo_grad`: `GPS`, `GAE` o `GUI` (elenchi aggiuntivi / sostegno, come indicati nel bollettino).
- `fascia`, `posizione`, `punteggio`: posizione in graduatoria della persona nominata (senza nome).
- `l104`, `riserva`, `ordine_nomina`, `elenco_agg`: presenti solo in alcuni formati.
- `cod_scuola`, `scuola`: codice meccanografico e nome come scritto nel bollettino.
- `contratto` (testo originale), `contratto_norm`: `AL 30/06`, `AL 31/08` o `SPEZZONE`; `ore` per gli spezzoni.
- `tipo_cattedra`, `tipo_posto`, `sostegno` (`SI` se classe AD** o posto di sostegno).
- `operazione`: nelle rettifiche l'operazione; nei bollettini 2022/23 la data di nomina.
- `comune`, `cod_catastale_comune`, `cod_istituto`, `grado_scuola`, `denominazione_ufficiale`: dall'anagrafe.
- `aggancio_anagrafe`: `codice` (codice trovato in anagrafe), `istituto` (codice di sezione di un
  istituto comprensivo, collegato all'istituto) o vuoto (0,5%, nessun collegamento).

## Metodo

1. Elenco dei documenti dall'API WordPress del sito dell'Ambito (post e libreria media).
2. I PDF sono esportazioni da Excel: `estrai_bollettino.py` riconosce le colonne
   dall'intestazione di ogni pagina e ricostruisce ogni riga attorno al codice scuola
   (`NA` + 8 caratteri). Cognome, nome e data di nascita vengono scartati.
3. Controllo: per ogni PDF il numero di righe estratte coincide (scarto < 1%) con il
   numero di codici scuola presenti nel testo.
4. `costruisci_tabelle.py` normalizza contratti e classi, collega l'anagrafe e scrive
   riepiloghi e dati della mappa.

Per rifare tutto:

```bash
python3 script/scarica_pdf.py pdf
python3 script/estrai_tutti.py pdf lavoro pdf/download.tsv
python3 script/estrai_ultimi_nominati.py pdf lavoro/ultimi_nominati.csv pdf/download.tsv
# costruisci_tabelle.py si aspetta in <lavoro>/ anche anag_na_storico.csv, doctit.csv
# e comuni_na_light.geojson (vedi fonti_documenti.csv)
```

## Limiti noti

- Circa lo 0,9% delle nomine non ha il codice della classe di concorso (celle spezzate
  tra due pagine); il 3% non ha il punteggio (alcuni bollettini 2022/23 non lo riportano).
- La colonna `scuola` è il testo del bollettino e può contenere frammenti delle colonne
  vicine: per analisi usare `cod_scuola` e `denominazione_ufficiale`.
- I bollettini riportano le nomine, **non i posti vacanti**: un posto rifiutato e
  riassegnato compare due volte in bollettini diversi. Le rettifiche non sono applicate
  alle tabelle delle nomine, sono in una tabella a parte.
- Mancano le supplenze conferite direttamente dalle scuole (graduatorie d'istituto,
  interpelli) e quasi tutte le supplenze ATA.

## Prossime fonti utili

- **Pensionamenti e posti liberi**: il dataset ministeriale dei docenti di ruolo per età
  (in `tabelle/`) mostra che a Napoli nel 2024/25 il 51% dei 48.646 docenti di ruolo
  aveva più di 54 anni. Il decreto regionale annuale di riparto delle immissioni in
  ruolo (in `fonti_documenti.csv`) elenca i posti liberi per provincia e classe.
- **Mobilità dei docenti di ruolo**: bollettini dei movimenti pubblicati ogni maggio
  sul sito dell'Ambito (già in forma anonima).
- **Posti disponibili per le supplenze**: pubblicati dall'Ambito prima del primo bollettino.
