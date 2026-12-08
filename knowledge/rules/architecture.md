# Regra: arquitetura do projeto

## Organizacao

- Separe logica de servidor, logica de cliente e dados compartilhados. O cliente cuida de entrada e apresentacao; o servidor valida e atualiza estado autoritativo.
- Agrupe modulos por dominio de gameplay, como combate, objetivos, classes, veiculos e interface, em vez de concentrar toda a logica em scripts globais.
- Mantenha configuracoes de armas, classes e objetivos como dados tipados separados da logica que os consome.
- Use uma camada de servico para regras de dominio e uma camada de controller para conectar eventos/APIs a esses servicos.
- Evite dependencias circulares. Injete dependencias quando um modulo precisar colaborar com outro.

## Roblox e replicacao

- Coloque em `ReplicatedStorage` somente modulos e dados que possam ser vistos pelo cliente.
- Mantenha validacao, calculo de resultados e estado privado no servidor.
- Crie remotes com nomes e responsabilidades claros; documente o formato das mensagens e valide-o no servidor.
- Nao replique continuamente dados que podem ser derivados localmente. Atualize somente o estado necessario para os outros jogadores.
- Considere limites de jogadores, frequencia de eventos e custo de raycasts ao desenhar sistemas usados em partidas grandes.

## Evolucao

- Prefira APIs pequenas e explicitas entre dominios.
- Mantenha compatibilidade de configuracoes quando possivel e rejeite configuracoes invalidas com erros que indiquem o campo incorreto.
- Nao introduza frameworks, singletons globais ou camadas extras sem necessidade concreta.
- Ao alterar uma interface publica, atualize todos os consumidores e testes relacionados na mesma mudanca.
