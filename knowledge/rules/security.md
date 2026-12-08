# Regra: autoridade do servidor

## Objetivo

O servidor e a fonte de verdade para estado compartilhado e resultados de gameplay. O cliente pode solicitar uma acao e apresentar efeitos visuais, mas nao decide resultados competitivos.

## Requisitos

- Trate todo argumento recebido por `RemoteEvent` ou `RemoteFunction` como entrada nao confiavel.
- Valide no servidor identidade, estado do jogador, tipo e limites dos argumentos, frequencia da solicitacao e se a acao e permitida naquele momento.
- Para disparos, o cliente envia apenas a solicitacao e os dados minimos de intencao. O servidor valida arma equipada, municao, cadencia, recarga, estado do personagem e geometria da acao antes de aplicar dano.
- O servidor calcula dano, eliminacoes, pontuacao, captura de objetivos, recompensas e estado de veiculos.
- Nao aceite do cliente valores finais de dano, municao, pontuacao, velocidade ou propriedade de um objetivo.
- Aplique limites de frequencia por jogador e rejeite solicitacoes duplicadas, atrasadas ou incompatíveis com o estado atual.
- Mantenha efeitos de camera, animacoes e previsao visual no cliente; confirme ou corrija o estado compartilhado com dados do servidor.
- Registre falhas relevantes de validacao sem incluir dados pessoais ou inundar logs.

## Escopo

Estas regras tratam de seguranca de software e integridade de uma simulacao de jogo. Todas as armas, danos e taticas devem permanecer ficticios e definidos para equilibrio de gameplay; nao use instrucoes ou parametros destinados a armas reais.
