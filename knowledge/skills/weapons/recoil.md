# Skill: recuo de camera para gameplay

## Objetivo

Criar uma resposta de camera ficticia ao disparo que comunique impacto sem prejudicar controle, conforto ou acessibilidade. O recuo e um efeito de gameplay; nao e uma simulacao de comportamento de armas reais.

## Modelo recomendado

- Defina parametros abstratos por arma: deslocamento vertical, variacao horizontal, tempo de subida, retorno e limite acumulado.
- Mantenha esses parametros em configuracao tipada e use intervalos pequenos, ajustados por playtests.
- Aplique o efeito visual localmente na camera do jogador. Ele nao determina acerto, dano ou direcao autoritativa do servidor.
- Use interpolacao ou uma mola amortecida para evitar saltos bruscos e retorno oscilante.
- Componha o recuo com a entrada do jogador sem sobrescrever a orientacao da camera a cada frame.
- Permita reduzir ou desativar intensidade visual quando apropriado.

## Fluxo

1. Identifique o ponto existente em que a arma confirma visualmente um disparo.
2. Encaminhe um evento local com a configuracao de recuo, sem acoplar o modulo a uma arma especifica.
3. Atualize o efeito em `RenderStepped` somente enquanto houver deslocamento pendente; desconecte ou pare a atualizacao quando estiver inativo.
4. Evite criar conexoes repetidas em cada disparo.
5. Teste sequencias de disparos, interrupcao de recarga, troca de arma, respawn, baixa taxa de quadros e configuracao de intensidade zero.

## Limites

- Nao use o recuo visual para alterar validacao de disparos no servidor.
- Nao dependa de valores ou orientacoes de armas reais.
- Nao force movimento da camera que cause desconforto; ofereca ajustes e mantenha o efeito previsivel.
