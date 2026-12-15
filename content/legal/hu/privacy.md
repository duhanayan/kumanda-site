# Adatvédelmi irányelvek

**League Remote**: telefonos távirányító a League of Legendshez (asztali alkalmazás, iOS/Android alkalmazás és webes felület)

Hatálybalépés dátuma: **2026-12-09**

*Ez egy fordítás. Ha eltér az [angol változattól](../privacy.html), az angol változat az irányadó.*

## Összefoglaló

A League Remote nem gyűjt, nem ad el és nem oszt meg semmilyen személyes adatot. Nincsenek fiókok, nincs
analitika, nincs reklám és nincs követés. A játékadataid a telefonod és a saját számítógéped között
maradnak, a helyi hálózatodon. Az egyetlen kivételt az opcionális iPhone-értesítések jelentik,
amelyek egy kis, semmit sem tároló továbbítószerveren haladnak át (lásd lent a „Push-értesítések”
részt).

## Hogyan működik a League Remote

- Az **asztali alkalmazás** a saját számítógépeden fut. Kommunikál az ugyanazon a számítógépen futó
  League of Legends klienssel (a kliens helyi API-ján keresztül, a `127.0.0.1` címen), és a helyi hálózatodon
  elérhetővé teszi a League Remote felületét.
- A **telefonos alkalmazás** és a **webes felület** közvetlenül ehhez az asztali alkalmazáshoz
  csatlakozik a helyi hálózatodon (Wi-Fi) keresztül. Az opcionális iPhone-értesítések kivételével
  semmi sem halad át a fejlesztő által üzemeltetett szervereken (lásd lent a „Push-értesítések”
  részt).

## Az általunk gyűjtött adatok

**Semmi.** A fejlesztő semmilyen adatot nem gyűjt és nem tárol a League Remote-ból: sem neveket, sem Riot
ID-ket, sem meccselőzményeket, sem eszközazonosítókat, sem használati statisztikákat, sem
összeomlási jelentéseket. Az alább leírt értesítési továbbítószerver csak továbbítja az üzeneteket
az Apple felé, és semmit sem őriz meg.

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

A telefonos alkalmazás és a webes felület csak a saját számítógépedhez csatlakozik; a betűtípusok be vannak építve, a játékbeli
képek pedig a számítógépedről származnak. Az egyetlen kivétel a telefonos alkalmazás demó módja, amely
a hősök és ikonok képeit a CommunityDragonról tölti be.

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

A League Remote nem tartalmaz harmadik féltől származó analitikai, reklám- vagy követő SDK-kat. A League Remote
csak a számítógépeden futó League klienssel, a játék helyi Live Client Data API-jával, a GitHubbal
és a CommunityDragonnal (lásd fent az „Internetkapcsolatok” részt), valamint, csak ha bekapcsolod az
iPhone-értesítéseket, a League Remote push-továbbítószerverével (a Cloudflare Workers platformon) és az Apple
APNs szolgáltatással kommunikál. A League of Legends használatára a Riot Games saját felhasználási
feltételei és adatvédelmi irányelvei vonatkoznak.

## Gyermekek

A League Remote tudatosan senkitől sem gyűjt adatot, a gyermekeket is beleértve.

## Változások

Ha ezek az irányelvek megváltoznak, a frissített változat ezen a címen jelenik meg, új hatálybalépési
dátummal.

## Kapcsolat

Kérdések vagy kérések: nyiss egy issue-t itt:
<https://github.com/duhanayan/kumanda-server/issues>. Ezen irányelvek aktuális változata itt található:
<https://leagueremote.com/privacy.html>.

*A League Remote-ot a Riot Games nem támogatja, és nem tükrözi a Riot Games vagy a Riot Games tulajdonainak
létrehozásában vagy kezelésében hivatalosan részt vevő bármely személy nézeteit vagy véleményét. A Riot Games és minden
kapcsolódó tulajdon a Riot Games, Inc. védjegye vagy bejegyzett védjegye.*
