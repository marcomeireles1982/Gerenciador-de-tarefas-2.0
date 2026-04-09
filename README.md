# Gerenciador de Tarefas com SQLite ⏰

Um gerenciador de tarefas simples em **Python**, que utiliza:
- **SQLite** para persistência dos dados
- **Rich** para exibição estilizada no terminal

Permite adicionar, remover e listar tarefas com horários definidos, armazenando tudo em banco de dados.

---

## 🚀 Funcionalidades
- Adicionar novas tarefas com horário e descrição.
- Remover tarefas pelo ID.
- Exibir todas as tarefas em uma tabela estilizada.
- Persistência automática em banco de dados SQLite.

---

## 📦 Tecnologias utilizadas
- **Python 3**
- [Rich](https://github.com/Textualize/rich)
- **SQLite3** (já incluso no Python)

---

## 📖 Exemplo de uso

```python
from gerenciar import Gerenciar

# Criando o gerenciador com uma tarefa inicial
ger = Gerenciar('05:30', 1, 'Despertar e tomar banho')

# Adicionando tarefas
ger.add_Task('06:30', 'Sair para o trabalho')
ger.add_Task('07:30', 'Chegar ao trabalho')
ger.add_Task('08:00', 'Bater o cartão e preparar a mesa')

# Exibindo lista
ger.show_List()

# Removendo tarefa
ger.remove_Task(3)
ger.show_List()

┏━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Id  ┃ Horas  ┃ Tarefa                       ┃
┡━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ 1   │ 05:30  │ Despertar e tomar banho      │
│ 2   │ 06:30  │ Sair para o trabalho         │
│ 3   │ 07:30  │ Chegar ao trabalho           │
│ 4   │ 08:00  │ Bater o cartão e preparar... │
└━━━━━┴━━━━━━━━┴━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┘

git clone https://github.com/seu-usuario/gerenciador-tarefas-sqlite.git
cd gerenciador-tarefas-sqlite
pip install rich

📝 Licença
Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar.