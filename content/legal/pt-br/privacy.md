# Política de Privacidade

**Kumanda**: controle remoto de League of Legends no celular (app para desktop, app para iOS/Android e interface web)

Data de vigência: **2026-12-07**

*Esta é uma tradução. Se houver diferença em relação à [versão em inglês](../privacy.html), vale a versão em inglês.*

## Resumo

O Kumanda não coleta, vende nem compartilha nenhum dado pessoal. Não há contas, análises,
publicidade, rastreamento nem servidores em nuvem do Kumanda. Os dados do seu jogo ficam entre o seu celular
e o seu próprio computador, na sua rede local.

## Como o Kumanda funciona

- O **app para desktop** roda no seu próprio computador. Ele se comunica com o cliente de League of Legends que está
  aberto no mesmo computador (pela API local do cliente em `127.0.0.1`) e disponibiliza a
  interface do Kumanda na sua rede local.
- O **app para celular** e a **interface web** se conectam diretamente a esse app para desktop pela sua rede
  local (Wi-Fi). Nada passa por servidores operados pelo desenvolvedor.

## Dados que coletamos

**Nenhum.** O desenvolvedor não recebe nenhum dado do Kumanda: nenhum nome, Riot ID, dado de
partida, identificador de dispositivo, estatística de uso ou relatório de falhas.

## Dados processados nos seus próprios dispositivos

Para funcionar, o Kumanda lida com alguns dados localmente. Esses dados nunca saem dos seus dispositivos nem da sua rede,
exceto conforme descrito em "Notificações push" abaixo:

- **Dados do cliente de League** (saguão, seleção de campeões, amigos, chat, informações de partidas) são lidos do
  cliente de League no seu computador e exibidos no seu celular. O app para celular não os armazena além do
  necessário para exibi-los.
- **Chave de acesso:** o pareamento cria uma chave de acesso aleatória que fica armazenada no seu computador (`.kumanda_key`)
  e no seu celular, para que só os seus dispositivos pareados possam controlar o app para desktop.
- **Configurações** como idioma, endereço do computador e predefinições do piloto automático ficam armazenadas localmente
  no seu celular ou computador.
- **Logs de depuração opcionais** (se existirem) são gravados apenas na pasta de dados do Kumanda no seu computador e
  nunca são enviados.

## Conexões com a internet feitas pelo app para desktop

O app para desktop faz algumas solicitações a servidores públicos. Nenhuma delas contém o seu Riot ID, dados do
jogo, chave de acesso ou qualquer outro dado pessoal; como qualquer solicitação na web, elas revelam o seu endereço IP ao
servidor ao qual você se conecta:

- **Atualizações:** o app empacotado consulta o GitHub (`api.github.com`) em busca de uma versão mais nova do Kumanda ao iniciar
  e a cada 2 horas, e a baixa do GitHub. Rodar a partir do código-fonte ou definir
  `KUMANDA_NO_UPDATE=1` desativa isso.
- **Nomes dos modos de jogo:** as traduções oficiais dos nomes dos modos de jogo são baixadas do CommunityDragon
  (`raw.communitydragon.org`), um espelho público dos dados do jogo League of Legends, no idioma do seu
  celular.

O app para celular e a interface web se conectam apenas ao seu próprio computador; as fontes vêm incluídas e as imagens
do jogo vêm do seu computador. A única exceção é o modo demonstração do app para celular, que carrega
imagens de campeões e ícones do CommunityDragon.

## Permissões

- **Câmera:** usada apenas para escanear o código QR de pareamento exibido pelo app para desktop. Nenhuma foto ou vídeo é
  tirado, armazenado ou enviado.
- **Rede local:** usada para encontrar o app para desktop do Kumanda na sua própria rede e se conectar a ele.
- **Notificações (opcional):** usadas para avisar você quando uma partida for encontrada ou quando for a sua vez de
  escolher ou banir. Você pode negar ou revogar essa permissão a qualquer momento.

## Notificações push (opcional, iPhone)

Se você ativar as notificações no iPhone, o app registra um token push da Apple no **seu próprio**
app para desktop. O token fica armazenado apenas no seu computador (na pasta de dados do Kumanda). As notificações
são enviadas do seu computador pelo serviço de notificações push da Apple (APNs), usando uma chave APNs que
**você** fornece. O desenvolvedor não tem acesso ao token nem às notificações. No Android,
as notificações são geradas pelo próprio app; nenhum serviço push é usado. Enquanto as notificações estiverem
ativadas, um serviço em segundo plano mantém aberta a conexão com o seu próprio computador para que o app perceba uma
partida ou a sua vez; ele se conecta apenas ao seu computador.

## Terceiros

O Kumanda não inclui SDKs de terceiros para análises, publicidade ou rastreamento. O Kumanda se comunica
apenas com o cliente de League no seu computador, a Live Client Data API local do jogo, o GitHub e o
CommunityDragon (veja "Conexões com a internet" acima) e (só se você configurar) o Apple APNs. O seu uso de League of Legends é regido pelos termos
e pela política de privacidade da própria Riot Games.

## Crianças

O Kumanda não coleta intencionalmente nenhum dado de ninguém, incluindo crianças.

## Alterações

Se esta política mudar, a versão atualizada será publicada neste endereço com uma nova data de
vigência.

## Contato

Dúvidas ou solicitações: abra uma issue em
<https://github.com/duhanayan/kumanda-server/issues>. A versão atual desta política está em
<https://kumanda.site/privacy.html>.

*O Kumanda não é endossado pela Riot Games e não reflete as visões ou opiniões da Riot Games nem de
qualquer pessoa oficialmente envolvida na produção ou gestão das propriedades da Riot Games. Riot Games e todas
as propriedades associadas são marcas comerciais ou marcas registradas da Riot Games, Inc.*
