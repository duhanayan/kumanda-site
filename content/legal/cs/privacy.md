# Zásady ochrany osobních údajů

**League Remote**: dálkový ovladač pro League of Legends v telefonu (desktopová aplikace a aplikace pro iOS/Android)

Datum účinnosti: **2026-12-19**

*Toto je překlad. Pokud se liší od [anglické verze](../privacy.html), platí anglická verze.*

## Shrnutí

League Remote neprodává ani nesdílí osobní údaje. Nejsou zde žádné účty ani žádná reklama. Tvoje
herní data zůstávají mezi tvým telefonem a tvým vlastním počítačem v tvé místní síti. Volitelná
oznámení na iPhonu procházejí malým předávacím serverem, jenž nic neukládá (viz níže „Push
oznámení“), aplikace odesílají diagnostická hlášení a aplikace pro telefon odesílá anonymní
statistiky používání prostřednictvím Google Analytics for Firebase. Ani jedno neobsahuje Riot ID,
chat, přátele ani jiné osobní údaje a obojí lze kdykoli vypnout (viz níže „Diagnostická hlášení“ a
„Statistiky používání“).

## Jak League Remote funguje

- **Desktopová aplikace** běží na tvém vlastním počítači. Komunikuje s klientem League of Legends, který
  běží na stejném počítači (přes místní API klienta na `127.0.0.1`), a poskytuje rozhraní League Remote
  ve tvé místní síti.
- **Aplikace pro telefon** se k této desktopové aplikaci připojuje přímo přes
  tvou místní síť (Wi-Fi). Nic neprochází přes servery provozované vývojářem, s výjimkou volitelných
  oznámení na iPhonu (viz níže „Push oznámení“).

## Údaje, které shromažďujeme

**Jen diagnostická hlášení a anonymní statistiky používání.** Vývojář neshromažďuje jména, Riot ID,
historii zápasů, přátele ani chat. Obojí je popsáno níže v částech „Diagnostická hlášení“ a
„Statistiky používání“. Předávací server oznámení popsaný níže jen předává zprávy společnosti Apple
a nic si neponechává.

## Údaje zpracovávané na tvých vlastních zařízeních

Aby aplikace League Remote fungovala, zpracovává některá data lokálně. Tato data nikdy neopustí tvá zařízení ani tvou síť,
s výjimkou toho, co je popsáno níže v části „Push oznámení“:

- **Data klienta League** (lobby, výběr šampionů, přátelé, chat, informace o zápase) se čtou z
  klienta League na tvém počítači a zobrazují se na tvém telefonu. Aplikace pro telefon je neukládá nad rámec
  toho, co je potřeba k jejich zobrazení.
- **Přístupový klíč:** při párování se vytvoří náhodný přístupový klíč, který se uloží na tvém počítači (`.kumanda_key`)
  a v tvém telefonu, takže desktopovou aplikaci mohou ovládat jen tvá spárovaná zařízení.
- **Nastavení**, jako je jazyk, adresa počítače a předvolby autopilota, se ukládají lokálně
  v tvém telefonu nebo počítači.
- **Volitelné ladicí protokoly** (pokud existují) se zapisují jen do datové složky League Remote na tvém počítači a
  nikdy se nikam nenahrávají.

## Internetová připojení desktopové aplikace

Desktopová aplikace posílá několik požadavků na veřejné servery. Žádný z nich neobsahuje tvé Riot ID, herní
data, přístupový klíč ani jiné osobní údaje; jako každý webový požadavek prozrazují tvou IP adresu
serveru, ke kterému se připojuješ:

- **Aktualizace:** zabalená aplikace při spuštění a každé 2 hodiny kontroluje na GitHubu (`api.github.com`), zda
  není k dispozici novější verze League Remote, a stahuje ji z GitHubu. Spuštění ze zdrojového kódu nebo nastavení
  `KUMANDA_NO_UPDATE=1` tuto funkci vypne.
- **Názvy herních režimů:** oficiální překlady názvů herních režimů se pro jazyk tvého telefonu stahují z CommunityDragon
  (`raw.communitydragon.org`), veřejného zrcadla herních dat League of Legends.

Aplikace pro telefon se připojuje jen k tvému vlastnímu počítači; písma jsou součástí aplikace a herní
obrázky pocházejí z tvého počítače. Jedinou výjimkou je ukázkový režim aplikace pro telefon, který načítá
obrázky šampionů a ikon z CommunityDragon.

## Diagnostická hlášení

Aby bylo možné najít a opravit chyby a pomalá místa, odesílají aplikace pro telefon a desktopová
aplikace diagnostická hlášení na vývojářův server pro hlášení (`reports.leagueremote.com`). Hostuje
ho společnost Cloudflare jako poskytovatel služeb a může data zpracovávat mimo tvou zemi.

- **Co se odesílá:** hlášení o chybách (druh chyby, místo v kódu aplikace, kde k ní došlo, právě
  otevřená obrazovka a poslední řádky protokolu aplikace) a souhrny výkonu (jak plynule obrazovky
  běží, baterie a zahřívání, rychlost, využití paměti), spolu s verzí aplikace, operačním systémem,
  modelem zařízení a náhodným ID instalace, které není spojeno s tebou ani s tvým účtem Riot.
- **Co se nikdy neodesílá:** Riot ID, jména hráčů, přátelé, chat, podrobnosti o zápasech, tvůj
  přístupový klíč, hesla ani e-mailové adresy. Tvoje IP adresa se neukládá.
- **Účel a právní základ:** udržovat aplikace funkční a rychlé, což je oprávněný zájem vývojáře
  (GDPR v EU, turecký KVKK). Hlášení se nepoužívají k reklamě ani profilování a neprodávají se ani
  nesdílejí.
- **Jak dlouho:** hlášení se automaticky mažou nejpozději po 180 dnech.
- **Vypnutí:** existuje jeden přepínač pro hlášení o chybách a jeden pro statistiky výkonu, v
  aplikaci pro telefon v části **Profil → Diagnostika** a v okně desktopové aplikace v části
  **Diagnostika**. Vypnutím přepínače se odesílání okamžitě zastaví.

## Statistiky používání (aplikace pro telefon)

Aby bylo vidět, které funkce se používají a kde je aplikace obtížně ovladatelná, odesílá aplikace
pro telefon anonymní statistiky používání do Google Analytics for Firebase (Google vystupuje jako
poskytovatel služeb a může data zpracovávat mimo tvou zemi).

- **Co se odesílá:** které obrazovky a karty otevíráš a na jak dlouho, která tlačítka a příkazy
  používáš (například „najít zápas“, „potvrdit“, „spárovat“), příslušný herní režim a ID šampionů,
  chybové kódy, počty a doby trvání, spolu s verzí aplikace, operačním systémem, modelem zařízení,
  jazykem, přibližnou zemí (Google ji odvozuje z IP adresy, kterou neukládá) a náhodným ID instance
  aplikace, které není spojeno s tebou ani s tvým účtem Riot.
- **Co se nikdy neodesílá:** Riot ID, jména hráčů ani přátel, text chatu, ID účtů, název ani adresa
  počítače, tvůj přístupový klíč, hesla ani e-mailové adresy. Reklamní ID se neshromažďuje a data se
  nepoužívají k reklamě, sledování napříč aplikacemi ani profilování.
- **Účel a právní základ:** zlepšování aplikace, což je oprávněný zájem vývojáře (GDPR v EU, turecký
  KVKK).
- **Jak dlouho:** Google uchovává data o událostech 2 měsíce.
- **Vypnutí:** v aplikaci pro telefon v části **Profil → Diagnostika → Sdílet statistiky
  používání**. Vypnutím se odesílání okamžitě zastaví. V ukázkovém režimu se zaznamená jen jeho
  spuštění a ukončení.

## Oprávnění

- **Fotoaparát:** používá se jen ke skenování párovacího QR kódu zobrazeného desktopovou aplikací. Žádné fotky ani videa se
  nepořizují, neukládají ani neodesílají.
- **Místní síť:** používá se k nalezení desktopové aplikace League Remote ve tvé vlastní síti a k připojení k ní.
- **Oznámení (volitelné):** používají se k upozornění, když se najde zápas nebo když jsi na řadě s výběrem
  nebo zákazem. Toto oprávnění můžeš kdykoli odmítnout nebo odvolat.

## Push oznámení (volitelné, iPhone)

Pokud na iPhonu zapneš oznámení, aplikace zaregistruje push tokeny Apple u **tvé vlastní**
desktopové aplikace. Tokeny se ukládají jen na tvém počítači (v datové složce League Remote). Když se
najde zápas, když jsi na řadě nebo když se změní živá aktivita na zamčené obrazovce, tvůj počítač
pošle krátký požadavek na push předávací server League Remote (`push.leagueremote.com`), který ho přepošle
službě Apple Push Notification service (APNs). Apple vyžaduje, aby odesílací klíč zůstal u vývojáře,
a proto předávací server existuje.

Každý požadavek na předávací server obsahuje jen: push token, událost (například „zápas nalezen“
nebo „jsi na řadě“), název fronty, jméno vybraného šampiona, fázi a její časovač a adresu tvého
počítače v místní síti (aby klepnutí na oznámení otevřelo správný počítač). Neobsahuje tvé Riot ID,
jméno vyvolávače, chat, přátele ani historii zápasů. Texty oznámení jsou pevné fráze zabudované v
aplikaci.

Předávací server je bezstavový: požadavky neukládá ani nezaznamenává a po předání oznámení
společnosti Apple si nic neponechává. Běží na platformě Cloudflare Workers, která může podle svých
vlastních zásad ochrany osobních údajů uchovávat standardní technické logy (například IP adresy).
Pokud si na počítači nastavíš vlastní klíč APNs, oznámení jdou z tvého počítače přímo k Apple a
předávací server se nepoužívá. Vypnutí oznámení v aplikaci nebo nastavení `KUMANDA_PUSH_RELAY=off`
zastaví všechny požadavky na předávací server. Na Androidu oznámení vytváří přímo aplikace;
nepoužívá se žádná push služba. Dokud jsou oznámení zapnutá, služba na pozadí udržuje otevřené
připojení k tvému vlastnímu počítači, aby si aplikace mohla všimnout zápasu nebo toho, že jsi na
řadě; připojuje se jen k tvému počítači.

## Třetí strany

League Remote neobsahuje žádné SDK pro reklamu ani sledování napříč aplikacemi. Aplikace pro telefon
obsahuje Google Analytics for Firebase pro anonymní statistiky používání (viz výše „Statistiky
používání“). Kromě klienta League na tvém počítači a místního rozhraní Live Client Data API hry
komunikuje s GitHubem a CommunityDragon (viz výše „Internetová připojení“), s vývojářovým serverem
pro hlášení (hostovaným na Cloudflare), s Google Analytics for Firebase a, pokud zapneš oznámení na
iPhonu, s push předávacím serverem League Remote (hostovaným na Cloudflare Workers) a se službou
Apple APNs. Na tvé používání League of Legends se vztahují vlastní podmínky a zásady ochrany
osobních údajů společnosti Riot Games.

## Děti

Aplikace League Remote není určena dětem a vědomě od nich neshromažďuje osobní údaje.

## Změny

Pokud se tyto zásady změní, aktualizovaná verze bude zveřejněna na této adrese s novým datem
účinnosti.

## Kontakt

Dotazy nebo žádosti: založ issue na
<https://github.com/duhanayan/league-remote-desktop/issues>. Aktuální verze těchto zásad je na
<https://leagueremote.com/privacy.html>.

*Aplikace League Remote není podporována společností Riot Games a nevyjadřuje názory ani stanoviska společnosti Riot Games ani
nikoho, kdo se oficiálně podílí na vytváření nebo správě vlastnictví Riot Games. Riot Games a všechna
související vlastnictví jsou ochranné známky nebo registrované ochranné známky společnosti Riot Games, Inc.*
