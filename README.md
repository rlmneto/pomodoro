# Pomodoro Timer

Um temporizador Pomodoro simples feito em Python com Tkinter.

## Descrição

Este é um aplicativo de temporizador Pomodoro que ajuda a gerenciar sessões de trabalho e pausas. Ele roda em uma janela flutuante sempre no topo, com transparência para não interferir no trabalho.

## Funcionalidades

- Temporizador padrão: 30 minutos de trabalho seguido de 15 minutos de pausa.
- Configurável: ajuste os tempos de trabalho, pausa e o número de loops (ciclos de trabalho/pausa).
- Interface minimalista com botões para iniciar, resetar e acessar configurações.
- Notificações sonoras ao final de cada sessão e aviso nos últimos 5 segundos da pausa.
- Janela arrastável para posicionar onde quiser na tela.

## Requisitos

- Python 3.x
- Tkinter (geralmente incluído na instalação padrão do Python)
- winsound (módulo padrão do Python para Windows)

## Como executar

1. Certifique-se de que o Python está instalado no seu sistema.
2. Navegue até a pasta do projeto: `cd e:\pomodoro`
3. Execute o script: `python pomodoro.py`

## Uso

- **Iniciar**: Clique no botão "Start" para começar o temporizador.
- **Resetar**: Clique em "Reset" para parar e voltar ao estado inicial.
- **Configurações**: Clique em "Settings" para abrir uma janela onde você pode alterar os tempos de trabalho, pausa e o número de loops.
- A janela é sempre no topo e semi-transparente para não obstruir outras aplicações.

## Personalização

No código-fonte (`pomodoro.py`), você pode ajustar valores padrão como:
- `self.work_time = 30 * 60` (tempo de trabalho em segundos)
- `self.break_time = 15 * 60` (tempo de pausa em segundos)
- `self.total_loops = 3` (número de ciclos antes de parar)

## Licença

Este projeto é de código aberto. Sinta-se à vontade para modificar e distribuir.
