# Polityka prywatności

**Kumanda**: pilot do League of Legends na telefonie (aplikacja na komputer, aplikacja na iOS/Android i interfejs webowy)

Data wejścia w życie: **2026-12-07**

*To jest tłumaczenie. Jeśli różni się od [wersji angielskiej](../privacy.html), obowiązuje wersja angielska.*

## Podsumowanie

Kumanda nie zbiera, nie sprzedaje ani nie udostępnia żadnych danych osobowych. Nie ma kont, analityki,
reklam, śledzenia ani serwerów chmurowych Kumanda. Dane z twojej gry pozostają między twoim telefonem
a twoim własnym komputerem w twojej sieci lokalnej.

## Jak działa Kumanda

- **Aplikacja na komputer** działa na twoim własnym komputerze. Komunikuje się z klientem League of Legends
  uruchomionym na tym samym komputerze (przez lokalne API klienta pod adresem `127.0.0.1`) i udostępnia interfejs
  Kumanda w twojej sieci lokalnej.
- **Aplikacja na telefon** i **interfejs webowy** łączą się bezpośrednio z tą aplikacją na komputer przez twoją sieć
  lokalną (Wi-Fi). Nic nie przechodzi przez serwery prowadzone przez dewelopera.

## Dane, które zbieramy

**Żadne.** Deweloper nie otrzymuje od Kumanda żadnych danych: żadnych imion, Riot ID, danych o
meczach, identyfikatorów urządzeń, statystyk użytkowania ani raportów o awariach.

## Dane przetwarzane na twoich własnych urządzeniach

Aby działać, Kumanda przetwarza niektóre dane lokalnie. Te dane nigdy nie opuszczają twoich urządzeń ani sieci,
z wyjątkiem sytuacji opisanych poniżej w sekcji „Powiadomienia push”:

- **Dane klienta League** (poczekalnia, wybór bohaterów, znajomi, czat, informacje o meczach) są odczytywane z
  klienta League na twoim komputerze i wyświetlane na telefonie. Aplikacja na telefon nie przechowuje ich dłużej, niż
  jest to potrzebne do ich wyświetlenia.
- **Klucz dostępu:** parowanie tworzy losowy klucz dostępu, który jest przechowywany na twoim komputerze (`.kumanda_key`)
  i na telefonie, dzięki czemu tylko twoje sparowane urządzenia mogą sterować aplikacją na komputer.
- **Ustawienia**, takie jak język, adres komputera i ustawienia autopilota, są przechowywane lokalnie
  na telefonie lub komputerze.
- **Opcjonalne logi debugowania** (jeśli istnieją) są zapisywane tylko w folderze danych Kumanda na twoim komputerze i
  nigdy nie są wysyłane.

## Połączenia z internetem nawiązywane przez aplikację na komputer

Aplikacja na komputer wysyła kilka zapytań do publicznych serwerów. Żadne z nich nie zawiera twojego Riot ID, danych z
gry, klucza dostępu ani innych danych osobowych; jak każde zapytanie w sieci, ujawniają one twój adres IP
serwerowi, z którym się łączysz:

- **Aktualizacje:** spakowana aplikacja sprawdza na GitHubie (`api.github.com`), czy jest nowsza wersja Kumanda, przy uruchomieniu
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
- **Sieć lokalna:** używana do znalezienia aplikacji Kumanda na komputer w twojej własnej sieci i połączenia się z nią.
- **Powiadomienia (opcjonalne):** używane, aby powiadomić cię, gdy zostanie znaleziony mecz albo gdy przyjdzie twoja kolej
  na wybór lub bana. Możesz w każdej chwili odmówić tego uprawnienia lub je cofnąć.

## Powiadomienia push (opcjonalne, iPhone)

Jeśli włączysz powiadomienia na iPhonie, aplikacja rejestruje token push Apple w **twojej własnej**
aplikacji na komputer. Token jest przechowywany tylko na twoim komputerze (w folderze danych Kumanda). Powiadomienia
są wysyłane z twojego komputera przez usługę Apple Push Notification (APNs) przy użyciu klucza APNs, który
podajesz **ty**. Deweloper nie ma dostępu do tokena ani do powiadomień. Na Androidzie
powiadomienia są generowane przez samą aplikację; nie jest używana żadna usługa push. Gdy powiadomienia są
włączone, usługa działająca w tle utrzymuje otwarte połączenie z twoim własnym komputerem, aby aplikacja mogła zauważyć
mecz lub twoją kolej; łączy się tylko z twoim komputerem.

## Podmioty trzecie

Kumanda nie zawiera zewnętrznych SDK do analityki, reklam ani śledzenia. Kumanda komunikuje się
tylko z klientem League na twoim komputerze, lokalnym Live Client Data API gry, GitHubem i
CommunityDragon (zob. „Połączenia z internetem” powyżej) oraz (tylko jeśli to skonfigurujesz) z Apple APNs. Korzystanie z League of Legends podlega własnym warunkom
i polityce prywatności Riot Games.

## Dzieci

Kumanda nie zbiera świadomie żadnych danych od nikogo, w tym od dzieci.

## Zmiany

Jeśli ta polityka się zmieni, zaktualizowana wersja zostanie opublikowana pod tym adresem z nową datą wejścia
w życie.

## Kontakt

Pytania lub prośby: otwórz zgłoszenie (issue) pod adresem
<https://github.com/duhanayan/kumanda-server/issues>. Aktualna wersja tej polityki znajduje się pod adresem
<https://kumanda.site/privacy.html>.

*Kumanda nie jest wspierana przez Riot Games i nie odzwierciedla poglądów ani opinii Riot Games ani
nikogo oficjalnie zaangażowanego w tworzenie lub zarządzanie własnościami Riot Games. Riot Games i wszystkie
powiązane własności są znakami towarowymi lub zastrzeżonymi znakami towarowymi Riot Games, Inc.*
