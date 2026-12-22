# Política de privacidad

**League Remote**: mando a distancia en el móvil para League of Legends (aplicación de escritorio y aplicación para iOS/Android)

Fecha de entrada en vigor: **2026-12-19**

*Esta es una traducción. Si difiere de la [versión en inglés](../privacy.html), prevalece la versión en inglés.*

## Resumen

League Remote no vende ni comparte datos personales. No hay cuentas ni publicidad. Tus datos de juego se quedan
entre tu móvil y tu propio ordenador, en tu red local. Las notificaciones opcionales del iPhone pasan por un
pequeño relé que no guarda nada (consulta "Notificaciones push" más abajo), las aplicaciones envían informes de
diagnóstico y la aplicación móvil envía estadísticas de uso anónimas a través de Google Analytics for Firebase.
Ninguno de los dos contiene tu Riot ID, el chat, tus amigos ni ningún otro dato personal, y puedes desactivar
ambos en cualquier momento (consulta "Informes de diagnóstico" y "Estadísticas de uso" más abajo).

## Cómo funciona League Remote

- La **aplicación de escritorio** se ejecuta en tu propio ordenador. Se comunica con el cliente de League of Legends que
  se ejecuta en ese mismo ordenador (a través de la API local del cliente en `127.0.0.1`) y ofrece la interfaz de League Remote
  en tu red local.
- La **aplicación móvil** se conecta directamente a esa aplicación de escritorio a través de tu red
  local (wifi). Nada pasa por servidores gestionados por el desarrollador, salvo las notificaciones opcionales del
  iPhone (consulta "Notificaciones push" más abajo).

## Datos que recopilamos

**Solo informes de diagnóstico y estadísticas de uso anónimas.** El desarrollador no recopila nombres, Riot IDs,
historial de partidas, amigos ni chat. Ambos se describen más abajo en "Informes de diagnóstico" y "Estadísticas
de uso". El relé de notificaciones descrito más abajo solo transmite los mensajes a Apple y no conserva nada.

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

La aplicación móvil se conecta solo a tu propio ordenador; las fuentes van incluidas y las imágenes
del juego vienen de tu ordenador. La única excepción es el modo demo de la aplicación móvil, que carga
imágenes de campeones e iconos desde CommunityDragon.

## Informes de diagnóstico

Para encontrar y corregir errores y puntos lentos, la aplicación móvil y la aplicación de escritorio envían
informes de diagnóstico al servidor de informes del desarrollador (`reports.leagueremote.com`). Cloudflare lo
aloja como proveedor de servicios y puede tratar los datos fuera de tu país.

- **Qué se envía:** informes de errores (el tipo de error, en qué parte del código de la aplicación ha ocurrido,
  la pantalla en la que estabas y las últimas líneas del registro de la aplicación) y resúmenes de rendimiento
  (la fluidez de las pantallas, batería y temperatura, velocidad, uso de memoria), junto con la versión de la
  aplicación, el sistema operativo, el modelo del dispositivo y un identificador de instalación aleatorio que no
  está vinculado a ti ni a tu cuenta de Riot.
- **Qué no se envía nunca:** Riot IDs, nombres de jugadores, amigos, chat, detalles de las partidas, tu clave de
  acceso, contraseñas ni direcciones de correo electrónico. Tu dirección IP no se guarda.
- **Finalidad y base jurídica:** mantener las aplicaciones en funcionamiento y rápidas, lo cual es el interés
  legítimo del desarrollador (RGPD de la UE, KVKK de Turquía). Los informes no se usan para publicidad ni para
  elaborar perfiles, y no se venden ni se comparten.
- **Durante cuánto tiempo:** los informes se eliminan automáticamente al cabo de 180 días como máximo.
- **Cómo desactivarlos:** hay un interruptor para los informes de errores y otro para las estadísticas de
  rendimiento, en la aplicación móvil en **Perfil → Diagnóstico** y en la ventana de la aplicación de escritorio
  en **Diagnóstico**. Al desactivar un interruptor, el envío se detiene de inmediato.

## Estadísticas de uso (aplicación móvil)

Para saber qué funciones se usan y en qué partes la aplicación resulta difícil de usar, la aplicación móvil
envía estadísticas de uso anónimas a Google Analytics for Firebase (Google actúa como proveedor de servicios y
puede tratar los datos fuera de tu país).

- **Qué se envía:** qué pantallas y pestañas abres y durante cuánto tiempo, qué botones y comandos usas (por
  ejemplo "buscar partida", "fijar", "vincular"), el modo de juego y los ids de campeones implicados, códigos
  de error, recuentos y duraciones, junto con la versión de la aplicación, el sistema operativo, el modelo del
  dispositivo, el idioma, el país aproximado (que Google deduce de la dirección IP, sin guardarla) y un
  identificador de instancia de la aplicación aleatorio que no está vinculado a ti ni a tu cuenta de Riot.
- **Qué no se envía nunca:** Riot IDs, nombres de jugadores o de amigos, texto del chat, ids de cuenta, el
  nombre o la dirección del ordenador, tu clave de acceso, contraseñas ni direcciones de correo electrónico. No
  se recopila el identificador de publicidad, y los datos no se usan para publicidad, seguimiento entre
  aplicaciones ni elaboración de perfiles.
- **Finalidad y base jurídica:** mejorar la aplicación, lo cual es el interés legítimo del desarrollador (RGPD
  de la UE, KVKK de Turquía).
- **Durante cuánto tiempo:** Google conserva los datos de eventos durante 2 meses.
- **Cómo desactivarlas:** en la aplicación móvil en **Perfil → Diagnóstico → Compartir estadísticas de uso**. Al
  desactivarlo, el envío se detiene de inmediato. En el modo demo solo se registra que se ha iniciado y que ha
  terminado.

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

League Remote no incluye SDK de publicidad ni de seguimiento entre aplicaciones. La aplicación móvil incluye
Google Analytics for Firebase para las estadísticas de uso anónimas (consulta "Estadísticas de uso" más arriba).
Además del cliente de League en tu ordenador y la Live Client Data API local del juego, se comunica con GitHub y
CommunityDragon (consulta "Conexiones a Internet" más arriba), con el servidor de informes del desarrollador
(alojado en Cloudflare), con Google Analytics for Firebase y, si activas las notificaciones del iPhone, con el
relé push de League Remote (alojado en Cloudflare Workers) y Apple APNs. Tu uso de League of Legends se rige por
los términos y la política de privacidad propios de Riot Games.

## Menores

League Remote no está dirigido a menores y no recopila a sabiendas datos personales de ellos.

## Cambios

Si esta política cambia, la versión actualizada se publicará en esta dirección con una nueva fecha de entrada
en vigor.

## Contacto

Preguntas o solicitudes: abre una issue en
<https://github.com/duhanayan/league-remote-desktop/issues>. La versión actual de esta política está en
<https://leagueremote.com/privacy.html>.

*League Remote no cuenta con el respaldo de Riot Games y no refleja los puntos de vista ni las opiniones de Riot Games ni de
nadie que participe oficialmente en la producción o gestión de las propiedades de Riot Games. Riot Games y
todas las propiedades asociadas son marcas comerciales o marcas registradas de Riot Games, Inc.*
