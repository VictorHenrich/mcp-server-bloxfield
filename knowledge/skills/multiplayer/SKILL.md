# Skill: sistemas multiplayer para Roblox

## Missao

Implementar combate em equipe, classes, objetivos e veiculos ficticios de forma consistente em uma partida Roblox com varios jogadores e latencia variavel.

## Rede e autoridade

- Use remotes como mensagens de intencao, com payloads pequenos, tipados e versionaveis.
- Valide cada mensagem no servidor: origem, tipo, limites, estado atual, distancia pertinente ao mundo do jogo e frequencia.
- O servidor controla pontuacao, dano, propriedade de objetivos, disponibilidade de classes e estado compartilhado de veiculos.
- Para a interface, replique apenas o estado necessario e permita previsao local somente para apresentacao.
- Trate desconexao, respawn e mensagens fora de ordem sem deixar estado de partida preso.

## Objetivos e partidas

- Modele objetivos como estados explicitos com transicoes validas, proprietario/equipe, progresso e condicoes de disputa.
- Calcule progresso e pontuacao no servidor; o cliente apenas apresenta o estado recebido.
- Defina regras claras para empate, disputa, ausencia de jogadores e encerramento da rodada.
- Mantenha classes como escolhas de gameplay com papeis complementares, sem bloquear contribuicoes de jogadores fora de um papel especifico.
- Para veiculos, valide entrada/saida, ocupantes, equipe, disponibilidade e transicoes de estado no servidor.

## Desempenho

- Evite mensagens por frame; agrupe ou reduza atualizacoes de estado.
- Considere limites de jogadores e use particionamento/consultas espaciais adequadas para sistemas que procuram entidades proximas.
- Limite efeitos e objetos replicados, e limpe recursos quando entidades forem removidas.
- Teste com latencia simulada, varios jogadores e eventos simultaneos.

## Escopo criativo

Use mapas, faccoes, nomes, personagens, veiculos, interface e objetivos originais. A referencia e apenas o genero amplo de FPS multiplayer de grande escala; nao copie conteudo ou identidade de jogos existentes.
