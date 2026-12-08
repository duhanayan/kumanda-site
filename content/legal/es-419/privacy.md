# Política de privacidad

**Kumanda**: control remoto para League of Legends desde el celular (app de escritorio, app para iOS/Android e interfaz web)

Fecha de entrada en vigor: **2026-12-07**

*Esta es una traducción. Si difiere de la [versión en inglés](../privacy.html), prevalece la versión en inglés.*

## Resumen

Kumanda no recopila, vende ni comparte ningún dato personal. No hay cuentas, ni analíticas,
ni publicidad, ni rastreo, ni servidores en la nube de Kumanda. Los datos de tu juego se quedan entre tu celular
y tu propia computadora, en tu red local.

## Cómo funciona Kumanda

- La **app de escritorio** se ejecuta en tu propia computadora. Se comunica con el cliente de League of Legends que
  está abierto en esa misma computadora (a través de la API local del cliente en `127.0.0.1`) y ofrece la
  interfaz de Kumanda en tu red local.
- La **app para celular** y la **interfaz web** se conectan directamente a esa app de escritorio a través de tu red
  local (Wi-Fi). Nada pasa por servidores operados por el desarrollador.

## Datos que recopilamos

**Ninguno.** El desarrollador no recibe ningún dato de Kumanda: ni nombres, ni Riot IDs, ni datos de
partidas, ni identificadores de dispositivos, ni estadísticas de uso, ni informes de fallos.

## Datos procesados en tus propios dispositivos

Para funcionar, Kumanda maneja algunos datos de forma local. Estos datos nunca salen de tus dispositivos ni de tu red,
salvo lo que se describe más abajo en "Notificaciones push":

- **Datos del cliente de League** (sala, selección de campeones, amigos, chat, información de partidas) se leen del
  cliente de League en tu computadora y se muestran en tu celular. La app para celular no los guarda más allá de
  lo necesario para mostrarlos.
- **Clave de acceso:** al vincular se crea una clave de acceso aleatoria que se guarda en tu computadora (`.kumanda_key`)
  y en tu celular, para que solo tus dispositivos vinculados puedan controlar la app de escritorio.
- **Ajustes** como el idioma, la dirección de la computadora y los preajustes del piloto automático se guardan localmente
  en tu celular o en tu computadora.
- **Registros de depuración opcionales** (si existen) se escriben solo en la carpeta de datos de Kumanda de tu computadora y
  nunca se suben.

## Conexiones a internet que hace la app de escritorio

La app de escritorio hace algunas solicitudes a servidores públicos. Ninguna contiene tu Riot ID, datos del
juego, clave de acceso ni ningún otro dato personal; como cualquier solicitud web, revelan tu dirección IP al
servidor al que te conectas:

- **Actualizaciones:** la app empaquetada consulta GitHub (`api.github.com`) para buscar una versión más nueva de Kumanda al iniciar
  y cada 2 horas, y la descarga desde GitHub. Ejecutarla desde el código fuente o definir
  `KUMANDA_NO_UPDATE=1` desactiva esto.
- **Nombres de modos de juego:** las traducciones oficiales de los nombres de modos de juego se descargan de CommunityDragon
  (`raw.communitydragon.org`), un espejo público de los datos del juego League of Legends, en el idioma de tu
  celular.

La app para celular y la interfaz web se conectan solo a tu propia computadora; las fuentes vienen incluidas y las imágenes
del juego provienen de tu computadora. La única excepción es el modo demo de la app para celular, que carga
imágenes de campeones e íconos desde CommunityDragon.

## Permisos

- **Cámara:** se usa solo para escanear el código QR de vinculación que muestra la app de escritorio. No se toman,
  guardan ni envían fotos ni videos.
- **Red local:** se usa para encontrar la app de escritorio de Kumanda en tu propia red y conectarse a ella.
- **Notificaciones (opcional):** se usan para avisarte cuando se encuentra una partida o cuando te toca
  elegir o vetar. Puedes rechazar o revocar este permiso en cualquier momento.

## Notificaciones push (opcional, iPhone)

Si activas las notificaciones en iPhone, la app registra un token push de Apple en **tu propia**
app de escritorio. El token se guarda solo en tu computadora (en la carpeta de datos de Kumanda). Las notificaciones
se envían desde tu computadora a través del servicio de notificaciones push de Apple (APNs), usando una clave de APNs que
proporcionas **tú**. El desarrollador no tiene acceso al token ni a las notificaciones. En Android,
las notificaciones las genera la propia app; no se usa ningún servicio push. Mientras las notificaciones estén
activadas, un servicio en segundo plano mantiene abierta la conexión con tu propia computadora para que la app pueda detectar una
partida o tu turno; se conecta solo a tu computadora.

## Terceros

Kumanda no incluye SDK de terceros de analíticas, publicidad ni rastreo. Kumanda se comunica
solo con el cliente de League en tu computadora, la Live Client Data API local del juego, GitHub y
CommunityDragon (consulta "Conexiones a internet" más arriba) y (solo si lo configuras) Apple APNs. Tu uso de League of Legends se rige por los términos
y la política de privacidad propios de Riot Games.

## Menores

Kumanda no recopila a sabiendas ningún dato de nadie, incluidos los menores.

## Cambios

Si esta política cambia, la versión actualizada se publicará en esta dirección con una nueva fecha de entrada
en vigor.

## Contacto

Preguntas o solicitudes: abre un issue en
<https://github.com/duhanayan/kumanda-server/issues>. La versión vigente de esta política está en
<https://kumanda.site/privacy.html>.

*Kumanda no está respaldado por Riot Games y no refleja los puntos de vista ni las opiniones de Riot Games ni de
nadie que participe oficialmente en la producción o gestión de las propiedades de Riot Games. Riot Games y todas
las propiedades asociadas son marcas comerciales o marcas registradas de Riot Games, Inc.*
