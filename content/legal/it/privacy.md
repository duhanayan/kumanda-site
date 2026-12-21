# Informativa sulla privacy

**League Remote**: telecomando per League of Legends sul telefono (app desktop e app iOS/Android)

Data di entrata in vigore: **2026-12-19**

*Questa è una traduzione. In caso di differenze con la [versione inglese](../privacy.html), prevale la versione inglese.*

## Riepilogo

League Remote non vende né condivide dati personali. Non ci sono account né pubblicità. I tuoi dati di gioco
restano tra il tuo telefono e il tuo computer, sulla tua rete locale. Le notifiche facoltative su iPhone passano
da un piccolo relay che non conserva nulla (vedi "Notifiche push" più avanti), le app inviano rapporti di
diagnostica e l'app per telefono invia statistiche di utilizzo anonime tramite Google Analytics for Firebase.
Nessuno dei due contiene Riot ID, chat, amici o altri dati personali, ed entrambi si possono disattivare in
qualsiasi momento (vedi "Rapporti di diagnostica" e "Statistiche di utilizzo" più avanti).

## Come funziona League Remote

- L'**app desktop** viene eseguita sul tuo computer. Comunica con il client di League of Legends in esecuzione
  sullo stesso computer (tramite l'API locale del client su `127.0.0.1`) e rende disponibile l'interfaccia di League Remote
  sulla tua rete locale.
- L'**app per telefono** si collega direttamente a quell'app desktop tramite la tua rete
  locale (Wi-Fi). Nulla passa attraverso server gestiti dallo sviluppatore, tranne le notifiche facoltative su
  iPhone (vedi "Notifiche push" più avanti).

## Dati che raccogliamo

**Solo rapporti di diagnostica e statistiche di utilizzo anonime.** Lo sviluppatore non raccoglie nomi, Riot ID,
storico delle partite, amici o chat. Entrambi sono descritti più avanti in "Rapporti di diagnostica" e
"Statistiche di utilizzo". Il relay delle notifiche descritto più avanti si limita a inoltrare i messaggi ad
Apple e non conserva nulla.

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

L'app per telefono si collega solo al tuo computer; i caratteri sono inclusi nell'app e le immagini
del gioco provengono dal tuo computer. L'unica eccezione è la modalità demo dell'app per telefono, che carica
le immagini dei campioni e delle icone da CommunityDragon.

## Rapporti di diagnostica

Per trovare e correggere errori e rallentamenti, l'app per telefono e l'app desktop inviano rapporti di
diagnostica al server dei rapporti dello sviluppatore (`reports.leagueremote.com`). Cloudflare lo ospita in
qualità di fornitore di servizi e può trattare i dati al di fuori del tuo Paese.

- **Cosa viene inviato:** rapporti sugli errori (il tipo di errore, il punto del codice dell'app in cui si è
  verificato, la schermata in cui ti trovavi e le ultime righe di log dell'app) e riepiloghi delle prestazioni
  (fluidità delle schermate, batteria e temperatura, velocità, uso della memoria), insieme alla versione
  dell'app, al sistema operativo, al modello del dispositivo e a un ID di installazione casuale che non è
  collegato a te né al tuo account Riot.
- **Cosa non viene mai inviato:** Riot ID, nomi dei giocatori, amici, chat, dettagli delle partite, la tua
  chiave di accesso, password o indirizzi e-mail. Il tuo indirizzo IP non viene conservato.
- **Finalità e base giuridica:** mantenere le app funzionanti e veloci, il che costituisce il legittimo
  interesse dello sviluppatore (GDPR dell'UE, KVKK turca). I rapporti non vengono usati per pubblicità o
  profilazione e non vengono venduti né condivisi.
- **Per quanto tempo:** i rapporti vengono eliminati automaticamente dopo al massimo 180 giorni.
- **Come disattivarli:** c'è un interruttore per i rapporti sugli errori e uno per le statistiche sulle
  prestazioni, nell'app per telefono in **Profilo → Diagnostica** e nella finestra dell'app desktop in
  **Diagnostica**. Disattivando un interruttore, l'invio si interrompe subito.

## Statistiche di utilizzo (app per telefono)

Per capire quali funzioni vengono usate e dove l'app è difficile da usare, l'app per telefono invia statistiche
di utilizzo anonime a Google Analytics for Firebase (Google agisce in qualità di fornitore di servizi e può
trattare i dati al di fuori del tuo Paese).

- **Cosa viene inviato:** quali schermate e schede apri e per quanto tempo, quali pulsanti e comandi usi (ad
  esempio "Trova partita", "Conferma", "Abbina"), la modalità di gioco e gli ID dei campioni coinvolti, codici
  di errore, conteggi e durate, insieme alla versione dell'app, al sistema operativo, al modello del
  dispositivo, alla lingua, al Paese approssimativo (ricavato da Google dall'indirizzo IP, che Google non
  conserva) e a un ID di istanza dell'app casuale che non è collegato a te né al tuo account Riot.
- **Cosa non viene mai inviato:** Riot ID, nomi dei giocatori o degli amici, testo della chat, ID degli account,
  nome o indirizzo del computer, la tua chiave di accesso, password o indirizzi e-mail. L'ID pubblicitario non
  viene raccolto e i dati non vengono usati per pubblicità, tracciamento tra app o profilazione.
- **Finalità e base giuridica:** migliorare l'app, il che costituisce il legittimo interesse dello sviluppatore
  (GDPR dell'UE, KVKK turca).
- **Per quanto tempo:** Google conserva i dati degli eventi per 2 mesi.
- **Come disattivarle:** nell'app per telefono in **Profilo → Diagnostica → Condividi statistiche di utilizzo**.
  Disattivandolo, l'invio si interrompe subito. In modalità demo viene registrato solo l'avvio e la fine della
  modalità.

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

League Remote non include SDK per pubblicità o tracciamento tra app. L'app per telefono include Google Analytics
for Firebase per le statistiche di utilizzo anonime (vedi "Statistiche di utilizzo" sopra). Oltre che con il
client di League sul tuo computer e con la Live Client Data API locale del gioco, comunica con GitHub e
CommunityDragon (vedi "Connessioni Internet" sopra), con il server dei rapporti dello sviluppatore (ospitato su
Cloudflare), con Google Analytics for Firebase e, se attivi le notifiche su iPhone, con il relay push di League
Remote (ospitato su Cloudflare Workers) e Apple APNs. Il tuo utilizzo di League of Legends è regolato dai
termini e dall'informativa sulla privacy di Riot Games.

## Minori

League Remote non è rivolto ai minori e non raccoglie consapevolmente dati personali da loro.

## Modifiche

Se questa informativa cambia, la versione aggiornata verrà pubblicata a questo indirizzo con una nuova data di entrata
in vigore.

## Contatti

Domande o richieste: apri una issue su
<https://github.com/duhanayan/league-remote-desktop/issues>. La versione attuale di questa informativa si trova su
<https://leagueremote.com/privacy.html>.

*League Remote non è approvato da Riot Games e non riflette le opinioni o i punti di vista di Riot Games o di
chiunque sia ufficialmente coinvolto nella produzione o nella gestione delle proprietà di Riot Games. Riot Games e
tutte le proprietà associate sono marchi o marchi registrati di Riot Games, Inc.*
