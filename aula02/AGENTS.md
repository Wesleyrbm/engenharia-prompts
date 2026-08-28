# Projeto — Agente Aula

## Objetivo
Projeto de laboratório da disciplina para praticar o uso do OpenCode, Git, testes e desenvolvimento orientado por especificações.

## Stack
- Python 3.12 ou superior
- pytest
- Git
- OpenCode

## Convenções
- Usar nomes claros e consistentes.
- Separar responsabilidades em módulos quando necessário.
- Toda funcionalidade principal deve ter teste.
- Não adicionar dependências externas sem necessidade.
- Revisar alterações antes de fazer commit.

## Comandos
- Criar ambiente virtual: `python3 -m venv .venv`
- Ativar ambiente virtual: `source .venv/bin/activate`
- Rodar testes: `pytest -q`
- Ver alterações: `git diff`
- Ver status do repositório: `git status`

## Nunca
- Não versionar `.env`.
- Não versionar `.venv/`.
- Não colocar chaves de API no código.
- Não alterar arquivos fora deste projeto.
- Não considerar uma tarefa concluída se os testes falharem.