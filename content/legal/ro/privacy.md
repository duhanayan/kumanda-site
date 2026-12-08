# Politica de confidențialitate

**Kumanda**: telecomandă pe telefon pentru League of Legends (aplicație desktop, aplicație iOS/Android și interfață web)

Data intrării în vigoare: **2026-12-07**

*Aceasta este o traducere. Dacă diferă de [versiunea în engleză](../privacy.html), se aplică versiunea în engleză.*

## Rezumat

Kumanda nu colectează, nu vinde și nu partajează date personale. Nu există conturi, analize,
publicitate, urmărire sau servere cloud Kumanda. Datele tale de joc rămân între telefonul tău
și propriul tău computer, în rețeaua ta locală.

## Cum funcționează Kumanda

- **Aplicația desktop** rulează pe propriul tău computer. Comunică cu clientul League of Legends care
  rulează pe același computer (prin API-ul local al clientului, la `127.0.0.1`) și oferă interfața
  Kumanda în rețeaua ta locală.
- **Aplicația pentru telefon** și **interfața web** se conectează direct la acea aplicație desktop prin rețeaua ta
  locală (Wi-Fi). Nimic nu trece prin servere operate de dezvoltator.

## Datele pe care le colectăm

**Niciunele.** Dezvoltatorul nu primește nicio dată de la Kumanda: niciun nume, niciun Riot ID, nicio dată despre
meciuri, niciun identificator de dispozitiv, nicio statistică de utilizare și niciun raport de eroare.

## Date prelucrate pe propriile tale dispozitive

Pentru a funcționa, Kumanda gestionează local anumite date. Aceste date nu părăsesc niciodată dispozitivele sau rețeaua ta,
cu excepția celor descrise mai jos la „Notificări push”:

- **Datele clientului League** (lobby, selecția campionilor, prieteni, chat, informații despre meciuri) sunt citite din
  clientul League de pe computerul tău și afișate pe telefon. Aplicația pentru telefon nu le stochează mai mult decât
  este necesar pentru a le afișa.
- **Cheia de acces:** asocierea creează o cheie de acces aleatorie, stocată pe computerul tău (`.kumanda_key`)
  și pe telefon, astfel încât doar dispozitivele tale asociate să poată controla aplicația desktop.
- **Setările**, precum limba, adresa computerului și presetările pilotului automat, sunt stocate local
  pe telefon sau pe computer.
- **Jurnalele de depanare opționale** (dacă există) sunt scrise doar în folderul de date Kumanda de pe computerul tău și
  nu sunt încărcate niciodată.

## Conexiuni la internet făcute de aplicația desktop

Aplicația desktop face câteva cereri către servere publice. Niciuna nu conține Riot ID-ul tău, date de
joc, cheia de acces sau alte date personale; ca orice cerere web, acestea dezvăluie adresa ta IP
serverului la care te conectezi:

- **Actualizări:** aplicația împachetată verifică pe GitHub (`api.github.com`) dacă există o versiune mai nouă de Kumanda la pornire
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
- **Rețea locală:** folosită pentru a găsi aplicația desktop Kumanda în propria ta rețea și a te conecta la ea.
- **Notificări (opțional):** folosite pentru a te anunța când este găsit un meci sau când este rândul tău să
  alegi sau să interzici. Poți refuza sau revoca această permisiune oricând.

## Notificări push (opțional, iPhone)

Dacă activezi notificările pe iPhone, aplicația înregistrează un token push Apple în **propria ta**
aplicație desktop. Tokenul este stocat doar pe computerul tău (în folderul de date Kumanda). Notificările
sunt trimise de pe computerul tău prin serviciul Apple Push Notification (APNs), folosind o cheie APNs pe care
o furnizezi **tu**. Dezvoltatorul nu are acces la token sau la notificări. Pe Android,
notificările sunt generate de aplicația însăși; nu se folosește niciun serviciu push. Cât timp notificările sunt
activate, un serviciu în fundal menține deschisă conexiunea cu propriul tău computer, pentru ca aplicația să poată observa un
meci sau rândul tău; se conectează doar la computerul tău.

## Terți

Kumanda nu include SDK-uri terțe de analiză, publicitate sau urmărire. Kumanda comunică
doar cu clientul League de pe computerul tău, cu Live Client Data API-ul local al jocului, cu GitHub și
cu CommunityDragon (vezi „Conexiuni la internet” mai sus) și (doar dacă îl configurezi) cu Apple APNs. Utilizarea League of Legends este guvernată de termenii
și politica de confidențialitate proprii ale Riot Games.

## Copii

Kumanda nu colectează în mod intenționat date de la nimeni, inclusiv de la copii.

## Modificări

Dacă această politică se schimbă, versiunea actualizată va fi publicată la această adresă, cu o nouă dată de intrare
în vigoare.

## Contact

Întrebări sau solicitări: deschide un issue la
<https://github.com/duhanayan/kumanda-server/issues>. Versiunea actuală a acestei politici se află la
<https://kumanda.site/privacy.html>.

*Kumanda nu este susținut de Riot Games și nu reflectă punctele de vedere sau opiniile Riot Games ori ale
oricui este implicat oficial în producerea sau administrarea proprietăților Riot Games. Riot Games și toate
proprietățile asociate sunt mărci comerciale sau mărci înregistrate ale Riot Games, Inc.*
