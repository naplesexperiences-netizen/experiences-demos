# Ricerca scuola Napoli — supplenze, nomine, mobilità e personale

Dati aperti sulle supplenze e sulla mobilità del personale scolastico nella provincia di Napoli, estratti dai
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
| `tabelle/mobilita_movimenti.csv` | 10.852 | Esiti della mobilità di maggio/giugno (docenti 2025/26 e 2026/27, ATA 2026/27): una riga per movimento o accantonamento |
| `tabelle/mobilita_flussi_comuni.csv` | 4.735 | Spostamenti da comune (o provincia) di titolarità a comune di destinazione |
| `tabelle/mobilita_saldo_comune.csv` | 583 | Per comune: entrate, uscite, saldo, movimenti interni, accantonamenti |
| `tabelle/mobilita_saldo_scuola.csv` | 2.676 | Lo stesso per scuola |
| `tabelle/mobilita_interprovinciale.csv` | 553 | Entrate a Napoli da altre province e uscite verso altre province |
| `tabelle/mobilita_eta.csv` | 389 | Movimenti per fascia d'età di 5 anni |
| `tabelle/mobilita_riepilogo_per_bollettino.csv` | 16 | Righe per bollettino e quanto è completa l'estrazione |
| `tabelle/sedi_disponibili_ata_post_mobilita_2026-27.csv` | 158 | Posti ATA ancora liberi dopo la mobilità 2026/27 (469 posti) |
| `fonti_documenti.csv` | — | Ogni PDF usato, con data e URL originale |
| `mappa/` | — | Mappa interattiva (index.html + dati.json + confini comunali): vista supplenze GPS e vista mobilità di ruolo (entrate, uscite, saldo per comune) |
| `cerca/` | — | Sito di ricerca: classe di concorso + anno + tipo di incarico (30/06, 31/08, spezzoni, conferme sostegno) → elenco delle scuole per comune e mappa. Dati da `script/cerca_dati.py` |
| `analisi/informatica_per_scuola.csv` | 147 | Test su informatica (A041, B016): supplenze per scuola 2022–2027 e docenti di ruolo arrivati con la mobilità 2026/27 |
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

## Mobilità del personale di ruolo (bollettini di maggio)

Ogni anno, tra fine maggio e giugno, l'Ambito pubblica gli esiti dei trasferimenti e dei
passaggi del personale di ruolo. Nonostante il titolo ("con protezione dei dati personali")
**i PDF contengono cognome, nome e data di nascita**: per questo non sono nel repository e le
tabelle tengono solo la fascia d'età di 5 anni.

| Anno | Docenti | ATA | Note |
|---|---|---|---|
| 2025/26 | primaria, I e II grado (movimenti + uscite) | — | infanzia: i due PDF sono scansioni senza testo, non letti |
| 2026/27 | infanzia, primaria, I e II grado (movimenti + uscite) | movimenti, uscite, sedi libere | I grado: il formato non ha la data di nascita, quindi niente fascia d'età |

Colonne di `mobilita_movimenti.csv`:

- `riga_tipo`: `movimento` (una persona) o `accantonamento` (posto tenuto da parte, senza persona).
- `movimento`: `TRASFERIMENTO` / `PASSAGGIO DI RUOLO` / `PASSAGGIO DI CATTEDRA` + `NEL COMUNE` /
  `PROVINCIALE` / `INTERPROVINCIALE`. `movimento_dedotto = SI` quando il testo non era leggibile e
  il tipo è stato ricavato da province e comuni (quasi tutti i movimenti ATA).
- `tipo_movimento` (a domanda, d'ufficio, condizionata), `precedenza`, `precedenza_testo`, `punteggio`.
- `dest_*` e `tit_*`: scuola, provincia, codice catastale e comune di destinazione e di titolarità
  precedente. Il comune viene dall'anagrafe del Ministero quando la scuola è napoletana.
- `classe_dest`, `classe_tit`, `ordine_tit`, `tipologia_prima`, `fascia_eta`.
- `controllo`: righe da verificare (sede non letta, riga vicina a un accantonamento).

Nelle tabelle di saldo una persona che cambia scuola nello stesso comune è un movimento
`interno`, non un'entrata più un'uscita. Le entrate da altre province contano nel saldo.

Primi risultati (da verificare prima di pubblicare):

- 2026/27: 4.448 movimenti di docenti e 1.737 di ATA. 1.052 docenti e 537 ATA arrivano da
  altre province; 320 docenti e 76 ATA vanno via. Chi rientra viene soprattutto da Roma,
  Milano, Latina, Firenze, Torino; chi esce va verso Caserta, Salerno e Avellino.
- Le isole perdono docenti: nel 2026/27 Forio −34, Anacapri −30, Ischia −20, Barano −18.
  Dopo la mobilità restano 469 posti ATA liberi, 133 dei quali sulle isole (Ischia, Capri, Procida).
- I comuni dell'area nord e vesuviana guadagnano: Giugliano +62, Castellammare +51,
  Frattamaggiore +46.

Per rifare l'estrazione della mobilità:

```bash
python3 script/mob_all.py pdf/mob lavoro/mobilita.csv lavoro/mobilita_url.tsv   # righe "data url"
python3 script/mob_uscita_semplice.py pdf/mob/<uscite I grado 2026>.pdf lavoro/uscite_ig.csv 2026-05-29
python3 script/mob_sedi_ata.py pdf/mob/SEDI-DISPONIBILI-POST-MOBILITA-1.pdf lavoro/sedi_ata.csv
python3 script/mobilita_tabelle.py lavoro/mobilita_unito.csv lavoro/sedi_ata.csv
python3 script/mobilita_mappa.py          # aggiunge la mobilità a mappa/dati.json
python3 script/analisi_informatica.py     # analisi/informatica_per_scuola.csv
```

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
- Mobilità: nel II grado 2025/26 manca la sede di titolarità in 214 movimenti su 1.382;
  nelle uscite della primaria 2025/26 in 23 su 115. Le descrizioni delle classi
  lette solo come codice vengono dai bollettini delle nomine GPS.
- Mancano le supplenze conferite direttamente dalle scuole (graduatorie d'istituto,
  interpelli) e quasi tutte le supplenze ATA.

## Prossime fonti utili

- **Pensionamenti e posti liberi**: il dataset ministeriale dei docenti di ruolo per età
  (in `tabelle/`) mostra che a Napoli nel 2024/25 il 51% dei 48.646 docenti di ruolo
  aveva più di 54 anni. Il decreto regionale annuale di riparto delle immissioni in
  ruolo (in `fonti_documenti.csv`) elenca i posti liberi per provincia e classe.
- **Mobilità**: mancano l'infanzia 2025/26 (scansioni: serve un OCR) e gli anni prima
  del 2025, non trovati sul sito dell'Ambito in questa ricerca.
- **Posti disponibili per le supplenze**: pubblicati dall'Ambito prima del primo bollettino.
