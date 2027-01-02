# Ricerca scuola — Sud (sito di ricerca)

`cerca/` è il sito "Posti disponibili per docenze in Italia" (prima "Dove si fanno supplenze al Sud" e "in Campania", cartella `ricerca-scuola-campania/`).
Le regioni si aggiungono una alla volta, da sud verso nord. Ogni regione ha la sua cartella di ricerca
con le tabelle, e il sito le mette insieme.

| Regione | Province con dati | Tabelle |
|---|---|---|
| Sicilia | PA CT ME AG TP SR RG CL EN (docenti) | `ricerca-scuola-sicilia/` |
| Calabria | in corso: il 21/12/2026 il sito degli AT (istruzione.calabria.it) non rispondeva | `ricerca-scuola-calabria/` |
| Basilicata | in corso: il 21/12/2026 i siti degli AT (istruzionepotenza.it, istruzionematera.it) non rispondevano | `ricerca-scuola-basilicata/` |
| Puglia | FG (docenti), TA (docenti, turni 6–13 senza l'11); BA BT BR LE solo anagrafe (21/12/2026: siti non raggiungibili) | `ricerca-scuola-puglia/` |
| Molise | IS (docenti, 6 turni su 10); CB solo anagrafe (bollettini solo sull'Albo on line MIM, non consultabile da programma) | `ricerca-scuola-molise/` |
| Abruzzo | CH, PE, AQ, TE (docenti; PE senza il turno 2, AQ senza i turni 4, 8, 9) | `ricerca-scuola-abruzzo/` |
| Marche | AP-FM e AN (docenti), PS solo 3 bollettini; MC solo anagrafe (sito non raggiungibile) | `ricerca-scuola-marche/` |
| Umbria | PG e TR (docenti; continuità solo TR) | `ricerca-scuola-umbria/` |
| Lazio | RM LT FR VT RI (docenti, conferme di continuità incluse) | `ricerca-scuola-lazio/` |
| Toscana | AR FI GR LI LU MS PI PT PO SI (docenti; Arezzo e Pisa parziali) | `ricerca-scuola-toscana/` |
| Emilia-Romagna | BO FE FO MO PR PC RA RE RN (docenti; Ravenna parziale) | `ricerca-scuola-emilia-romagna/` |
| Piemonte | TO CN AL AT NO VC BI VB (docenti; Verbano-Cusio-Ossola parziale) | `ricerca-scuola-piemonte/` |
| Liguria | GE IM SP SV (docenti; Genova parziale) | `ricerca-scuola-liguria/` |
| Veneto | VR TV PD BL RO (docenti); Venezia e Vicenza solo scuole | `ricerca-scuola-veneto/` |
| Lombardia | 12 province (docenti; Lodi e Monza parziali) | `ricerca-scuola-lombardia/` |
| Sardegna | CA SS NU OR (docenti; Cagliari parziale) | `ricerca-scuola-sardegna/` |
| Friuli-Venezia Giulia | solo scuole (sito USR non raggiungibile) | — |
| Campania | NA SA CE (docenti e ATA); AV BN solo anagrafe | `ricerca-scuola-napoli/`, `-salerno/`, `-caserta/` |

- **Docenti**: regione, provincia, classe di concorso, anno, tipo di incarico (31/08, 30/06, spezzoni, conferme sostegno).
  Napoli dal 2022/23 (manca il 2023/24); le altre province 2026/27.
- **ATA**: solo Campania. Profilo (CS, AA, AT, altri) e procedura (turni di supplenza t.d., immissioni in ruolo, posti dopo la mobilità).
  Napoli ha solo i posti dopo la mobilità 2026. Per la Sicilia i posti ATA non sono ancora nel sito.
- **Avellino e Benevento**: solo istituti e plessi dall'anagrafe MIM. I siti degli Ambiti Territoriali
  (atavellino.it, uspbenevento.it) bloccano lo scaricamento automatico. Non si è provato ad aggirare il blocco.
  Se i PDF vengono scaricati a mano, si possono estrarre con gli stessi script di Caserta.

## Mappa

`cerca/geo/<regione>.json` contiene i confini comunali di una regione (openpolis, coordinate arrotondate
a 3 decimali). Il sito carica il file solo quando si apre quella regione.

## Rifare i dati

```
python3 script/comuni_geo.py cerca/geo/campania.json <openpolis limits_R_15_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/sicilia.json  <openpolis limits_R_19_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/calabria.json <openpolis limits_R_18_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/basilicata.json <openpolis limits_R_17_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/molise.json <openpolis limits_R_14_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/abruzzo.json <openpolis limits_R_13_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/marche.json <openpolis limits_R_11_municipalities.geojson>
# poi in marche.json: prov PU -> PS e FM -> AP (sigle dei codici scuola: Fermo sta nell'Ambito di Ascoli)
python3 script/comuni_geo.py cerca/geo/umbria.json <openpolis limits_R_10_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/lazio.json <openpolis limits_R_12_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/toscana.json <openpolis limits_R_9_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/emilia-romagna.json <openpolis limits_R_8_municipalities.geojson>   # poi FC -> FO
python3 script/comuni_geo.py cerca/geo/piemonte.json <openpolis limits_R_1_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/liguria.json <openpolis limits_R_7_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/veneto.json <openpolis limits_R_5_municipalities.geojson>
python3 script/comuni_geo.py cerca/geo/puglia.json <openpolis limits_R_16_municipalities.geojson>
python3 -I script/cerca_dati.py <SCUANAGRAFESTAT20262720260901.csv>   # anagrafe MIM nazionale
```

Per aggiungere una regione: tabelle nella sua cartella `ricerca-scuola-<regione>/`, lettura in `cerca_dati.py`,
confini in `cerca/geo/`, voce nella lista `REG` di `cerca/index.html`.

`dati.json` non contiene nomi: solo codici scuola, classi, contratti, ore e posti.

## Posti ATA nelle altre regioni

`tabelle/posti_ata_altre_regioni_2026-27.csv`: posti per il personale ATA (collaboratori scolastici, assistenti
amministrativi e tecnici, cuochi, guardarobieri, infermieri, addetti alle aziende agrarie) in 73 province fuori
dalla Campania, dagli allegati pubblicati dagli Ambiti Territoriali tra agosto e dicembre 2026.

- Per ogni provincia, procedura (supplenze, immissioni in ruolo, dopo la mobilità) e profilo si usa il **primo**
  elenco pubblicato: i turni successivi ripropongono i posti non coperti e sommarli li conterebbe più volte.
- Se per una provincia e procedura c'è un elenco dei posti disponibili si usa quello; se no l'elenco delle nomine
  (un posto per riga).
- Il numero di posti è letto dalle colonne «al 31/08», «al 30/06» o «posti disponibili»; ore, spezzoni, part-time,
  posti totali e coperti non sono contati. Se un elenco non ha colonne riconoscibili, ogni riga vale un posto.
- Escluse schede di scelta delle sedi, prospetti d'organico, decreti e moduli. Si leggono solo codici scuola,
  profilo, scadenza e numero di posti: nessun nome.
- Padova pubblica gli elenchi per le immissioni in ruolo con il nome dell'istituto e il comune, senza codice:
  ogni riga è abbinata all'istituto dell'anagrafe con lo stesso comune e il nome più simile. Restano fuori 16 posti
  su 676 (centri per adulti indicati con il vecchio nome e istituti con nome ambiguo).
- Lombardia: Como, Cremona, Lodi e Sondrio, dagli articoli degli Ambiti Territoriali sul portale del Ministero.
  Lodi pubblica un prospetto con il solo nome dell'istituto: i 29 nomi sono abbinati all'anagrafe con una tabella
  controllata a mano. Per le immissioni in ruolo si conta l'organico di diritto dell'elenco del 19 agosto; per le
  supplenze anche i posti interi dell'organico di fatto dell'elenco del 26 agosto, senza le ore. Cremona solo
  supplenze (i posti per il ruolo non sono in un elenco leggibile).
  Bergamo: supplenze di assistenti amministrativi e collaboratori scolastici (elenco del 26 agosto, solo nomi: abbinati
  all'anagrafe, con le sigle sciolte e 16 nomi fissati a mano; restano fuori 6 posti di due istituti non trovati). Si
  contano i posti al 31/08 e al 30/06, senza le ore residue. L'elenco degli assistenti tecnici ha intestazioni ruotate
  e non è letto. Mantova: immissioni in ruolo (elenchi del 19 agosto per profilo). Milano: prospetto dei posti
  disponibili del 27 agosto; organico di diritto al 31/08, organico di fatto e adeguamento della circolare regionale
  al 30/06. Brescia, Lecco, Monza e Brianza, Varese e Pavia: gli allegati ATA di agosto sono stati tolti alla
  scadenza della pubblicazione all'albo (Pavia aveva anche il prospetto d'organico di giugno, escluso).
- Liguria: Genova (solo immissioni in ruolo: l'elenco per le supplenze 2026/27 non è pubblicato), La Spezia e
  Savona, dai siti degli Ambiti Territoriali. Savona scrive il codice scuola solo sulla prima riga di ogni gruppo:
  un lettore dedicato attribuisce le righe successive alla stessa scuola e conta solo la colonna dei posti (le righe
  con sole ore sono spezzoni). Imperia non ha elenchi ATA tra le pagine pubblicate.
- Sardegna: Cagliari (solo collaboratori scolastici per le supplenze: elenco dell'organico di diritto, al 31/08, e
  di fatto, al 30/06, pubblicati lo stesso giorno e contati insieme; per gli altri profili ci sono solo gli esiti
  delle nomine) e Oristano (solo immissioni in ruolo: per le supplenze la tabella al 31/08 non ha i codici scuola e
  quella al 30/06 è una scansione). Sassari e Nuoro non hanno elenchi ATA tra le notizie pubblicate.
- Sicilia: otto Ambiti su nove, dai siti `xx.usr.sicilia.it`, letti con un lettore delle tabelle dedicato. Ruolo:
  Agrigento, Messina, Ragusa, Siracusa, Trapani. Supplenze: Catania, Messina, Ragusa, Siracusa,
  Trapani, Caltanissetta ed Enna, con i posti al 31/08 (anche «ODD» e «S.A.») e al 30/06 («ODF», «S.T.»); spezzoni e
  part-time esclusi. Palermo pubblica solo gli esiti delle nomine, con i nomi, e non è nel sito; Catania, Caltanissetta
  ed Enna non pubblicano la tabella dei posti per il ruolo. Sei posti di Siracusa hanno codici che non esistono
  nell'anagrafe e sono esclusi.
- Puglia, Basilicata, Umbria, Toscana, Piemonte ed Emilia-Romagna (aggiunte a dicembre 2026), ognuna con un lettore
  controllato sulle somme delle colonne del file:
  - Bari: ruolo e supplenze (l'elenco del 12 agosto per il ruolo, non la rettifica del giorno dopo). I «posti in
    deroga» sono contati al 30/06. Gli elenchi di Bari non comprendono scuole della BAT.
  - Barletta-Andria-Trani (istruzionebat.it; gli elenchi sono allegati agli articoli e si trovano dalle API dei media):
    ruolo (13 agosto) e supplenze (prospetti del 24-25 agosto; per gli assistenti amministrativi il primo elenco, del 24,
    non le rettifiche del giorno dopo). Disponibilità al 31/08; organico di fatto e posti in deroga al 30/06; ore di
    part-time e mezzi posti («0,5») esclusi. Le intestazioni dell'elenco AA sono in verticale: centri delle colonne fissati.
  - Lecce (ustlecce.it; gli elenchi sono in zip dietro il pulsante pubblico «Download»): ruolo (13 agosto) e supplenze
    (24 agosto, colonne 30/06 e 31/08; ore di part-time escluse).
  - Taranto: ruolo e supplenze. Le intestazioni sono scritte in verticale e il PDF le restituisce rovesciate: la
    colonna si riconosce dalle cifre della data (8 = 31/08, 6 = 30/06).
  - Brindisi: ruolo e supplenze (al 31/08; posti in deroga al 30/06). Sette posti hanno codici assenti dall'anagrafe.
  - Matera: solo ruolo. L'elenco per le supplenze riporta le scelte dei nominati ed è escluso.
  - Terni: ruolo e supplenze. L'elenco delle supplenze ha una riga per posto e il nome dell'istituto: i nomi sono
    abbinati all'anagrafe con il comune; restano fuori 12 posti su 245 (centri per adulti e un nome ambiguo).
  - Massa-Carrara: supplenze, dal dettaglio dell'organico di fatto: si contano solo le righe «vacante» a posto
    intero (31 agosto o 30 giugno).
  - Arezzo: posti dopo i movimenti e le utilizzazioni al 16 agosto (DSGA esclusi).
  - Verbano-Cusio-Ossola: supplenze, una riga per posto (OD = 31/08, OF = 30/06) col nome dell'istituto; part-time
    e spezzoni esclusi; restano fuori 11 posti (quasi tutti di un centro per adulti che dipende da un'altra provincia).
  - Biella: supplenze dei collaboratori scolastici, per nome d'istituto: i 227 posti tornano col totale del file.
  - Bologna: solo ruolo (l'elenco per le supplenze di settembre è escluso perché contiene nomi).
- Molise: Campobasso e Isernia, supplenze, dagli articoli degli Ambiti sul portale del Ministero. Una riga per posto: si
  contano solo i posti interi (34 posti part-time esclusi), con la scadenza della colonna «data fine incarico».
  L'elenco di Isernia «disponibilità per il ruolo» è un prospetto d'organico e titolari ed è escluso.
- Mancano le regioni e province che non pubblicano elenchi ATA tra le fonti lette, o i cui siti non sono leggibili
  da qui: Brescia, Lecco, Monza e Brianza, Varese, Pavia, Imperia, Sassari, Nuoro, Palermo, Calabria,
  Teramo, Viterbo, Grosseto, Livorno, Macerata, Asti e il Friuli-Venezia Giulia. Gli elenchi della Calabria e
  del Friuli-Venezia Giulia sono solo sui siti degli Uffici scolastici regionali, che rifiutano le connessioni da qui.

## Posti docenti scoperti (stima, dicembre 2026)

`tabelle/posti_scoperti_docenti_2026-27.csv`: per ogni provincia l'ultimo elenco di disponibilità pubblicato
dall'Ambito Territoriale (una riga per scuola e classe di concorso), meno le nomine dei bollettini pubblicati da
quella data per la stessa scuola e classe (o per l'istituto di riferimento). Colonne: `posti_in_elenco`,
`nomine_dopo`, `scoperti_stimati`, `stato` («scoperto dopo il turno» oppure «esito del turno non letto», se dopo
l'elenco non c'è un bollettino letto), `url` del file.

Limiti: ogni riga dell'elenco vale un posto (una cattedra intera o uno spezzone); rettifiche, rinunce e
nomine da interpello non sono considerate; se elenco e bollettino hanno la stessa data le nomine vengono
comunque sottratte, quindi la stima tende al ribasso. Elenchi letti per 34 province; mancano, perché il file
non ha codici scuola leggibili o non era pubblicato: Torino (il file pubblicato riporta scuole di Brindisi),
Firenze, Cuneo, Biella, Potenza, Prato, Grosseto, Ancona, Macerata, Liguria, Lombardia, Sardegna tranne Oristano,
Sicilia, Calabria, Campania. In tutto 391 coppie scuola-classe in elenco, 121 posti stimati ancora scoperti.
