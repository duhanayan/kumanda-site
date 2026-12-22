# Política de Privacidade

**League Remote**: controle remoto de League of Legends no celular (app para desktop e app para iOS/Android)

Data de vigência: **2026-12-19**

*Esta é uma tradução. Se houver diferença em relação à [versão em inglês](../privacy.html), vale a versão em inglês.*

## Resumo

O League Remote não vende nem compartilha dados pessoais. Não há contas nem publicidade. Os dados do
seu jogo ficam entre o seu celular e o seu próprio computador, na sua rede local. As notificações
opcionais do iPhone passam por um pequeno retransmissor que não armazena nada (veja "Notificações
push" abaixo), os apps enviam relatórios de diagnóstico e o app para celular envia estatísticas de
uso anônimas pelo Google Analytics for Firebase. Nenhum dos dois contém Riot ID, chat, amigos nem
outros dados pessoais, e ambos podem ser desativados a qualquer momento (veja "Relatórios de
diagnóstico" e "Estatísticas de uso" abaixo).

## Como o League Remote funciona

- O **app para desktop** roda no seu próprio computador. Ele se comunica com o cliente de League of Legends que está
  aberto no mesmo computador (pela API local do cliente em `127.0.0.1`) e disponibiliza a
  interface do League Remote na sua rede local.
- O **app para celular** se conecta diretamente a esse app para desktop pela
  sua rede local (Wi-Fi). Nada passa por servidores operados pelo desenvolvedor, exceto as
  notificações opcionais do iPhone (veja "Notificações push" abaixo).

## Dados que coletamos

**Apenas relatórios de diagnóstico e estatísticas de uso anônimas.** O desenvolvedor não coleta
nomes, Riot IDs, histórico de partidas, amigos nem chat. Ambos são descritos em "Relatórios de
diagnóstico" e "Estatísticas de uso" abaixo. O retransmissor de notificações descrito abaixo apenas
repassa mensagens para a Apple e não guarda nada.

## Dados processados nos seus próprios dispositivos

Para funcionar, o League Remote lida com alguns dados localmente. Esses dados nunca saem dos seus dispositivos nem da sua rede,
exceto conforme descrito em "Notificações push" abaixo:

- **Dados do cliente de League** (saguão, seleção de campeões, amigos, chat, informações de partidas) são lidos do
  cliente de League no seu computador e exibidos no seu celular. O app para celular não os armazena além do
  necessário para exibi-los.
- **Chave de acesso:** o pareamento cria uma chave de acesso aleatória que fica armazenada no seu computador (`.kumanda_key`)
  e no seu celular, para que só os seus dispositivos pareados possam controlar o app para desktop.
- **Configurações** como idioma, endereço do computador e predefinições do piloto automático ficam armazenadas localmente
  no seu celular ou computador.
- **Logs de depuração opcionais** (se existirem) são gravados apenas na pasta de dados do League Remote no seu computador e
  nunca são enviados.

## Conexões com a internet feitas pelo app para desktop

O app para desktop faz algumas solicitações a servidores públicos. Nenhuma delas contém o seu Riot ID, dados do
jogo, chave de acesso ou qualquer outro dado pessoal; como qualquer solicitação na web, elas revelam o seu endereço IP ao
servidor ao qual você se conecta:

- **Atualizações:** o app empacotado consulta o GitHub (`api.github.com`) em busca de uma versão mais nova do League Remote ao iniciar
  e a cada 2 horas, e a baixa do GitHub. Rodar a partir do código-fonte ou definir
  `KUMANDA_NO_UPDATE=1` desativa isso.
- **Nomes dos modos de jogo:** as traduções oficiais dos nomes dos modos de jogo são baixadas do CommunityDragon
  (`raw.communitydragon.org`), um espelho público dos dados do jogo League of Legends, no idioma do seu
  celular.

O app para celular se conecta apenas ao seu próprio computador; as fontes vêm incluídas e as imagens
do jogo vêm do seu computador. A única exceção é o modo demonstração do app para celular, que carrega
imagens de campeões e ícones do CommunityDragon.

## Relatórios de diagnóstico

Para encontrar e corrigir erros e pontos de lentidão, o app para celular e o app para desktop enviam
relatórios de diagnóstico ao servidor de relatórios do desenvolvedor (`reports.leagueremote.com`). A
Cloudflare o hospeda como prestadora de serviços e pode processar os dados fora do seu país.

- **O que é enviado:** relatórios de erro (o tipo de erro, em que ponto do código do app ele
  ocorreu, a tela em que você estava e as linhas de log recentes do app) e resumos de desempenho (a
  fluidez das telas, bateria e aquecimento, velocidade, uso de memória), junto com a versão do app,
  o sistema operacional, o modelo do dispositivo e um ID de instalação aleatório que não está
  vinculado a você nem à sua conta Riot.
- **O que nunca é enviado:** Riot IDs, nomes de jogadores, amigos, chat, detalhes de partidas, a sua
  chave de acesso, senhas ou endereços de e-mail. O seu endereço IP não é armazenado.
- **Finalidade e base legal:** manter os apps funcionando e rápidos, o que constitui interesse
  legítimo do desenvolvedor (GDPR da UE, KVKK da Turquia). Os relatórios não são usados para
  publicidade nem para criação de perfis e não são vendidos nem compartilhados.
- **Por quanto tempo:** os relatórios são excluídos automaticamente após no máximo 180 dias.
- **Como desativar:** há uma chave para os relatórios de erro e outra para as estatísticas de
  desempenho, no app para celular em **Perfil → Diagnóstico** e na janela do app para desktop em
  **Diagnóstico**. Desligar uma chave interrompe o envio imediatamente.

## Estatísticas de uso (app para celular)

Para saber quais recursos são usados e onde o app é difícil de usar, o app para celular envia
estatísticas de uso anônimas ao Google Analytics for Firebase (o Google atua como prestador de
serviços e pode processar os dados fora do seu país).

- **O que é enviado:** quais telas e abas você abre e por quanto tempo, quais botões e comandos você
  usa (por exemplo "Encontrar Partida", "Confirmar", "Parear"), o modo de jogo e os IDs de campeões
  envolvidos, códigos de erro, contagens e durações, junto com a versão do app, o sistema
  operacional, o modelo do dispositivo, o idioma, o país aproximado (que o Google deduz do endereço
  IP, sem armazená-lo) e um ID de instância do app aleatório que não está vinculado a você nem à sua
  conta Riot.
- **O que nunca é enviado:** Riot IDs, nomes de jogadores ou de amigos, texto do chat, IDs de conta,
  o nome ou o endereço do computador, a sua chave de acesso, senhas ou endereços de e-mail. O ID de
  publicidade não é coletado, e os dados não são usados para publicidade, rastreamento entre apps
  nem criação de perfis.
- **Finalidade e base legal:** melhorar o app, o que constitui interesse legítimo do desenvolvedor
  (GDPR da UE, KVKK da Turquia).
- **Por quanto tempo:** o Google guarda os dados de eventos por 2 meses.
- **Como desativar:** no app para celular em **Perfil → Diagnóstico → Compartilhar estatísticas de
  uso**. Desligar interrompe o envio imediatamente. No modo demo, só é registrado que ele foi
  iniciado e encerrado.

## Permissões

- **Câmera:** usada apenas para escanear o código QR de pareamento exibido pelo app para desktop. Nenhuma foto ou vídeo é
  tirado, armazenado ou enviado.
- **Rede local:** usada para encontrar o app para desktop do League Remote na sua própria rede e se conectar a ele.
- **Notificações (opcional):** usadas para avisar você quando uma partida for encontrada ou quando for a sua vez de
  escolher ou banir. Você pode negar ou revogar essa permissão a qualquer momento.

## Notificações push (opcional, iPhone)

Se você ativar as notificações no iPhone, o app registra tokens push da Apple no **seu próprio** app
para desktop. Os tokens ficam armazenados apenas no seu computador (na pasta de dados do League Remote).
Quando uma partida é encontrada, quando é a sua vez ou quando a Atividade ao Vivo da tela bloqueada
muda, o seu computador envia uma solicitação curta ao retransmissor push do League Remote
(`push.leagueremote.com`), que a encaminha ao serviço de notificações push da Apple (APNs). A Apple
exige que a chave de envio fique com o desenvolvedor, e é por isso que o retransmissor existe.

Cada solicitação ao retransmissor contém apenas: o token push, o evento (por exemplo "partida
encontrada" ou "sua vez"), o nome da fila, o nome do campeão que você escolheu, a fase e o seu
cronômetro, e o endereço do seu computador na rede local (para que tocar na notificação abra o
computador certo). Ela não contém o seu Riot ID, nome de invocador, chat, amigos nem histórico de
partidas. Os textos das notificações são frases fixas incluídas no app.

O retransmissor não guarda estado: ele não armazena nem registra as solicitações e não guarda nada
depois de repassar a notificação à Apple. Ele roda no Cloudflare Workers, cuja plataforma pode manter logs
técnicos padrão (como endereços IP) de acordo com a política de privacidade dela. Se você configurar
a sua própria chave APNs no seu computador, as notificações vão diretamente do seu computador para a
Apple e o retransmissor não é usado. Desativar as notificações no app ou definir
`KUMANDA_PUSH_RELAY=off` interrompe todas as solicitações ao retransmissor. No Android, as
notificações são geradas pelo próprio app; nenhum serviço push é usado. Enquanto as notificações
estiverem ativadas, um serviço em segundo plano mantém aberta a conexão com o seu próprio computador
para que o app perceba uma partida ou a sua vez; ele se conecta apenas ao seu computador.

## Terceiros

O League Remote não inclui SDKs de publicidade ou de rastreamento entre apps. O app para celular
inclui o Google Analytics for Firebase para estatísticas de uso anônimas (veja "Estatísticas de uso"
acima). Além do cliente de League no seu computador e da Live Client Data API local do jogo, ele se
comunica com o GitHub e o CommunityDragon (veja "Conexões com a internet" acima), com o servidor de
relatórios do desenvolvedor (hospedado na Cloudflare), com o Google Analytics for Firebase e, se
você ativar as notificações do iPhone, com o retransmissor push do League Remote (hospedado no
Cloudflare Workers) e o Apple APNs. O seu uso de League of Legends é regido pelos termos e pela
política de privacidade da própria Riot Games.

## Crianças

O League Remote não é direcionado a crianças e não coleta intencionalmente dados pessoais delas.

## Alterações

Se esta política mudar, a versão atualizada será publicada neste endereço com uma nova data de
vigência.

## Contato

Dúvidas ou solicitações: abra uma issue em
<https://github.com/duhanayan/league-remote-desktop/issues>. A versão atual desta política está em
<https://leagueremote.com/privacy.html>.

*O League Remote não é endossado pela Riot Games e não reflete as visões ou opiniões da Riot Games nem de
qualquer pessoa oficialmente envolvida na produção ou gestão das propriedades da Riot Games. Riot Games e todas
as propriedades associadas são marcas comerciais ou marcas registradas da Riot Games, Inc.*
