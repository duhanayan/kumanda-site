# Informativa sulla privacy

**Kumanda**: telecomando per League of Legends sul telefono (app desktop, app iOS/Android e interfaccia web)

Data di entrata in vigore: **2026-12-07**

*Questa è una traduzione. In caso di differenze con la [versione inglese](../privacy.html), prevale la versione inglese.*

## Riepilogo

Kumanda non raccoglie, vende né condivide alcun dato personale. Non ci sono account, analisi,
pubblicità, tracciamento né server cloud di Kumanda. I tuoi dati di gioco restano tra il tuo telefono
e il tuo computer, sulla tua rete locale.

## Come funziona Kumanda

- L'**app desktop** viene eseguita sul tuo computer. Comunica con il client di League of Legends in esecuzione
  sullo stesso computer (tramite l'API locale del client su `127.0.0.1`) e rende disponibile l'interfaccia di Kumanda
  sulla tua rete locale.
- L'**app per telefono** e l'**interfaccia web** si collegano direttamente a quell'app desktop tramite la tua rete
  locale (Wi-Fi). Nulla passa attraverso server gestiti dallo sviluppatore.

## Dati che raccogliamo

**Nessuno.** Lo sviluppatore non riceve alcun dato da Kumanda: nessun nome, nessun Riot ID, nessun dato delle partite,
nessun identificativo del dispositivo, nessuna statistica di utilizzo e nessun rapporto sugli arresti anomali.

## Dati trattati sui tuoi dispositivi

Per funzionare, Kumanda gestisce alcuni dati in locale. Questi dati non lasciano mai i tuoi dispositivi o la tua rete,
salvo quanto descritto più avanti in "Notifiche push":

- I **dati del client di League** (lobby, selezione dei campioni, amici, chat, informazioni sulla partita) vengono letti dal
  client di League sul tuo computer e mostrati sul tuo telefono. L'app per telefono non li conserva oltre
  quanto necessario per visualizzarli.
- **Chiave di accesso:** l'abbinamento crea una chiave di accesso casuale che viene salvata sul tuo computer (`.kumanda_key`)
  e sul tuo telefono, così solo i tuoi dispositivi abbinati possono controllare l'app desktop.
- Le **impostazioni**, come la lingua, l'indirizzo del computer e i preset del pilota automatico, vengono salvate in locale
  sul tuo telefono o computer.
- I **log di debug facoltativi** (se presenti) vengono scritti solo nella cartella dati di Kumanda sul tuo computer e
  non vengono mai caricati.

## Connessioni Internet effettuate dall'app desktop

L'app desktop invia alcune richieste a server pubblici. Nessuna di esse contiene il tuo Riot ID, i dati di gioco,
la chiave di accesso o altri dati personali; come qualsiasi richiesta web, rivelano il tuo indirizzo IP al
server a cui ti colleghi:

- **Aggiornamenti:** l'app pacchettizzata controlla su GitHub (`api.github.com`) se è disponibile una versione più recente di Kumanda all'avvio
  e ogni 2 ore, e la scarica da GitHub. Eseguendo l'app dal codice sorgente o impostando
  `KUMANDA_NO_UPDATE=1` questa funzione viene disattivata.
- **Nomi delle modalità di gioco:** le traduzioni ufficiali dei nomi delle modalità di gioco vengono scaricate da CommunityDragon
  (`raw.communitydragon.org`), un mirror pubblico dei dati di gioco di League of Legends, nella lingua del tuo
  telefono.

L'app per telefono e l'interfaccia web si collegano solo al tuo computer; i caratteri sono inclusi nell'app e le immagini
del gioco provengono dal tuo computer. L'unica eccezione è la modalità demo dell'app per telefono, che carica
le immagini dei campioni e delle icone da CommunityDragon.

## Autorizzazioni

- **Fotocamera:** usata solo per scansionare il codice QR di abbinamento mostrato dall'app desktop. Nessuna foto o video viene
  scattato, salvato o inviato.
- **Rete locale:** usata per trovare l'app desktop di Kumanda sulla tua rete e collegarsi a essa.
- **Notifiche (facoltative):** usate per avvisarti quando viene trovata una partita o quando tocca a te
  scegliere o bannare. Puoi negare o revocare questa autorizzazione in qualsiasi momento.

## Notifiche push (facoltative, iPhone)

Se attivi le notifiche su iPhone, l'app registra un token push Apple presso la **tua**
app desktop. Il token viene salvato solo sul tuo computer (nella cartella dati di Kumanda). Le notifiche
vengono inviate dal tuo computer tramite Apple Push Notification service (APNs), usando una chiave APNs che
fornisci **tu**. Lo sviluppatore non ha accesso al token né alle notifiche. Su Android,
le notifiche vengono generate dall'app stessa; non viene usato alcun servizio push. Mentre le notifiche sono
attive, un servizio in background mantiene aperta la connessione al tuo computer, così l'app può accorgersi di una
partita o del tuo turno; si collega solo al tuo computer.

## Terze parti

Kumanda non include SDK di terze parti per analisi, pubblicità o tracciamento. Kumanda comunica
solo con il client di League sul tuo computer, la Live Client Data API locale del gioco, GitHub e
CommunityDragon (vedi "Connessioni Internet" sopra) e (solo se lo configuri) Apple APNs. Il tuo utilizzo di League of Legends è regolato dai termini
e dall'informativa sulla privacy di Riot Games.

## Minori

Kumanda non raccoglie consapevolmente dati da nessuno, inclusi i minori.

## Modifiche

Se questa informativa cambia, la versione aggiornata verrà pubblicata a questo indirizzo con una nuova data di entrata
in vigore.

## Contatti

Domande o richieste: apri una issue su
<https://github.com/duhanayan/kumanda-server/issues>. La versione attuale di questa informativa si trova su
<https://kumanda.site/privacy.html>.

*Kumanda non è approvato da Riot Games e non riflette le opinioni o i punti di vista di Riot Games o di
chiunque sia ufficialmente coinvolto nella produzione o nella gestione delle proprietà di Riot Games. Riot Games e
tutte le proprietà associate sono marchi o marchi registrati di Riot Games, Inc.*
