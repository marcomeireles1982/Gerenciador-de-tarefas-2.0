## 🧪 Script de Testes (`tests/test_gerenciar.py`)

import unittest
import sqlite3
from gerenciar import Gerenciar

class TestGerenciar(unittest.TestCase):
    def setUp(self):
        # Usa um banco de dados temporário em memória para testes
        self.ger = Gerenciar("06:00", 1, "Acordar e tomar café")
        self.ger.con = sqlite3.connect(":memory:")
        self.ger.con.row_factory = sqlite3.Row
        self.ger.cur = self.ger.con.cursor()
        self.ger.cur.execute("""
            CREATE TABLE tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                horas TEXT,
                tarefa TEXT
            )
        """)
        self.ger.con.commit()
        # Inserindo tarefa inicial
        self.ger.add_Task("06:00", "Acordar e tomar café")

    def test_add_task(self):
        self.ger.add_Task("07:00", "Tomar café da manhã")
        res = self.ger.cur.execute("SELECT * FROM tarefas").fetchall()
        self.assertEqual(len(res), 2)
        self.assertEqual(res[-1]["tarefa"], "Tomar café da manhã")

    def test_remove_task(self):
        self.ger.add_Task("08:00", "Ir ao trabalho")
        self.ger.remove_Task(2)
        res = self.ger.cur.execute("SELECT * FROM tarefas").fetchall()
        tarefas = [r["tarefa"] for r in res]
        self.assertNotIn("Ir ao trabalho", tarefas)

    def test_show_list(self):
        # Apenas garante que não gera erro
        try:
            self.ger.show_List()
        except Exception as e:
            self.fail(f"show_List gerou exceção: {e}")

if __name__ == "__main__":
    unittest.main()
