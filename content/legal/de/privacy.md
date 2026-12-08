# Datenschutzerklärung

**Kumanda**: Handy-Fernbedienung für League of Legends (Desktop-App, iOS/Android-App und Weboberfläche)

Gültig ab: **2026-12-07**

*Dies ist eine Übersetzung. Weicht sie von der [englischen Fassung](../privacy.html) ab, gilt die englische Fassung.*

## Zusammenfassung

Kumanda erhebt, verkauft oder teilt keine personenbezogenen Daten. Es gibt keine Konten, keine Analyse,
keine Werbung, kein Tracking und keine Kumanda-Cloud-Server. Deine Spieldaten bleiben zwischen deinem Handy
und deinem eigenen Computer in deinem lokalen Netzwerk.

## So funktioniert Kumanda

- Die **Desktop-App** läuft auf deinem eigenen Computer. Sie kommuniziert mit dem League of Legends Client, der
  auf demselben Computer läuft (über die lokale API des Clients auf `127.0.0.1`), und stellt die Kumanda-Oberfläche
  in deinem lokalen Netzwerk bereit.
- Die **Handy-App** und die **Weboberfläche** verbinden sich über dein lokales Netzwerk (WLAN) direkt mit dieser
  Desktop-App. Nichts wird über Server geleitet, die der Entwickler betreibt.

## Welche Daten wir erheben

**Keine.** Der Entwickler erhält keinerlei Daten von Kumanda: keine Namen, keine Riot IDs, keine Matchdaten,
keine Gerätekennungen, keine Nutzungsstatistiken und keine Absturzberichte.

## Daten, die auf deinen eigenen Geräten verarbeitet werden

Um zu funktionieren, verarbeitet Kumanda einige Daten lokal. Diese Daten verlassen deine Geräte oder dein Netzwerk nie,
außer wie unten unter „Push-Benachrichtigungen“ beschrieben:

- **Daten des League Clients** (Lobby, Championauswahl, Freunde, Chat, Matchinformationen) werden aus dem
  League Client auf deinem Computer gelesen und auf deinem Handy angezeigt. Die Handy-App speichert sie nur so weit,
  wie es für die Anzeige nötig ist.
- **Zugangsschlüssel:** Beim Koppeln wird ein zufälliger Zugangsschlüssel erstellt, der auf deinem Computer (`.kumanda_key`)
  und auf deinem Handy gespeichert wird, damit nur deine gekoppelten Geräte die Desktop-App steuern können.
- **Einstellungen** wie Sprache, die Adresse des Computers und Autopilot-Voreinstellungen werden lokal
  auf deinem Handy oder Computer gespeichert.
- **Optionale Debug-Logs** (falls vorhanden) werden nur in den Kumanda-Datenordner deines Computers geschrieben und
  nie hochgeladen.

## Internetverbindungen der Desktop-App

Die Desktop-App sendet einige wenige Anfragen an öffentliche Server. Keine davon enthält deine Riot ID, Spieldaten,
deinen Zugangsschlüssel oder andere personenbezogene Daten. Wie bei jeder Webanfrage wird dabei deine IP-Adresse dem
Server mitgeteilt, mit dem du dich verbindest:

- **Updates:** Die gepackte App prüft beim Start und alle 2 Stunden bei GitHub (`api.github.com`), ob es eine neuere
  Kumanda-Version gibt, und lädt sie von GitHub herunter. Wenn du die App aus dem Quellcode startest oder
  `KUMANDA_NO_UPDATE=1` setzt, ist das deaktiviert.
- **Namen der Spielmodi:** Offizielle Übersetzungen der Spielmodusnamen werden für die Sprache deines Handys von
  CommunityDragon (`raw.communitydragon.org`) heruntergeladen, einem öffentlichen Spiegel der Spieldaten von
  League of Legends.

Die Handy-App und die Weboberfläche verbinden sich nur mit deinem eigenen Computer. Schriftarten sind mitgeliefert und
Spielbilder kommen von deinem Computer. Die einzige Ausnahme ist der Demomodus der Handy-App, der Champion- und
Symbolbilder von CommunityDragon lädt.

## Berechtigungen

- **Kamera:** Wird nur verwendet, um den Kopplungs-QR-Code zu scannen, den die Desktop-App anzeigt. Es werden keine Fotos
  oder Videos aufgenommen, gespeichert oder gesendet.
- **Lokales Netzwerk:** Wird verwendet, um die Kumanda-Desktop-App in deinem eigenen Netzwerk zu finden und dich mit ihr zu verbinden.
- **Benachrichtigungen (optional):** Werden verwendet, um dich zu benachrichtigen, wenn ein Match gefunden wurde oder du mit
  Wählen oder Bannen an der Reihe bist. Du kannst das jederzeit ablehnen oder widerrufen.

## Push-Benachrichtigungen (optional, iPhone)

Wenn du auf dem iPhone Benachrichtigungen aktivierst, registriert die App ein Apple-Push-Token bei **deiner eigenen**
Desktop-App. Das Token wird nur auf deinem Computer gespeichert (im Kumanda-Datenordner). Benachrichtigungen
werden von deinem Computer über den Apple Push Notification Service (APNs) gesendet, mit einem APNs-Schlüssel, den
**du** bereitstellst. Der Entwickler hat keinen Zugriff auf das Token oder die Benachrichtigungen. Unter Android werden
Benachrichtigungen von der App selbst erzeugt; es wird kein Push-Dienst verwendet. Solange Benachrichtigungen
aktiviert sind, hält ein Hintergrunddienst die Verbindung zu deinem eigenen Computer offen, damit die App ein Match oder
deinen Zug bemerken kann; er verbindet sich nur mit deinem Computer.

## Dritte

Kumanda enthält keine SDKs von Drittanbietern für Analyse, Werbung oder Tracking. Kumanda kommuniziert
nur mit dem League Client auf deinem Computer, der lokalen Live Client Data API des Spiels, GitHub und
CommunityDragon (siehe „Internetverbindungen“ oben) sowie (nur wenn du es einrichtest) Apple APNs. Für deine Nutzung von League of Legends gelten die eigenen Nutzungsbedingungen
und die Datenschutzerklärung von Riot Games.

## Kinder

Kumanda erhebt wissentlich keine Daten von irgendjemandem, auch nicht von Kindern.

## Änderungen

Wenn sich diese Erklärung ändert, wird die aktualisierte Fassung unter dieser Adresse mit einem neuen Gültigkeitsdatum
veröffentlicht.

## Kontakt

Fragen oder Anliegen: Erstelle ein Issue unter
<https://github.com/duhanayan/kumanda-server/issues>. Die aktuelle Fassung dieser Erklärung findest du unter
<https://kumanda.site/privacy.html>.

*Kumanda wird nicht von Riot Games unterstützt und gibt nicht die Ansichten oder Meinungen von Riot Games oder
von Personen wieder, die offiziell an der Produktion oder Verwaltung von Riot Games-Eigentum beteiligt sind. Riot Games und
alle zugehörigen Eigentumsrechte sind Marken oder eingetragene Marken von Riot Games, Inc.*
