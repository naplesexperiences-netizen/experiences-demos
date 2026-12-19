# Ricerca scuola — Campania (sito di ricerca)

`cerca/` è il sito "Dove si fanno supplenze in Campania": sostituisce `ricerca-scuola-napoli/cerca/`
e mette insieme le tabelle di `ricerca-scuola-napoli/`, `ricerca-scuola-salerno/` e `ricerca-scuola-caserta/`.

- **Docenti**: provincia, classe di concorso, anno, tipo di incarico (31/08, 30/06, spezzoni, conferme sostegno).
  Napoli dal 2022/23 (manca il 2023/24), Salerno e Caserta 2026/27.
- **ATA**: profilo (CS, AA, AT, altri) e procedura (turni di supplenza t.d., immissioni in ruolo, posti dopo la mobilità).
  Napoli ha solo i posti dopo la mobilità 2026.
- **Avellino e Benevento**: solo istituti e plessi dall'anagrafe MIM. I siti degli Ambiti Territoriali
  (atavellino.it, uspbenevento.it) bloccano lo scaricamento automatico. Non si è provato ad aggirare il blocco.
  Se i PDF vengono scaricati a mano, si possono estrarre con gli stessi script di Caserta.

## Rifare i dati

```
python3 script/comuni_geo.py <openpolis limits_R_15_municipalities.geojson> cerca/comuni.json
python3 script/cerca_dati.py <SCUANAGRAFESTAT20262720260901.csv>   # anagrafe MIM nazionale
```

`dati.json` non contiene nomi: solo codici scuola, classi, contratti, ore e posti.
