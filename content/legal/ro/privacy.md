# Politica de confidențialitate

**League Remote**: telecomandă pe telefon pentru League of Legends (aplicație desktop, aplicație iOS/Android și interfață web)

Data intrării în vigoare: **2026-12-09**

*Aceasta este o traducere. Dacă diferă de [versiunea în engleză](../privacy.html), se aplică versiunea în engleză.*

## Rezumat

League Remote nu colectează, nu vinde și nu partajează date personale. Nu există conturi, analize,
publicitate sau urmărire. Datele tale de joc rămân între telefonul tău și propriul tău computer, în
rețeaua ta locală. Singura excepție sunt notificările opționale pe iPhone, care trec printr-un mic
releu ce nu stochează nimic (vezi „Notificări push” mai jos).

## Cum funcționează League Remote

- **Aplicația desktop** rulează pe propriul tău computer. Comunică cu clientul League of Legends care
  rulează pe același computer (prin API-ul local al clientului, la `127.0.0.1`) și oferă interfața
  League Remote în rețeaua ta locală.
- **Aplicația pentru telefon** și **interfața web** se conectează direct la acea aplicație desktop
  prin rețeaua ta locală (Wi-Fi). Nimic nu trece prin servere operate de dezvoltator, cu excepția
  notificărilor opționale pe iPhone (vezi „Notificări push” mai jos).

## Datele pe care le colectăm

**Niciunele.** Dezvoltatorul nu colectează și nu stochează nicio dată de la League Remote: niciun nume,
niciun Riot ID, niciun istoric de meciuri, niciun identificator de dispozitiv, nicio statistică de
utilizare și niciun raport de eroare. Releul de notificări descris mai jos doar transmite mesajele
mai departe către Apple și nu păstrează nimic.

## Date prelucrate pe propriile tale dispozitive

Pentru a funcționa, League Remote gestionează local anumite date. Aceste date nu părăsesc niciodată dispozitivele sau rețeaua ta,
cu excepția celor descrise mai jos la „Notificări push”:

- **Datele clientului League** (lobby, selecția campionilor, prieteni, chat, informații despre meciuri) sunt citite din
  clientul League de pe computerul tău și afișate pe telefon. Aplicația pentru telefon nu le stochează mai mult decât
  este necesar pentru a le afișa.
- **Cheia de acces:** asocierea creează o cheie de acces aleatorie, stocată pe computerul tău (`.kumanda_key`)
  și pe telefon, astfel încât doar dispozitivele tale asociate să poată controla aplicația desktop.
- **Setările**, precum limba, adresa computerului și presetările pilotului automat, sunt stocate local
  pe telefon sau pe computer.
- **Jurnalele de depanare opționale** (dacă există) sunt scrise doar în folderul de date League Remote de pe computerul tău și
  nu sunt încărcate niciodată.

## Conexiuni la internet făcute de aplicația desktop

Aplicația desktop face câteva cereri către servere publice. Niciuna nu conține Riot ID-ul tău, date de
joc, cheia de acces sau alte date personale; ca orice cerere web, acestea dezvăluie adresa ta IP
serverului la care te conectezi:

- **Actualizări:** aplicația împachetată verifică pe GitHub (`api.github.com`) dacă există o versiune mai nouă de League Remote la pornire
  și la fiecare 2 ore și o descarcă de pe GitHub. Rularea din codul sursă sau setarea
  `KUMANDA_NO_UPDATE=1` dezactivează acest lucru.
- **Numele modurilor de joc:** traducerile oficiale ale numelor modurilor de joc sunt descărcate de pe CommunityDragon
  (`raw.communitydragon.org`), o oglindă publică a datelor jocului League of Legends, în limba
  telefonului tău.

Aplicația pentru telefon și interfața web se conectează doar la propriul tău computer; fonturile sunt incluse, iar imaginile
din joc provin de pe computerul tău. Singura excepție este modul demo al aplicației pentru telefon, care încarcă
imagini cu campioni și pictograme de pe CommunityDragon.

## Permisiuni

- **Cameră:** folosită doar pentru a scana codul QR de asociere afișat de aplicația desktop. Nu se fac, nu se
  stochează și nu se trimit fotografii sau videoclipuri.
- **Rețea locală:** folosită pentru a găsi aplicația desktop League Remote în propria ta rețea și a te conecta la ea.
- **Notificări (opțional):** folosite pentru a te anunța când este găsit un meci sau când este rândul tău să
  alegi sau să interzici. Poți refuza sau revoca această permisiune oricând.

## Notificări push (opțional, iPhone)

Dacă activezi notificările pe iPhone, aplicația înregistrează tokenuri push Apple în **propria ta**
aplicație desktop. Tokenurile sunt stocate doar pe computerul tău (în folderul de date League Remote).
Când se găsește un meci, când îți vine rândul sau când se schimbă Activitatea live de pe ecranul de
blocare, computerul tău trimite o cerere scurtă către releul push League Remote (`push.leagueremote.com`),
care o redirecționează către serviciul Apple Push Notification (APNs). Apple cere ca cheia de
trimitere să rămână la dezvoltator, de aceea există releul.

Fiecare cerere către releu conține doar: tokenul push, evenimentul (de exemplu „meci găsit” sau „e
rândul tău”), numele cozii, numele campionului ales de tine, faza și cronometrul ei, precum și
adresa computerului tău în rețeaua locală (ca atingerea notificării să deschidă computerul
potrivit). Nu conține Riot ID-ul tău, numele de invocator, chatul, prietenii sau istoricul
meciurilor. Textele notificărilor sunt fraze fixe incluse în aplicație.

Releul nu păstrează nicio stare: nu stochează și nu înregistrează cererile și nu păstrează nimic
după ce transmite notificarea către Apple. Rulează pe Cloudflare Workers, a cărui platformă poate păstra
jurnale tehnice standard (cum ar fi adrese IP) conform propriei politici de confidențialitate. Dacă
îți configurezi propria cheie APNs pe computer, notificările merg direct de pe computerul tău la
Apple și releul nu este folosit. Dezactivarea notificărilor în aplicație sau setarea
`KUMANDA_PUSH_RELAY=off` oprește toate cererile către releu. Pe Android, notificările sunt generate
de aplicația însăși; nu se folosește niciun serviciu push. Cât timp notificările sunt activate, un
serviciu în fundal menține deschisă conexiunea cu propriul tău computer, pentru ca aplicația să
poată observa un meci sau rândul tău; se conectează doar la computerul tău.

## Terți

League Remote nu include SDK-uri terțe de analiză, publicitate sau urmărire. League Remote comunică doar cu
clientul League de pe computerul tău, cu Live Client Data API-ul local al jocului, cu GitHub și cu
CommunityDragon (vezi „Conexiuni la internet” mai sus) și, doar dacă activezi notificările pe
iPhone, cu releul push League Remote (găzduit pe Cloudflare Workers) și cu Apple APNs. Utilizarea League of
Legends este guvernată de termenii și politica de confidențialitate proprii ale Riot Games.

## Copii

League Remote nu colectează în mod intenționat date de la nimeni, inclusiv de la copii.

## Modificări

Dacă această politică se schimbă, versiunea actualizată va fi publicată la această adresă, cu o nouă dată de intrare
în vigoare.

## Contact

Întrebări sau solicitări: deschide un issue la
<https://github.com/duhanayan/kumanda-server/issues>. Versiunea actuală a acestei politici se află la
<https://leagueremote.com/privacy.html>.

*League Remote nu este susținut de Riot Games și nu reflectă punctele de vedere sau opiniile Riot Games ori ale
oricui este implicat oficial în producerea sau administrarea proprietăților Riot Games. Riot Games și toate
proprietățile asociate sunt mărci comerciale sau mărci înregistrate ale Riot Games, Inc.*
