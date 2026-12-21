# Adatvédelmi irányelvek

**League Remote**: telefonos távirányító a League of Legendshez (asztali alkalmazás és iOS/Android alkalmazás)

Hatálybalépés dátuma: **2026-12-19**

*Ez egy fordítás. Ha eltér az [angol változattól](../privacy.html), az angol változat az irányadó.*

## Összefoglaló

A League Remote nem ad el és nem oszt meg személyes adatokat. Nincsenek fiókok, és nincs reklám. A
játékadataid a telefonod és a saját számítógéped között maradnak, a helyi hálózatodon. Az opcionális
iPhone-értesítések egy kis, semmit sem tároló továbbítószerveren haladnak át (lásd lent a
„Push-értesítések” részt), az alkalmazások diagnosztikai jelentéseket küldenek, a telefonos
alkalmazás pedig névtelen használati statisztikákat küld a Google Analytics for Firebase
segítségével. Egyik sem tartalmaz Riot ID-t, chatet, barátokat vagy más személyes adatot, és
mindkettő bármikor kikapcsolható (lásd lent a „Diagnosztikai jelentések” és a „Használati
statisztikák” részt).

## Hogyan működik a League Remote

- Az **asztali alkalmazás** a saját számítógépeden fut. Kommunikál az ugyanazon a számítógépen futó
  League of Legends klienssel (a kliens helyi API-ján keresztül, a `127.0.0.1` címen), és a helyi hálózatodon
  elérhetővé teszi a League Remote felületét.
- A **telefonos alkalmazás** közvetlenül ehhez az asztali alkalmazáshoz
  csatlakozik a helyi hálózatodon (Wi-Fi) keresztül. Az opcionális iPhone-értesítések kivételével
  semmi sem halad át a fejlesztő által üzemeltetett szervereken (lásd lent a „Push-értesítések”
  részt).

## Az általunk gyűjtött adatok

**Csak diagnosztikai jelentéseket és névtelen használati statisztikákat.** A fejlesztő nem gyűjt
neveket, Riot ID-ket, meccselőzményeket, barátokat vagy chatet. Mindkettőről lent, a „Diagnosztikai
jelentések” és a „Használati statisztikák” részben olvashatsz. Az alább leírt értesítési
továbbítószerver csak továbbítja az üzeneteket az Apple felé, és semmit sem őriz meg.

## A saját eszközeiden kezelt adatok

A működéshez a League Remote bizonyos adatokat helyben kezel. Ezek az adatok soha nem hagyják el az eszközeidet vagy a hálózatodat,
kivéve az alábbi „Push-értesítések” részben leírt eseteket:

- A **League kliens adatai** (lobby, hősválasztás, barátok, chat, meccsinformációk) a számítógépeden
  futó League kliensből kerülnek beolvasásra, és a telefonodon jelennek meg. A telefonos alkalmazás nem tárolja őket azon túl,
  ami a megjelenítésükhöz szükséges.
- **Hozzáférési kulcs:** a párosítás egy véletlenszerű hozzáférési kulcsot hoz létre, amely a számítógépeden (`.kumanda_key`)
  és a telefonodon tárolódik, így csak a párosított eszközeid irányíthatják az asztali alkalmazást.
- A **beállítások**, például a nyelv, a számítógép címe és az autopilot-előbeállítások, helyben tárolódnak
  a telefonodon vagy a számítógépeden.
- Az **opcionális hibakeresési naplók** (ha vannak) csak a számítógéped League Remote-adatmappájába íródnak, és
  soha nem kerülnek feltöltésre.

## Az asztali alkalmazás internetkapcsolatai

Az asztali alkalmazás néhány kérést küld nyilvános szerverekre. Egyik sem tartalmazza a Riot ID-det, a
játékadataidat, a hozzáférési kulcsodat vagy más személyes adatot; mint minden webes kérés, felfedik az IP-címedet
annak a szervernek, amelyhez csatlakozol:

- **Frissítések:** a csomagolt alkalmazás induláskor és 2 óránként ellenőrzi a GitHubon (`api.github.com`), hogy van-e újabb League Remote
  kiadás, és azt a GitHubról tölti le. Ha forráskódból futtatod, vagy beállítod a
  `KUMANDA_NO_UPDATE=1` értéket, ez kikapcsol.
- **Játékmódok nevei:** a játékmódok neveinek hivatalos fordításai a CommunityDragonról
  (`raw.communitydragon.org`), a League of Legends játékadatainak nyilvános tükréről töltődnek le, a telefonod
  nyelvén.

A telefonos alkalmazás csak a saját számítógépedhez csatlakozik; a betűtípusok be vannak építve, a játékbeli
képek pedig a számítógépedről származnak. Az egyetlen kivétel a telefonos alkalmazás demó módja, amely
a hősök és ikonok képeit a CommunityDragonról tölti be.

## Diagnosztikai jelentések

A hibák és a lassú részek megtalálásához és kijavításához a telefonos alkalmazás és az asztali
alkalmazás diagnosztikai jelentéseket küld a fejlesztő jelentésszerverére
(`reports.leagueremote.com`). A szervert a Cloudflare üzemelteti szolgáltatóként, és az adatokat az
országodon kívül is kezelheti.

- **Mit küld el:** hibajelentéseket (a hiba fajtáját, azt, hogy az alkalmazás kódjában hol történt,
  azt, hogy melyik képernyőn voltál, és az alkalmazás legutóbbi naplósorait) és
  teljesítmény-összefoglalókat (mennyire gördülékenyen futnak a képernyők, akkumulátor és melegedés,
  sebesség, memóriahasználat), az alkalmazás verziójával, az operációs rendszerrel, az eszköz
  típusával és egy véletlenszerű telepítési azonosítóval együtt, amely nem kapcsolódik hozzád vagy a
  Riot-fiókodhoz.
- **Mit nem küld el soha:** Riot ID-ket, játékosneveket, barátokat, chatet, meccsrészleteket, a
  hozzáférési kulcsodat, jelszavakat vagy e-mail-címeket. Az IP-címed nem kerül tárolásra.
- **Cél és jogalap:** az alkalmazások működőképességének és gyorsaságának fenntartása, ami a
  fejlesztő jogos érdeke (uniós GDPR, török KVKK). A jelentések nem szolgálnak reklám- vagy
  profilalkotási célt, és nem kerülnek eladásra vagy megosztásra.
- **Mennyi ideig:** a jelentések legfeljebb 180 nap után automatikusan törlődnek.
- **Kikapcsolás:** egy kapcsoló tartozik a hibajelentésekhez és egy a teljesítménystatisztikákhoz, a
  telefonos alkalmazásban a **Profil → Diagnosztika** alatt, az asztali alkalmazás ablakában pedig a
  **Diagnosztika** alatt. Egy kapcsoló kikapcsolása azonnal leállítja a küldést.

## Használati statisztikák (telefonos alkalmazás)

Hogy látható legyen, mely funkciókat használják és hol nehéz használni az alkalmazást, a telefonos
alkalmazás névtelen használati statisztikákat küld a Google Analytics for Firebase szolgáltatásnak
(a Google szolgáltatóként jár el, és az adatokat az országodon kívül is kezelheti).

- **Mit küld el:** mely képernyőket és lapokat nyitod meg és mennyi ideig, mely gombokat és
  parancsokat használod (például „Meccs keresése”, „Rögzítés”, „Párosítás”), az érintett játékmódot
  és bajnokazonosítókat, hibakódokat, darabszámokat és időtartamokat, az alkalmazás verziójával, az
  operációs rendszerrel, az eszköz típusával, a nyelvvel, a hozzávetőleges országgal (ezt a Google
  az IP-címből állapítja meg, amelyet nem tárol) és egy véletlenszerű alkalmazáspéldány-azonosítóval
  együtt, amely nem kapcsolódik hozzád vagy a Riot-fiókodhoz.
- **Mit nem küld el soha:** Riot ID-ket, játékos- vagy barátneveket, chatszövegeket,
  fiókazonosítókat, a számítógép nevét vagy címét, a hozzáférési kulcsodat, jelszavakat vagy
  e-mail-címeket. A hirdetési azonosító nem kerül gyűjtésre, és az adatok nem szolgálnak reklám-,
  alkalmazásokon átívelő követési vagy profilalkotási célt.
- **Cél és jogalap:** az alkalmazás fejlesztése, ami a fejlesztő jogos érdeke (uniós GDPR, török
  KVKK).
- **Mennyi ideig:** a Google 2 hónapig őrzi meg az eseményadatokat.
- **Kikapcsolás:** a telefonos alkalmazásban a **Profil → Diagnosztika → Használati statisztikák
  megosztása** alatt. A kikapcsolás azonnal leállítja a küldést. Demó módban csak a mód indítása és
  befejezése kerül rögzítésre.

## Engedélyek

- **Kamera:** csak az asztali alkalmazás által megjelenített párosító QR-kód beolvasására szolgál. Nem készül, nem tárolódik
  és nem kerül elküldésre semmilyen fénykép vagy videó.
- **Helyi hálózat:** a League Remote asztali alkalmazás megtalálására és az ahhoz való csatlakozásra szolgál a saját hálózatodon.
- **Értesítések (opcionális):** arra szolgálnak, hogy figyelmeztessenek, ha meccs található, vagy ha te következel
  a választásban vagy a tiltásban. Ezt bármikor megtagadhatod vagy visszavonhatod.

## Push-értesítések (opcionális, iPhone)

Ha iPhone-on engedélyezed az értesítéseket, az alkalmazás Apple push-tokeneket regisztrál a
**saját** asztali alkalmazásodnál. A tokenek csak a számítógépeden tárolódnak (a League Remote
adatmappájában). Amikor meccset talál a rendszer, amikor te következel, vagy amikor megváltozik a
zárolási képernyőn lévő élő tevékenység, a számítógéped egy rövid kérést küld a League Remote
push-továbbítószerverének (`push.leagueremote.com`), amely továbbítja azt az Apple Push Notification
service (APNs) szolgáltatásnak. Az Apple előírja, hogy a küldéshez használt kulcs a fejlesztőnél
maradjon, ezért van szükség a továbbítószerverre.

Minden kérés csak ezeket tartalmazza: a push-tokent, az eseményt (például „megvan a meccs” vagy „te
következel”), a várólista nevét, az általad választott bajnok nevét, a fázist és annak időzítőjét,
valamint a számítógéped helyi hálózati címét (hogy az értesítésre koppintva a megfelelő számítógép
nyíljon meg). Nem tartalmazza a Riot ID-det, az idézőnevedet, a csevegést, a barátaidat vagy a
meccselőzményeidet. Az értesítések szövegei az alkalmazásba épített, rögzített kifejezések.

A továbbítószerver állapotmentes: nem tárolja és nem naplózza a kéréseket, és semmit sem őriz meg,
miután továbbította az értesítést az Apple-nek. A Cloudflare Workers platformon fut, amely a saját
adatvédelmi irányelvei szerint szokásos technikai naplókat (például IP-címeket) őrizhet meg. Ha
saját APNs-kulcsot állítasz be a számítógépeden, az értesítések közvetlenül a számítógépedről mennek
az Apple-höz, és a továbbítószerver nincs használatban. Az értesítések kikapcsolása az alkalmazásban
vagy a `KUMANDA_PUSH_RELAY=off` beállítása minden továbbítószerver felé irányuló kérést leállít.
Androidon az értesítéseket maga az alkalmazás hozza létre; semmilyen push-szolgáltatás nincs
használatban. Amíg az értesítések be vannak kapcsolva, egy háttérszolgáltatás nyitva tartja a
kapcsolatot a saját számítógépeddel, hogy az alkalmazás észrevegye a meccset vagy azt, hogy te
következel; csak a számítógépedhez csatlakozik.

## Harmadik felek

A League Remote nem tartalmaz reklám- vagy alkalmazásokon átívelő követő SDK-kat. A telefonos
alkalmazás a névtelen használati statisztikákhoz a Google Analytics for Firebase szolgáltatást
tartalmazza (lásd fent a „Használati statisztikák” részt). A számítógépeden futó League kliensen és
a játék helyi Live Client Data API-ján kívül a GitHubbal és a CommunityDragonnal (lásd fent az
„Internetkapcsolatok” részt), a fejlesztő jelentésszerverével (a Cloudflare üzemelteti), a Google
Analytics for Firebase szolgáltatással és, ha bekapcsolod az iPhone-értesítéseket, a League Remote
push-továbbítószerverével (a Cloudflare Workers platformon) és az Apple APNs szolgáltatással
kommunikál. A League of Legends használatára a Riot Games saját felhasználási feltételei és
adatvédelmi irányelvei vonatkoznak.

## Gyermekek

A League Remote nem gyermekeknek szól, és tudatosan nem gyűjt tőlük személyes adatokat.

## Változások

Ha ezek az irányelvek megváltoznak, a frissített változat ezen a címen jelenik meg, új hatálybalépési
dátummal.

## Kapcsolat

Kérdések vagy kérések: nyiss egy issue-t itt:
<https://github.com/duhanayan/league-remote-desktop/issues>. Ezen irányelvek aktuális változata itt található:
<https://leagueremote.com/privacy.html>.

*A League Remote-ot a Riot Games nem támogatja, és nem tükrözi a Riot Games vagy a Riot Games tulajdonainak
létrehozásában vagy kezelésében hivatalosan részt vevő bármely személy nézeteit vagy véleményét. A Riot Games és minden
kapcsolódó tulajdon a Riot Games, Inc. védjegye vagy bejegyzett védjegye.*
