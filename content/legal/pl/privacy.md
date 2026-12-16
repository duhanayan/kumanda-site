# Polityka prywatności

**League Remote**: pilot do League of Legends na telefonie (aplikacja na komputer, aplikacja na iOS/Android i interfejs webowy)

Data wejścia w życie: **2026-12-09**

*To jest tłumaczenie. Jeśli różni się od [wersji angielskiej](../privacy.html), obowiązuje wersja angielska.*

## Podsumowanie

League Remote nie zbiera, nie sprzedaje ani nie udostępnia żadnych danych osobowych. Nie ma kont,
analityki, reklam ani śledzenia. Dane z twojej gry pozostają między twoim telefonem a twoim własnym
komputerem w twojej sieci lokalnej. Jedynym wyjątkiem są opcjonalne powiadomienia na iPhonie, które
przechodzą przez mały przekaźnik niczego nieprzechowujący (zob. „Powiadomienia push” poniżej).

## Jak działa League Remote

- **Aplikacja na komputer** działa na twoim własnym komputerze. Komunikuje się z klientem League of Legends
  uruchomionym na tym samym komputerze (przez lokalne API klienta pod adresem `127.0.0.1`) i udostępnia interfejs
  League Remote w twojej sieci lokalnej.
- **Aplikacja na telefon** i **interfejs webowy** łączą się bezpośrednio z tą aplikacją na komputer
  przez twoją sieć lokalną (Wi-Fi). Nic nie przechodzi przez serwery prowadzone przez dewelopera, z
  wyjątkiem opcjonalnych powiadomień na iPhonie (zob. „Powiadomienia push” poniżej).

## Dane, które zbieramy

**Żadne.** Deweloper nie zbiera ani nie przechowuje żadnych danych z aplikacji League Remote: żadnych imion, Riot
ID, historii meczów, identyfikatorów urządzeń, statystyk użytkowania ani raportów o awariach.
Opisany poniżej przekaźnik powiadomień jedynie przekazuje wiadomości do Apple i niczego nie
zachowuje.

## Dane przetwarzane na twoich własnych urządzeniach

Aby działać, League Remote przetwarza niektóre dane lokalnie. Te dane nigdy nie opuszczają twoich urządzeń ani sieci,
z wyjątkiem sytuacji opisanych poniżej w sekcji „Powiadomienia push”:

- **Dane klienta League** (poczekalnia, wybór bohaterów, znajomi, czat, informacje o meczach) są odczytywane z
  klienta League na twoim komputerze i wyświetlane na telefonie. Aplikacja na telefon nie przechowuje ich dłużej, niż
  jest to potrzebne do ich wyświetlenia.
- **Klucz dostępu:** parowanie tworzy losowy klucz dostępu, który jest przechowywany na twoim komputerze (`.kumanda_key`)
  i na telefonie, dzięki czemu tylko twoje sparowane urządzenia mogą sterować aplikacją na komputer.
- **Ustawienia**, takie jak język, adres komputera i ustawienia autopilota, są przechowywane lokalnie
  na telefonie lub komputerze.
- **Opcjonalne logi debugowania** (jeśli istnieją) są zapisywane tylko w folderze danych League Remote na twoim komputerze i
  nigdy nie są wysyłane.

## Połączenia z internetem nawiązywane przez aplikację na komputer

Aplikacja na komputer wysyła kilka zapytań do publicznych serwerów. Żadne z nich nie zawiera twojego Riot ID, danych z
gry, klucza dostępu ani innych danych osobowych; jak każde zapytanie w sieci, ujawniają one twój adres IP
serwerowi, z którym się łączysz:

- **Aktualizacje:** spakowana aplikacja sprawdza na GitHubie (`api.github.com`), czy jest nowsza wersja League Remote, przy uruchomieniu
  i co 2 godziny, a następnie pobiera ją z GitHuba. Uruchamianie z kodu źródłowego lub ustawienie
  `KUMANDA_NO_UPDATE=1` wyłącza tę funkcję.
- **Nazwy trybów gry:** oficjalne tłumaczenia nazw trybów gry są pobierane z CommunityDragon
  (`raw.communitydragon.org`), publicznego mirrora danych gry League of Legends, w języku twojego
  telefonu.

Aplikacja na telefon i interfejs webowy łączą się tylko z twoim własnym komputerem; czcionki są dołączone, a obrazy
z gry pochodzą z twojego komputera. Jedynym wyjątkiem jest tryb demo aplikacji na telefon, który wczytuje
obrazy bohaterów i ikon z CommunityDragon.

## Uprawnienia

- **Aparat:** używany tylko do zeskanowania kodu QR do parowania wyświetlanego przez aplikację na komputer. Żadne zdjęcia ani filmy
  nie są robione, przechowywane ani wysyłane.
- **Sieć lokalna:** używana do znalezienia aplikacji League Remote na komputer w twojej własnej sieci i połączenia się z nią.
- **Powiadomienia (opcjonalne):** używane, aby powiadomić cię, gdy zostanie znaleziony mecz albo gdy przyjdzie twoja kolej
  na wybór lub bana. Możesz w każdej chwili odmówić tego uprawnienia lub je cofnąć.

## Powiadomienia push (opcjonalne, iPhone)

Jeśli włączysz powiadomienia na iPhonie, aplikacja rejestruje tokeny push Apple w **twojej własnej**
aplikacji na komputer. Tokeny są przechowywane tylko na twoim komputerze (w folderze danych
League Remote). Gdy mecz zostanie znaleziony, gdy nadejdzie twoja kolej lub gdy zmieni się aktywność na
żywo na ekranie blokady, twój komputer wysyła krótkie żądanie do przekaźnika push League Remote
(`push.leagueremote.com`), który przekazuje je do usługi Apple Push Notification (APNs). Apple wymaga,
aby klucz do wysyłania pozostawał u dewelopera, i właśnie dlatego istnieje przekaźnik.

Każde żądanie do przekaźnika zawiera tylko: token push, zdarzenie (na przykład „mecz znaleziony” lub
„twoja kolej”), nazwę kolejki, nazwę wybranego przez ciebie bohatera, fazę i jej licznik czasu oraz
adres twojego komputera w sieci lokalnej (aby dotknięcie powiadomienia otwierało właściwy komputer).
Nie zawiera twojego Riot ID, nazwy przywoływacza, czatu, znajomych ani historii meczów. Teksty
powiadomień to stałe frazy wbudowane w aplikację.

Przekaźnik jest bezstanowy: nie przechowuje ani nie rejestruje żądań i niczego nie zachowuje po
przekazaniu powiadomienia do Apple. Działa na Cloudflare Workers, którego platforma może przechowywać
standardowe logi techniczne (takie jak adresy IP) zgodnie z własną polityką prywatności. Jeśli
skonfigurujesz własny klucz APNs na swoim komputerze, powiadomienia trafiają bezpośrednio z twojego
komputera do Apple, a przekaźnik nie jest używany. Wyłączenie powiadomień w aplikacji lub ustawienie
`KUMANDA_PUSH_RELAY=off` zatrzymuje wszystkie żądania do przekaźnika. Na Androidzie powiadomienia są
generowane przez samą aplikację; nie jest używana żadna usługa push. Gdy powiadomienia są włączone,
usługa działająca w tle utrzymuje otwarte połączenie z twoim własnym komputerem, aby aplikacja mogła
zauważyć mecz lub twoją kolej; łączy się tylko z twoim komputerem.

## Podmioty trzecie

League Remote nie zawiera zewnętrznych SDK do analityki, reklam ani śledzenia. League Remote komunikuje się
tylko z klientem League na twoim komputerze, lokalnym Live Client Data API gry, GitHubem i
CommunityDragon (zob. „Połączenia z internetem” powyżej) oraz, tylko jeśli włączysz powiadomienia na
iPhonie, z przekaźnikiem push League Remote (hostowanym na Cloudflare Workers) i z Apple APNs. Korzystanie z
League of Legends podlega własnym warunkom i polityce prywatności Riot Games.

## Dzieci

League Remote nie zbiera świadomie żadnych danych od nikogo, w tym od dzieci.

## Zmiany

Jeśli ta polityka się zmieni, zaktualizowana wersja zostanie opublikowana pod tym adresem z nową datą wejścia
w życie.

## Kontakt

Pytania lub prośby: otwórz zgłoszenie (issue) pod adresem
<https://github.com/duhanayan/kumanda-server/issues>. Aktualna wersja tej polityki znajduje się pod adresem
<https://leagueremote.com/privacy.html>.

*Aplikacja League Remote nie jest wspierana przez Riot Games i nie odzwierciedla poglądów ani opinii Riot Games ani
nikogo oficjalnie zaangażowanego w tworzenie lub zarządzanie własnościami Riot Games. Riot Games i wszystkie
powiązane własności są znakami towarowymi lub zastrzeżonymi znakami towarowymi Riot Games, Inc.*
