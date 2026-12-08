# Zásady ochrany osobních údajů

**Kumanda**: dálkový ovladač pro League of Legends v telefonu (desktopová aplikace, aplikace pro iOS/Android a webové rozhraní)

Datum účinnosti: **2026-12-07**

*Toto je překlad. Pokud se liší od [anglické verze](../privacy.html), platí anglická verze.*

## Shrnutí

Kumanda neshromažďuje, neprodává ani nesdílí žádné osobní údaje. Nejsou zde žádné účty, žádná analytika,
žádná reklama, žádné sledování a žádné cloudové servery Kumanda. Tvoje herní data zůstávají mezi tvým telefonem
a tvým vlastním počítačem v tvé místní síti.

## Jak Kumanda funguje

- **Desktopová aplikace** běží na tvém vlastním počítači. Komunikuje s klientem League of Legends, který
  běží na stejném počítači (přes místní API klienta na `127.0.0.1`), a poskytuje rozhraní Kumanda
  ve tvé místní síti.
- **Aplikace pro telefon** a **webové rozhraní** se k této desktopové aplikaci připojují přímo přes tvou místní
  síť (Wi-Fi). Nic neprochází přes servery provozované vývojářem.

## Údaje, které shromažďujeme

**Žádné.** Vývojář od Kumanda nedostává žádná data: žádná jména, žádná Riot ID, žádná data o zápasech,
žádné identifikátory zařízení, žádné statistiky používání a žádná hlášení o pádech.

## Údaje zpracovávané na tvých vlastních zařízeních

Aby Kumanda fungovala, zpracovává některá data lokálně. Tato data nikdy neopustí tvá zařízení ani tvou síť,
s výjimkou toho, co je popsáno níže v části „Push oznámení“:

- **Data klienta League** (lobby, výběr šampionů, přátelé, chat, informace o zápase) se čtou z
  klienta League na tvém počítači a zobrazují se na tvém telefonu. Aplikace pro telefon je neukládá nad rámec
  toho, co je potřeba k jejich zobrazení.
- **Přístupový klíč:** při párování se vytvoří náhodný přístupový klíč, který se uloží na tvém počítači (`.kumanda_key`)
  a v tvém telefonu, takže desktopovou aplikaci mohou ovládat jen tvá spárovaná zařízení.
- **Nastavení**, jako je jazyk, adresa počítače a předvolby autopilota, se ukládají lokálně
  v tvém telefonu nebo počítači.
- **Volitelné ladicí protokoly** (pokud existují) se zapisují jen do datové složky Kumanda na tvém počítači a
  nikdy se nikam nenahrávají.

## Internetová připojení desktopové aplikace

Desktopová aplikace posílá několik požadavků na veřejné servery. Žádný z nich neobsahuje tvé Riot ID, herní
data, přístupový klíč ani jiné osobní údaje; jako každý webový požadavek prozrazují tvou IP adresu
serveru, ke kterému se připojuješ:

- **Aktualizace:** zabalená aplikace při spuštění a každé 2 hodiny kontroluje na GitHubu (`api.github.com`), zda
  není k dispozici novější verze Kumanda, a stahuje ji z GitHubu. Spuštění ze zdrojového kódu nebo nastavení
  `KUMANDA_NO_UPDATE=1` tuto funkci vypne.
- **Názvy herních režimů:** oficiální překlady názvů herních režimů se pro jazyk tvého telefonu stahují z CommunityDragon
  (`raw.communitydragon.org`), veřejného zrcadla herních dat League of Legends.

Aplikace pro telefon a webové rozhraní se připojují jen k tvému vlastnímu počítači; písma jsou součástí aplikace a herní
obrázky pocházejí z tvého počítače. Jedinou výjimkou je ukázkový režim aplikace pro telefon, který načítá
obrázky šampionů a ikon z CommunityDragon.

## Oprávnění

- **Fotoaparát:** používá se jen ke skenování párovacího QR kódu zobrazeného desktopovou aplikací. Žádné fotky ani videa se
  nepořizují, neukládají ani neodesílají.
- **Místní síť:** používá se k nalezení desktopové aplikace Kumanda ve tvé vlastní síti a k připojení k ní.
- **Oznámení (volitelné):** používají se k upozornění, když se najde zápas nebo když jsi na řadě s výběrem
  nebo zákazem. Toto oprávnění můžeš kdykoli odmítnout nebo odvolat.

## Push oznámení (volitelné, iPhone)

Pokud na iPhonu zapneš oznámení, aplikace zaregistruje push token Apple u **tvé vlastní**
desktopové aplikace. Token se ukládá jen na tvém počítači (v datové složce Kumanda). Oznámení
se odesílají z tvého počítače přes službu Apple Push Notification service (APNs) pomocí klíče APNs, který
poskytneš **ty**. Vývojář nemá k tokenu ani k oznámením žádný přístup. Na Androidu
oznámení vytváří přímo aplikace; nepoužívá se žádná push služba. Dokud jsou oznámení
zapnutá, služba na pozadí udržuje otevřené připojení k tvému vlastnímu počítači, aby si aplikace mohla všimnout
zápasu nebo toho, že jsi na řadě; připojuje se jen k tvému počítači.

## Třetí strany

Kumanda neobsahuje žádné SDK třetích stran pro analytiku, reklamu ani sledování. Kumanda komunikuje
jen s klientem League na tvém počítači, s místním rozhraním Live Client Data API hry, s GitHubem a
CommunityDragon (viz výše „Internetová připojení“) a (jen pokud to nastavíš) se službou Apple APNs. Na tvé používání League of Legends se vztahují vlastní podmínky
a zásady ochrany osobních údajů společnosti Riot Games.

## Děti

Kumanda vědomě neshromažďuje žádná data od nikoho, včetně dětí.

## Změny

Pokud se tyto zásady změní, aktualizovaná verze bude zveřejněna na této adrese s novým datem
účinnosti.

## Kontakt

Dotazy nebo žádosti: založ issue na
<https://github.com/duhanayan/kumanda-server/issues>. Aktuální verze těchto zásad je na
<https://kumanda.site/privacy.html>.

*Kumanda není podporována společností Riot Games a nevyjadřuje názory ani stanoviska společnosti Riot Games ani
nikoho, kdo se oficiálně podílí na vytváření nebo správě vlastnictví Riot Games. Riot Games a všechna
související vlastnictví jsou ochranné známky nebo registrované ochranné známky společnosti Riot Games, Inc.*
