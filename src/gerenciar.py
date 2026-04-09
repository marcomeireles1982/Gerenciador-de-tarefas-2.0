from rich.table import Table
from rich.console import Console
import sqlite3

class Task:
    def __init__(self, id, tarefa):
        self.id = id
        self.tarefa = tarefa
    
    def getId(self):
        return self.id

    def getTarefa(self):
        return self.tarefa
    

class Gerenciar(Task):
    def __init__(self, horas, id, tarefa):
        super().__init__(id, tarefa)
        # conexão com row_factory habilitado
        self.con = sqlite3.connect('task.db')
        self.con.row_factory = sqlite3.Row
        self.cur = self.con.cursor()

        # criação da tabela com tipos e chave primária
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                horas TEXT,
                tarefa TEXT
            )
        """)

        # inserção inicial (sem passar id, pois é autoincremento)
        self.cur.execute(
            "INSERT INTO tarefas (horas, tarefa) VALUES (?, ?)",
            (horas, tarefa)
        )
        self.con.commit()
        
    def add_Task(self, horas, tarefa):
        self.cur.execute(
            "INSERT INTO tarefas (horas, tarefa) VALUES (?, ?)",
            (horas, tarefa)
        )
        self.con.commit()
        
    def show_List(self):
        table = Table(title='Lista de Tarefas')
        table.add_column("Id", style="magenta")
        table.add_column("Horas", style="magenta")
        table.add_column("Tarefa", style="magenta")

        res = self.cur.execute("SELECT id, horas, tarefa FROM tarefas")
        linhas = res.fetchall()
        for li in linhas:
            table.add_row(str(li['id']), str(li['horas']), str(li['tarefa']))

        console = Console()
        console.print(table)
        
    def remove_Task(self, id):
        self.cur.execute("DELETE FROM tarefas WHERE id = ?", (id,))
        self.con.commit()
        return True