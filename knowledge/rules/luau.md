# Regra: Luau estrito

## Objetivo

Manter o codigo Luau previsivel, legivel e facil de validar em um projeto Roblox multiplayer.

## Requisitos

- Inicie os scripts Luau com `--!strict`.
- Declare tipos para APIs publicas, parametros, retornos e tabelas de configuracao.
- Prefira tipos especificos, unions e tipos exportados a `any`. Use `any` somente quando uma API externa nao puder ser tipada, e mantenha essa fronteira pequena.
- Modele configuracoes como tipos de dados; valide valores carregados antes de usa-los.
- Trate valores opcionais explicitamente, especialmente resultados de `FindFirstChild`, `WaitForChild` e buscas no mundo.
- Use nomes que expressem a intencao e mantenha funcoes curtas, com uma responsabilidade clara.
- Reutilize tipos e modulos existentes em vez de duplicar definicoes.

## Roblox

- Use `--!strict` tambem em scripts de servidor e de cliente.
- Verifique as classes de Instances antes de acessar membros que dependem de uma classe especifica.
- Nao presuma que uma Instance ainda existe depois de uma espera, evento ou chamada que possa ceder execucao.
- Prefira APIs e tipos oficiais do Roblox; nao esconda erros de tipo com casts indiscriminados.

## Validacao

- Corrija erros novos de tipo antes de concluir uma mudanca.
- Para mudancas de gameplay, valide tanto os casos normais quanto dados ausentes, expirados ou fora do intervalo permitido.
