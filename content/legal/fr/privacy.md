# Politique de confidentialité

**League Remote** : télécommande sur téléphone pour League of Legends (application de bureau et application iOS/Android)

Date d'entrée en vigueur : **2026-12-19**

*Ceci est une traduction. En cas de divergence avec la [version anglaise](../privacy.html), la version anglaise prévaut.*

## Résumé

League Remote ne vend et ne partage aucune donnée personnelle. Il n'y a ni compte ni publicité. Vos données de
jeu restent entre votre téléphone et votre propre ordinateur, sur votre réseau local. Les notifications iPhone
facultatives passent par un petit relais qui ne stocke rien (voir « Notifications push » ci-dessous), les
applications envoient des rapports de diagnostic et l'application mobile envoie des statistiques d'utilisation
anonymes via Google Analytics for Firebase. Ni les uns ni les autres ne contiennent de Riot ID, de chat, d'amis
ou d'autre information personnelle, et vous pouvez désactiver les deux à tout moment (voir « Rapports de
diagnostic » et « Statistiques d'utilisation » ci-dessous).

## Fonctionnement de League Remote

- L'**application de bureau** s'exécute sur votre propre ordinateur. Elle communique avec le client League of Legends qui
  s'exécute sur le même ordinateur (via l'API locale du client sur `127.0.0.1`) et fournit l'interface League Remote
  sur votre réseau local.
- L'**application mobile** se connecte directement à cette application de bureau via votre réseau
  local (Wi-Fi). Rien ne transite par des serveurs exploités par le développeur, à l'exception des notifications
  iPhone facultatives (voir « Notifications push » ci-dessous).

## Données que nous collectons

**Uniquement des rapports de diagnostic et des statistiques d'utilisation anonymes.** Le développeur ne collecte
ni nom, ni Riot ID, ni historique de parties, ni amis, ni chat. Les deux sont décrits ci-dessous dans « Rapports
de diagnostic » et « Statistiques d'utilisation ». Le relais de notifications décrit ci-dessous se contente de
transmettre les messages à Apple et ne conserve rien.

## Données traitées sur vos propres appareils

Pour fonctionner, League Remote traite certaines données localement. Ces données ne quittent jamais vos appareils ni votre réseau,
sauf dans les cas décrits ci-dessous dans « Notifications push » :

- Les **données du client League** (salon, sélection des champions, amis, chat, informations de partie) sont lues depuis le
  client League sur votre ordinateur et affichées sur votre téléphone. L'application mobile ne les conserve pas au-delà
  de ce qui est nécessaire pour les afficher.
- **Clé d'accès :** l'association crée une clé d'accès aléatoire qui est enregistrée sur votre ordinateur (`.kumanda_key`)
  et sur votre téléphone, afin que seuls vos appareils associés puissent contrôler l'application de bureau.
- Les **paramètres**, comme la langue, l'adresse de l'ordinateur et les préréglages du pilote automatique, sont enregistrés localement
  sur votre téléphone ou votre ordinateur.
- Les **journaux de débogage facultatifs** (le cas échéant) sont écrits uniquement dans le dossier de données League Remote de votre ordinateur et
  ne sont jamais envoyés.

## Connexions Internet établies par l'application de bureau

L'application de bureau envoie quelques requêtes à des serveurs publics. Aucune ne contient votre Riot ID, vos données
de jeu, votre clé d'accès ou toute autre donnée personnelle ; comme toute requête web, elles révèlent votre adresse IP au
serveur auquel vous vous connectez :

- **Mises à jour :** l'application empaquetée vérifie sur GitHub (`api.github.com`) si une version plus récente de League Remote existe, au démarrage
  puis toutes les 2 heures, et la télécharge depuis GitHub. L'exécution depuis le code source ou la définition de
  `KUMANDA_NO_UPDATE=1` désactive cette fonction.
- **Noms des modes de jeu :** les traductions officielles des noms des modes de jeu sont téléchargées depuis CommunityDragon
  (`raw.communitydragon.org`), un miroir public des données de jeu de League of Legends, pour la langue de votre
  téléphone.

L'application mobile se connecte uniquement à votre propre ordinateur ; les polices sont intégrées et les
images du jeu proviennent de votre ordinateur. La seule exception est le mode démo de l'application mobile, qui charge
les images des champions et des icônes depuis CommunityDragon.

## Rapports de diagnostic

Pour trouver et corriger les erreurs et les lenteurs, l'application mobile et l'application de bureau envoient
des rapports de diagnostic au serveur de rapports du développeur (`reports.leagueremote.com`). Cloudflare
l'héberge en tant que prestataire de services et peut traiter les données en dehors de votre pays.

- **Ce qui est envoyé :** des rapports d'erreur (le type d'erreur, l'endroit du code de l'application où elle
  s'est produite, l'écran sur lequel vous étiez et les dernières lignes du journal de l'application) et des
  résumés de performances (fluidité des écrans, batterie et chauffe, vitesse, utilisation de la mémoire),
  accompagnés de la version de l'application, du système d'exploitation, du modèle de l'appareil et d'un
  identifiant d'installation aléatoire qui n'est lié ni à vous ni à votre compte Riot.
- **Ce qui n'est jamais envoyé :** les Riot ID, les noms de joueurs, les amis, le chat, les détails des parties,
  votre clé d'accès, les mots de passe et les adresses e-mail. Votre adresse IP n'est pas conservée.
- **Finalité et base légale :** garder les applications fonctionnelles et rapides, ce qui constitue l'intérêt
  légitime du développeur (RGPD de l'UE, KVKK turque). Les rapports ne servent ni à la publicité ni au
  profilage, et ne sont ni vendus ni partagés.
- **Durée de conservation :** les rapports sont supprimés automatiquement au bout de 180 jours au maximum.
- **Pour les désactiver :** il y a un interrupteur pour les rapports d'erreur et un autre pour les statistiques
  de performances, dans l'application mobile sous **Profil → Diagnostic** et dans la fenêtre de l'application de
  bureau sous **Diagnostic**. Désactiver un interrupteur arrête immédiatement l'envoi.

## Statistiques d'utilisation (application mobile)

Pour savoir quelles fonctionnalités sont utilisées et où l'application est difficile à utiliser, l'application
mobile envoie des statistiques d'utilisation anonymes à Google Analytics for Firebase (Google agit en tant que
prestataire de services et peut traiter les données en dehors de votre pays).

- **Ce qui est envoyé :** les écrans et onglets que vous ouvrez et pendant combien de temps, les boutons et
  commandes que vous utilisez (par exemple « Trouver une partie », « Verrouiller », « Associer »), le mode de
  jeu et les identifiants de champions concernés, les codes d'erreur, des nombres et des durées, accompagnés de
  la version de l'application, du système d'exploitation, du modèle de l'appareil, de la langue, du pays
  approximatif (déduit par Google de l'adresse IP, que Google ne conserve pas) et d'un identifiant d'instance
  d'application aléatoire qui n'est lié ni à vous ni à votre compte Riot.
- **Ce qui n'est jamais envoyé :** les Riot ID, les noms de joueurs ou d'amis, le texte du chat, les
  identifiants de compte, le nom ou l'adresse de l'ordinateur, votre clé d'accès, les mots de passe et les
  adresses e-mail. L'identifiant publicitaire n'est pas collecté, et les données ne servent ni à la publicité,
  ni au suivi entre applications, ni au profilage.
- **Finalité et base légale :** améliorer l'application, ce qui constitue l'intérêt légitime du développeur
  (RGPD de l'UE, KVKK turque).
- **Durée de conservation :** Google conserve les données d'événements pendant 2 mois.
- **Pour les désactiver :** dans l'application mobile sous **Profil → Diagnostic → Partager les statistiques
  d'utilisation**. Désactiver l'option arrête immédiatement l'envoi. En mode démo, seuls le démarrage et la fin
  du mode sont enregistrés.

## Autorisations

- **Appareil photo :** utilisé uniquement pour scanner le QR code d'association affiché par l'application de bureau. Aucune photo ni vidéo n'est
  prise, enregistrée ou envoyée.
- **Réseau local :** utilisé pour trouver l'application de bureau League Remote sur votre propre réseau et s'y connecter.
- **Notifications (facultatif) :** utilisées pour vous avertir lorsqu'une partie est trouvée ou lorsque c'est votre tour de
  choisir ou de bannir. Vous pouvez refuser ou retirer cette autorisation à tout moment.

## Notifications push (facultatif, iPhone)

Si vous activez les notifications sur iPhone, l'application enregistre des jetons push Apple auprès de **votre propre**
application de bureau. Les jetons sont enregistrés uniquement sur votre ordinateur (dans le dossier de données League Remote).
Lorsqu'une partie est trouvée, lorsque c'est votre tour ou lorsque l'activité en direct de l'écran verrouillé change,
votre ordinateur envoie une courte requête au relais push de League Remote (`push.leagueremote.com`), qui la transmet au service
Apple Push Notification (APNs). Apple exige que la clé d'envoi reste chez le développeur, c'est pourquoi le relais existe.

Chaque requête au relais contient uniquement : le jeton push, l'événement (par exemple « partie trouvée » ou « à vous
de jouer »), le nom de la file, le nom du champion que vous avez choisi, la phase et son minuteur, ainsi que l'adresse
réseau local de votre ordinateur (pour que toucher la notification ouvre le bon ordinateur). Elle ne contient ni votre
Riot ID, ni votre nom d'invocateur, ni votre chat, ni vos amis, ni votre historique de parties. Les textes des
notifications sont des phrases fixes intégrées à l'application.

Le relais est sans état : il ne stocke ni ne journalise les requêtes et ne conserve rien après avoir transmis la
notification à Apple. Il fonctionne sur Cloudflare Workers, dont la plateforme peut conserver des journaux techniques standard
(comme les adresses IP) conformément à sa propre politique de confidentialité. Si vous configurez votre propre clé APNs
sur votre ordinateur, les notifications partent directement de votre ordinateur vers Apple et le relais n'est pas
utilisé. Désactiver les notifications dans l'application ou définir `KUMANDA_PUSH_RELAY=off` arrête toutes les
requêtes au relais. Sur Android,
les notifications sont générées par l'application elle-même ; aucun service push n'est utilisé. Tant que les notifications
sont activées, un service en arrière-plan maintient la connexion à votre propre ordinateur ouverte afin que l'application puisse détecter
une partie ou votre tour ; il se connecte uniquement à votre ordinateur.

## Tiers

League Remote n'intègre aucun SDK de publicité ou de suivi entre applications. L'application mobile intègre
Google Analytics for Firebase pour les statistiques d'utilisation anonymes (voir « Statistiques d'utilisation »
ci-dessus). Outre le client League sur votre ordinateur et l'API locale Live Client Data du jeu, il communique
avec GitHub et CommunityDragon (voir « Connexions Internet » ci-dessus), avec le serveur de rapports du
développeur (hébergé sur Cloudflare), avec Google Analytics for Firebase et, si vous activez les notifications
iPhone, avec le relais push de League Remote (hébergé sur Cloudflare Workers) et Apple APNs. Votre utilisation
de League of Legends est régie par les conditions et la politique de confidentialité propres à Riot Games.

## Enfants

League Remote ne s'adresse pas aux enfants et ne collecte pas sciemment de données personnelles auprès d'eux.

## Modifications

Si cette politique est modifiée, la version mise à jour sera publiée à cette adresse avec une nouvelle date
d'entrée en vigueur.

## Contact

Questions ou demandes : ouvrez une issue sur
<https://github.com/duhanayan/league-remote-desktop/issues>. La version actuelle de cette politique se trouve à l'adresse
<https://leagueremote.com/privacy.html>.

*League Remote n'est pas approuvé par Riot Games et ne reflète pas les points de vue ou opinions de Riot Games ou de
toute personne officiellement impliquée dans la production ou la gestion des propriétés de Riot Games. Riot Games et
toutes les propriétés associées sont des marques commerciales ou des marques déposées de Riot Games, Inc.*
