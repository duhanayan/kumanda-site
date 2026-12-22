# Política de privacidad

**League Remote**: control remoto para League of Legends desde el celular (app de escritorio y app para iOS/Android)

Fecha de entrada en vigor: **2026-12-19**

*Esta es una traducción. Si difiere de la [versión en inglés](../privacy.html), prevalece la versión en inglés.*

## Resumen

League Remote no vende ni comparte datos personales. No hay cuentas ni publicidad. Los datos de tu juego se
quedan entre tu celular y tu propia computadora, en tu red local. Las notificaciones opcionales de iPhone pasan
por un pequeño relay que no guarda nada (consulta "Notificaciones push" más abajo), las apps envían informes de
diagnóstico y la app para celular envía estadísticas de uso anónimas a través de Google Analytics for Firebase.
Ninguno de los dos contiene tu Riot ID, el chat, tus amigos ni ningún otro dato personal, y puedes desactivar
ambos en cualquier momento (consulta "Informes de diagnóstico" y "Estadísticas de uso" más abajo).

## Cómo funciona League Remote

- La **app de escritorio** se ejecuta en tu propia computadora. Se comunica con el cliente de League of Legends que
  está abierto en esa misma computadora (a través de la API local del cliente en `127.0.0.1`) y ofrece la
  interfaz de League Remote en tu red local.
- La **app para celular** se conecta directamente a esa app de escritorio a través de tu red
  local (Wi-Fi). Nada pasa por servidores operados por el desarrollador, excepto las notificaciones opcionales de
  iPhone (consulta "Notificaciones push" más abajo).

## Datos que recopilamos

**Solo informes de diagnóstico y estadísticas de uso anónimas.** El desarrollador no recopila nombres, Riot IDs,
historial de partidas, amigos ni chat. Ambos se describen más abajo en "Informes de diagnóstico" y "Estadísticas
de uso". El relay de notificaciones que se describe más abajo solo reenvía los mensajes a Apple y no guarda
nada.

## Datos procesados en tus propios dispositivos

Para funcionar, League Remote maneja algunos datos de forma local. Estos datos nunca salen de tus dispositivos ni de tu red,
salvo lo que se describe más abajo en "Notificaciones push":

- **Datos del cliente de League** (sala, selección de campeones, amigos, chat, información de partidas) se leen del
  cliente de League en tu computadora y se muestran en tu celular. La app para celular no los guarda más allá de
  lo necesario para mostrarlos.
- **Clave de acceso:** al vincular se crea una clave de acceso aleatoria que se guarda en tu computadora (`.kumanda_key`)
  y en tu celular, para que solo tus dispositivos vinculados puedan controlar la app de escritorio.
- **Ajustes** como el idioma, la dirección de la computadora y los preajustes del piloto automático se guardan localmente
  en tu celular o en tu computadora.
- **Registros de depuración opcionales** (si existen) se escriben solo en la carpeta de datos de League Remote de tu computadora y
  nunca se suben.

## Conexiones a internet que hace la app de escritorio

La app de escritorio hace algunas solicitudes a servidores públicos. Ninguna contiene tu Riot ID, datos del
juego, clave de acceso ni ningún otro dato personal; como cualquier solicitud web, revelan tu dirección IP al
servidor al que te conectas:

- **Actualizaciones:** la app empaquetada consulta GitHub (`api.github.com`) para buscar una versión más nueva de League Remote al iniciar
  y cada 2 horas, y la descarga desde GitHub. Ejecutarla desde el código fuente o definir
  `KUMANDA_NO_UPDATE=1` desactiva esto.
- **Nombres de modos de juego:** las traducciones oficiales de los nombres de modos de juego se descargan de CommunityDragon
  (`raw.communitydragon.org`), un espejo público de los datos del juego League of Legends, en el idioma de tu
  celular.

La app para celular se conecta solo a tu propia computadora; las fuentes vienen incluidas y las imágenes
del juego provienen de tu computadora. La única excepción es el modo demo de la app para celular, que carga
imágenes de campeones e íconos desde CommunityDragon.

## Informes de diagnóstico

Para encontrar y corregir errores y puntos lentos, la app para celular y la app de escritorio envían informes de
diagnóstico al servidor de informes del desarrollador (`reports.leagueremote.com`). Cloudflare lo aloja como
proveedor de servicios y puede procesar los datos fuera de tu país.

- **Qué se envía:** informes de errores (el tipo de error, en qué parte del código de la app ocurrió, la
  pantalla en la que estabas y las últimas líneas del registro de la app) y resúmenes de rendimiento (qué tan
  fluidas van las pantallas, batería y temperatura, velocidad, uso de memoria), junto con la versión de la app,
  el sistema operativo, el modelo del dispositivo y un identificador de instalación aleatorio que no está
  vinculado a ti ni a tu cuenta de Riot.
- **Qué nunca se envía:** Riot IDs, nombres de jugadores, amigos, chat, detalles de partidas, tu clave de
  acceso, contraseñas ni direcciones de correo electrónico. Tu dirección IP no se guarda.
- **Finalidad y base legal:** mantener las apps funcionando y rápidas, lo cual es el interés legítimo del
  desarrollador (RGPD de la UE, KVKK de Turquía). Los informes no se usan para publicidad ni para crear
  perfiles, y no se venden ni se comparten.
- **Por cuánto tiempo:** los informes se eliminan automáticamente después de 180 días como máximo.
- **Cómo desactivarlos:** hay un interruptor para los informes de errores y otro para las estadísticas de
  rendimiento, en la app para celular en **Perfil → Diagnóstico** y en la ventana de la app de escritorio en
  **Diagnóstico**. Al desactivar un interruptor, el envío se detiene de inmediato.

## Estadísticas de uso (app para celular)

Para saber qué funciones se usan y en qué partes la app es difícil de usar, la app para celular envía
estadísticas de uso anónimas a Google Analytics for Firebase (Google actúa como proveedor de servicios y puede
procesar los datos fuera de tu país).

- **Qué se envía:** qué pantallas y pestañas abres y por cuánto tiempo, qué botones y comandos usas (por ejemplo
  "buscar partida", "fijar", "vincular"), el modo de juego y los ids de campeones involucrados, códigos de
  error, conteos y duraciones, junto con la versión de la app, el sistema operativo, el modelo del dispositivo,
  el idioma, el país aproximado (que Google deduce de la dirección IP, sin guardarla) y un identificador de
  instancia de la app aleatorio que no está vinculado a ti ni a tu cuenta de Riot.
- **Qué nunca se envía:** Riot IDs, nombres de jugadores o de amigos, texto del chat, ids de cuenta, el nombre o
  la dirección de la computadora, tu clave de acceso, contraseñas ni direcciones de correo electrónico. No se
  recopila el identificador de publicidad, y los datos no se usan para publicidad, rastreo entre apps ni
  creación de perfiles.
- **Finalidad y base legal:** mejorar la app, lo cual es el interés legítimo del desarrollador (RGPD de la UE,
  KVKK de Turquía).
- **Por cuánto tiempo:** Google conserva los datos de eventos durante 2 meses.
- **Cómo desactivarlas:** en la app para celular en **Perfil → Diagnóstico → Compartir estadísticas de uso**. Al
  desactivarlo, el envío se detiene de inmediato. En el modo demo solo se registra que se inició y que terminó.

## Permisos

- **Cámara:** se usa solo para escanear el código QR de vinculación que muestra la app de escritorio. No se toman,
  guardan ni envían fotos ni videos.
- **Red local:** se usa para encontrar la app de escritorio de League Remote en tu propia red y conectarse a ella.
- **Notificaciones (opcional):** se usan para avisarte cuando se encuentra una partida o cuando te toca
  elegir o vetar. Puedes rechazar o revocar este permiso en cualquier momento.

## Notificaciones push (opcional, iPhone)

Si activas las notificaciones en iPhone, la app registra tokens push de Apple en **tu propia**
app de escritorio. Los tokens se guardan solo en tu computadora (en la carpeta de datos de League Remote). Cuando se encuentra
una partida, cuando es tu turno o cuando cambia la Actividad en vivo de la pantalla bloqueada, tu computadora envía una
solicitud breve al relay push de League Remote (`push.leagueremote.com`), que la reenvía al servicio de notificaciones push de
Apple (APNs). Apple exige que la clave de envío quede en manos del desarrollador, y por eso existe el relay.

Cada solicitud al relay contiene solo: el token push, el evento (por ejemplo, "partida encontrada" o "tu turno"), el
nombre de la cola, el nombre del campeón que elegiste, la fase y su temporizador, y la dirección de red local de tu
computadora (para que al tocar la notificación se abra la computadora correcta). No contiene tu Riot ID, tu nombre de
invocador, el chat, tus amigos ni tu historial de partidas. Los textos de las notificaciones son frases fijas
incluidas en la app.

El relay no tiene estado: no guarda ni registra las solicitudes y no conserva nada después de entregar la notificación a
Apple. Funciona en Cloudflare Workers, cuya plataforma puede conservar registros técnicos estándar (como direcciones IP) según
su propia política de privacidad. Si configuras tu propia clave de APNs en tu computadora, las notificaciones van
directamente de tu computadora a Apple y no se usa el relay. Desactivar las notificaciones en la app o configurar
`KUMANDA_PUSH_RELAY=off` detiene todas las solicitudes al relay. En Android,
las notificaciones las genera la propia app; no se usa ningún servicio push. Mientras las notificaciones estén
activadas, un servicio en segundo plano mantiene abierta la conexión con tu propia computadora para que la app pueda detectar una
partida o tu turno; se conecta solo a tu computadora.

## Terceros

League Remote no incluye SDK de publicidad ni de rastreo entre apps. La app para celular incluye Google
Analytics for Firebase para las estadísticas de uso anónimas (consulta "Estadísticas de uso" más arriba). Además
del cliente de League en tu computadora y la Live Client Data API local del juego, se comunica con GitHub y
CommunityDragon (consulta "Conexiones a internet" más arriba), con el servidor de informes del desarrollador
(alojado en Cloudflare), con Google Analytics for Firebase y, si activas las notificaciones de iPhone, con el
relay push de League Remote (alojado en Cloudflare Workers) y Apple APNs. Tu uso de League of Legends se rige
por los términos y la política de privacidad propios de Riot Games.

## Menores

League Remote no está dirigido a menores y no recopila a sabiendas datos personales de ellos.

## Cambios

Si esta política cambia, la versión actualizada se publicará en esta dirección con una nueva fecha de entrada
en vigor.

## Contacto

Preguntas o solicitudes: abre un issue en
<https://github.com/duhanayan/league-remote-desktop/issues>. La versión vigente de esta política está en
<https://leagueremote.com/privacy.html>.

*League Remote no está respaldado por Riot Games y no refleja los puntos de vista ni las opiniones de Riot Games ni de
nadie que participe oficialmente en la producción o gestión de las propiedades de Riot Games. Riot Games y todas
las propiedades asociadas son marcas comerciales o marcas registradas de Riot Games, Inc.*
