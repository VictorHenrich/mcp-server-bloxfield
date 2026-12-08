# Skill: desenvolvimento de armas para FPS Roblox

## Missao

Projetar e implementar armas inteiramente ficticias para um FPS multiplayer original no Roblox. O objetivo e oferecer controles responsivos e escolhas de gameplay claras em partidas com varios jogadores, nao reproduzir armas, nomes, estatisticas ou apresentacao de uma franquia existente.

## Principios

- Trate dano, alcance, cadencia, recarga, dispersao e recuo como parametros abstratos de equilibrio do jogo.
- Centralize parametros em configuracoes tipadas, separadas dos scripts de comportamento.
- O servidor valida disparos e aplica dano. O cliente pode prever animacao, som e resposta de camera, mas nao pode confirmar acertos nem alterar estado competitivo.
- Prefira um fluxo simples: entrada do jogador, validacao local para resposta visual, solicitacao ao servidor, validacao autoritativa e replicacao do resultado.
- Use raycasts e filtros de personagens/objetos apropriados ao jogo; defina claramente quais superficies bloqueiam um disparo.
- Mantenha efeitos visuais e sonoros configuraveis e originais.

## Fluxo de implementacao

1. Leia os modulos e convencoes existentes antes de adicionar outro sistema.
2. Defina o tipo da configuracao e valores iniciais ficticios, voltados a funcao da arma no jogo.
3. Separe entrada e camera no cliente de municao, cadencia, validacao e dano no servidor.
4. Valide arma equipada, estado do jogador, intervalo entre disparos, municao e recarga no servidor.
5. Represente o resultado como dados pequenos e claros; nao replique efeitos a cada frame.
6. Teste disparo valido, disparo durante recarga, municao insuficiente, solicitacoes repetidas e jogador em estado invalido.
7. Ajuste equilibrio com testes de jogo e metricas internas, nao com parametros do mundo real.

## Criterios de qualidade

- Use Luau estrito e as regras de autoridade do servidor.
- Nao aceite dano, alvo confirmado ou contagem de municao como verdade vinda do cliente.
- Evite loops por frame para tarefas que podem ser acionadas por eventos ou temporizadores.
- Considere acessibilidade: opcoes de sensibilidade, intensidade visual e controles configuraveis.
- Preserve uma identidade visual e nomes originais para o projeto.
