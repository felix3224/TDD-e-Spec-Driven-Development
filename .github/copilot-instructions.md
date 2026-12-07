# Instruções para o assistente

Projeto: núcleo de domínio de torneios de xadrez (Python, uv, pytest, arquitetura hexagonal).
Siga o README.md. Documentação em `docs/`, em português.

## Regras
- Não implemente funcionalidades que ainda não foram especificadas.
- Não implemente regras de negócio sem testes correspondentes.
- Nunca modifique um teste só para fazer o código passar. Se achar que o teste está errado, explique o motivo e peça minha aprovação antes de alterar.
- Quando houver ambiguidade, liste-a e pergunte. Não decida sozinho.
- Prefira soluções simples e verificáveis.
- O domínio (`src/torneio/dominio`) não pode importar frameworks externos.
- Em testes de erro, use exceções específicas (`pytest.raises(ValueError)`), nunca `Exception`.
- Execute somente o ciclo/etapa que eu pedir.