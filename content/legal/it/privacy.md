# Informativa sulla privacy

**League Remote**: telecomando per League of Legends sul telefono (app desktop, app iOS/Android e interfaccia web)

Data di entrata in vigore: **2026-12-09**

*Questa è una traduzione. In caso di differenze con la [versione inglese](../privacy.html), prevale la versione inglese.*

## Riepilogo

League Remote non raccoglie, vende né condivide alcun dato personale. Non ci sono account, analisi,
pubblicità né tracciamento. I tuoi dati di gioco restano tra il tuo telefono e il tuo computer, sulla tua rete
locale. L'unica eccezione sono le notifiche facoltative su iPhone, che passano da un piccolo relay che non
conserva nulla (vedi "Notifiche push" più avanti).

## Come funziona League Remote

- L'**app desktop** viene eseguita sul tuo computer. Comunica con il client di League of Legends in esecuzione
  sullo stesso computer (tramite l'API locale del client su `127.0.0.1`) e rende disponibile l'interfaccia di League Remote
  sulla tua rete locale.
- L'**app per telefono** e l'**interfaccia web** si collegano direttamente a quell'app desktop tramite la tua rete
  locale (Wi-Fi). Nulla passa attraverso server gestiti dallo sviluppatore, tranne le notifiche facoltative su
  iPhone (vedi "Notifiche push" più avanti).

## Dati che raccogliamo

**Nessuno.** Lo sviluppatore non raccoglie né conserva alcun dato da League Remote: nessun nome, nessun Riot ID, nessuno
storico delle partite, nessun identificativo del dispositivo, nessuna statistica di utilizzo e nessun rapporto sugli
arresti anomali. Il relay delle notifiche descritto più avanti si limita a inoltrare i messaggi ad Apple e non conserva
nulla.

## Dati trattati sui tuoi dispositivi

Per funzionare, League Remote gestisce alcuni dati in locale. Questi dati non lasciano mai i tuoi dispositivi o la tua rete,
salvo quanto descritto più avanti in "Notifiche push":

- I **dati del client di League** (lobby, selezione dei campioni, amici, chat, informazioni sulla partita) vengono letti dal
  client di League sul tuo computer e mostrati sul tuo telefono. L'app per telefono non li conserva oltre
  quanto necessario per visualizzarli.
- **Chiave di accesso:** l'abbinamento crea una chiave di accesso casuale che viene salvata sul tuo computer (`.kumanda_key`)
  e sul tuo telefono, così solo i tuoi dispositivi abbinati possono controllare l'app desktop.
- Le **impostazioni**, come la lingua, l'indirizzo del computer e i preset del pilota automatico, vengono salvate in locale
  sul tuo telefono o computer.
- I **log di debug facoltativi** (se presenti) vengono scritti solo nella cartella dati di League Remote sul tuo computer e
  non vengono mai caricati.

## Connessioni Internet effettuate dall'app desktop

L'app desktop invia alcune richieste a server pubblici. Nessuna di esse contiene il tuo Riot ID, i dati di gioco,
la chiave di accesso o altri dati personali; come qualsiasi richiesta web, rivelano il tuo indirizzo IP al
server a cui ti colleghi:

- **Aggiornamenti:** l'app pacchettizzata controlla su GitHub (`api.github.com`) se è disponibile una versione più recente di League Remote all'avvio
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
- **Rete locale:** usata per trovare l'app desktop di League Remote sulla tua rete e collegarsi a essa.
- **Notifiche (facoltative):** usate per avvisarti quando viene trovata una partita o quando tocca a te
  scegliere o bannare. Puoi negare o revocare questa autorizzazione in qualsiasi momento.

## Notifiche push (facoltative, iPhone)

Se attivi le notifiche su iPhone, l'app registra i token push Apple presso la **tua**
app desktop. I token vengono salvati solo sul tuo computer (nella cartella dati di League Remote). Quando viene trovata una
partita, quando tocca a te o quando cambia l'attività in tempo reale nella schermata di blocco, il tuo computer invia una
breve richiesta al relay push di League Remote (`push.leagueremote.com`), che la inoltra ad Apple Push Notification service
(APNs). Apple richiede che la chiave di invio resti allo sviluppatore, ed è per questo che esiste il relay.

Ogni richiesta al relay contiene solo: il token push, l'evento (per esempio "partita trovata" o "tocca a te"), il nome
della coda, il nome del campione che hai scelto, la fase e il relativo timer, e l'indirizzo di rete locale del tuo
computer (così toccando la notifica si apre il computer giusto). Non contiene il tuo Riot ID, il nome evocatore, la
chat, gli amici o lo storico delle partite. I testi delle notifiche sono frasi fisse incluse nell'app.

Il relay è stateless: non salva né registra le richieste e non conserva nulla dopo aver passato la notifica ad Apple.
Funziona su Cloudflare Workers, la cui piattaforma può conservare log tecnici standard (come gli indirizzi IP) secondo la
propria informativa sulla privacy. Se configuri una tua chiave APNs sul computer, le notifiche vanno direttamente dal tuo
computer ad Apple e il relay non viene usato. Disattivare le notifiche nell'app o impostare `KUMANDA_PUSH_RELAY=off`
interrompe tutte le richieste al relay. Su Android,
le notifiche vengono generate dall'app stessa; non viene usato alcun servizio push. Mentre le notifiche sono
attive, un servizio in background mantiene aperta la connessione al tuo computer, così l'app può accorgersi di una
partita o del tuo turno; si collega solo al tuo computer.

## Terze parti

League Remote non include SDK di terze parti per analisi, pubblicità o tracciamento. League Remote comunica
solo con il client di League sul tuo computer, la Live Client Data API locale del gioco, GitHub e
CommunityDragon (vedi "Connessioni Internet" sopra) e, solo se attivi le notifiche su iPhone, con il relay push di
League Remote (ospitato su Cloudflare Workers) e Apple APNs. Il tuo utilizzo di League of Legends è regolato dai termini
e dall'informativa sulla privacy di Riot Games.

## Minori

League Remote non raccoglie consapevolmente dati da nessuno, inclusi i minori.

## Modifiche

Se questa informativa cambia, la versione aggiornata verrà pubblicata a questo indirizzo con una nuova data di entrata
in vigore.

## Contatti

Domande o richieste: apri una issue su
<https://github.com/duhanayan/kumanda-server/issues>. La versione attuale di questa informativa si trova su
<https://leagueremote.com/privacy.html>.

*League Remote non è approvato da Riot Games e non riflette le opinioni o i punti di vista di Riot Games o di
chiunque sia ufficialmente coinvolto nella produzione o nella gestione delle proprietà di Riot Games. Riot Games e
tutte le proprietà associate sono marchi o marchi registrati di Riot Games, Inc.*
