# Política de privacidad

**League Remote**: mando a distancia en el móvil para League of Legends (aplicación de escritorio, aplicación para iOS/Android e interfaz web)

Fecha de entrada en vigor: **2026-12-09**

*Esta es una traducción. Si difiere de la [versión en inglés](../privacy.html), prevalece la versión en inglés.*

## Resumen

League Remote no recopila, vende ni comparte ningún dato personal. No hay cuentas, ni analíticas,
ni publicidad, ni seguimiento. Tus datos de juego se quedan entre tu móvil y tu propio ordenador, en tu red
local. La única excepción son las notificaciones opcionales del iPhone, que pasan por un pequeño relé que no
guarda nada (consulta "Notificaciones push" más abajo).

## Cómo funciona League Remote

- La **aplicación de escritorio** se ejecuta en tu propio ordenador. Se comunica con el cliente de League of Legends que
  se ejecuta en ese mismo ordenador (a través de la API local del cliente en `127.0.0.1`) y ofrece la interfaz de League Remote
  en tu red local.
- La **aplicación móvil** y la **interfaz web** se conectan directamente a esa aplicación de escritorio a través de tu red
  local (wifi). Nada pasa por servidores gestionados por el desarrollador, salvo las notificaciones opcionales del
  iPhone (consulta "Notificaciones push" más abajo).

## Datos que recopilamos

**Ninguno.** El desarrollador no recopila ni guarda ningún dato de League Remote: ni nombres, ni Riot IDs, ni historial
de partidas, ni identificadores de dispositivo, ni estadísticas de uso, ni informes de errores. El relé de notificaciones
descrito más abajo solo transmite los mensajes a Apple y no conserva nada.

## Datos tratados en tus propios dispositivos

Para funcionar, League Remote maneja algunos datos de forma local. Estos datos nunca salen de tus dispositivos ni de tu red,
salvo en lo descrito más abajo en "Notificaciones push":

- Los **datos del cliente de League** (sala, selección de campeones, amigos, chat, información de la partida) se leen del
  cliente de League en tu ordenador y se muestran en tu móvil. La aplicación móvil no los guarda más allá
  de lo necesario para mostrarlos.
- **Clave de acceso:** la vinculación crea una clave de acceso aleatoria que se guarda en tu ordenador (`.kumanda_key`)
  y en tu móvil, para que solo tus dispositivos vinculados puedan controlar la aplicación de escritorio.
- Los **ajustes**, como el idioma, la dirección del ordenador y los preajustes del piloto automático, se guardan localmente
  en tu móvil o en tu ordenador.
- Los **registros de depuración opcionales** (si existen) se escriben solo en la carpeta de datos de League Remote de tu ordenador y
  nunca se suben.

## Conexiones a Internet de la aplicación de escritorio

La aplicación de escritorio realiza algunas solicitudes a servidores públicos. Ninguna contiene tu Riot ID, tus datos de
juego, tu clave de acceso ni ningún otro dato personal; como cualquier solicitud web, revelan tu dirección IP al
servidor al que te conectas:

- **Actualizaciones:** la aplicación empaquetada comprueba en GitHub (`api.github.com`) si hay una versión más reciente de League Remote al iniciarse
  y cada 2 horas, y la descarga desde GitHub. Ejecutarla desde el código fuente o establecer
  `KUMANDA_NO_UPDATE=1` desactiva esta función.
- **Nombres de los modos de juego:** las traducciones oficiales de los nombres de los modos de juego se descargan de CommunityDragon
  (`raw.communitydragon.org`), un espejo público de los datos de juego de League of Legends, en el idioma de tu
  móvil.

La aplicación móvil y la interfaz web se conectan solo a tu propio ordenador; las fuentes van incluidas y las imágenes
del juego vienen de tu ordenador. La única excepción es el modo demo de la aplicación móvil, que carga
imágenes de campeones e iconos desde CommunityDragon.

## Permisos

- **Cámara:** se usa solo para escanear el código QR de vinculación que muestra la aplicación de escritorio. No se toman,
  guardan ni envían fotos ni vídeos.
- **Red local:** se usa para encontrar la aplicación de escritorio de League Remote en tu propia red y conectarse a ella.
- **Notificaciones (opcional):** se usan para avisarte cuando se encuentra una partida o cuando te toca
  elegir o vetar. Puedes denegar o retirar este permiso en cualquier momento.

## Notificaciones push (opcional, iPhone)

Si activas las notificaciones en el iPhone, la aplicación registra tokens push de Apple en **tu propia**
aplicación de escritorio. Los tokens se guardan solo en tu ordenador (en la carpeta de datos de League Remote). Cuando se
encuentra una partida, cuando es tu turno o cuando cambia la actividad en directo de la pantalla de bloqueo, tu ordenador
envía una breve solicitud al relé push de League Remote (`push.leagueremote.com`), que la reenvía al servicio Apple Push
Notification (APNs). Apple exige que la clave de envío se quede en manos del desarrollador, y por eso existe el relé.

Cada solicitud al relé contiene solo: el token push, el evento (por ejemplo, "partida encontrada" o "tu turno"), el
nombre de la cola, el nombre del campeón que has elegido, la fase y su temporizador, y la dirección de red local de tu
ordenador (para que al tocar la notificación se abra el ordenador correcto). No contiene tu Riot ID, tu nombre de
invocador, el chat, tus amigos ni tu historial de partidas. Los textos de las notificaciones son frases fijas incluidas
en la aplicación.

El relé no tiene estado: no guarda ni registra las solicitudes y no conserva nada después de entregar la notificación a
Apple. Funciona en Cloudflare Workers, cuya plataforma puede conservar registros técnicos estándar (como direcciones IP) según
su propia política de privacidad. Si configuras tu propia clave APNs en tu ordenador, las notificaciones van
directamente de tu ordenador a Apple y no se usa el relé. Desactivar las notificaciones en la aplicación o configurar
`KUMANDA_PUSH_RELAY=off` detiene todas las solicitudes al relé. En Android,
las notificaciones las genera la propia aplicación; no se usa ningún servicio push. Mientras las notificaciones están
activadas, un servicio en segundo plano mantiene abierta la conexión con tu propio ordenador para que la aplicación pueda detectar una
partida o tu turno; solo se conecta a tu ordenador.

## Terceros

League Remote no incluye SDK de terceros de analítica, publicidad ni seguimiento. League Remote se comunica
solo con el cliente de League en tu ordenador, la Live Client Data API local del juego, GitHub y
CommunityDragon (consulta "Conexiones a Internet" más arriba) y, solo si activas las notificaciones del iPhone, con el
relé push de League Remote (alojado en Cloudflare Workers) y Apple APNs. Tu uso de League of Legends se rige por los términos
y la política de privacidad propios de Riot Games.

## Menores

League Remote no recopila a sabiendas datos de nadie, incluidos los menores.

## Cambios

Si esta política cambia, la versión actualizada se publicará en esta dirección con una nueva fecha de entrada
en vigor.

## Contacto

Preguntas o solicitudes: abre una issue en
<https://github.com/duhanayan/kumanda-server/issues>. La versión actual de esta política está en
<https://leagueremote.com/privacy.html>.

*League Remote no cuenta con el respaldo de Riot Games y no refleja los puntos de vista ni las opiniones de Riot Games ni de
nadie que participe oficialmente en la producción o gestión de las propiedades de Riot Games. Riot Games y
todas las propiedades asociadas son marcas comerciales o marcas registradas de Riot Games, Inc.*
