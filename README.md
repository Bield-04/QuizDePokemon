# Quiz de Pokémon

Um quiz simples de terminal sobre Pokémon, feito em Python, para praticar lógica de programação.

> 🚧 Projeto em desenvolvimento: **em breve irei colocar mais questões**.

## Como funciona

O programa exibe perguntas de múltipla escolha no terminal. Para responder, digite a letra da alternativa (`a`, `b`, `c` ou `d`) e pressione Enter.

- Resposta correta: exibe uma mensagem de acerto e avança.
- Resposta incorreta: exibe uma mensagem e avança.
- Entrada inválida: pede para responder novamente.

## Requisitos

- Python 3

## Como executar

No diretório do projeto, rode:

```bash
python quiz.py
```

(Em alguns sistemas, use `python3 quiz.py`.)

## Estrutura do projeto

- `quiz.py` — fluxo principal do quiz (exibe as perguntas e chama as validações).
- `escolhas.py` — funções que leem a resposta do usuário e verificam se está correta.

## Próximos passos

- [ ] Adicionar mais questões
- [ ] Melhorar a organização e a pontuação do quiz
