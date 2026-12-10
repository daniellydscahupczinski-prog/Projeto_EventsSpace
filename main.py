import sqlite3
import customtkinter as ctk
from tkinter import ttk, messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

db_name = "dashboard_crud.db"

class Database:
    def __init__(self, db_name = db_name):
        self.conn = sqlite3.connect(db_name)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.create_tables()
        self.seed_data()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS eventos(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL UNIQUE,
                       descricao TEXT,
                       data TEXT NOT NULL,
                       horario TEXT NOT NULL,
                       local TEXT NOT NULL,
                       capacidade INTEGER NOT NULL
                        )
                       """)
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS participantes(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL,
                       email TEXT NOT NULL,
                       telefone TEXT NOT NULL
                        )
                       """)
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS ingressos(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        id_evento INTEGER NOT NULL,
                        id_participante INTEGER,
                        tipo TEXT NOT NULL,
                        valor REAL NOT NULL,
                        status TEXT NOT NULL DEFAULT 'Disponível',

                        FOREIGN KEY (id_evento) REFERENCES eventos(id),
                        FOREIGN KEY (id_participante) REFERENCES participantes(id)
                        )
                       """)
        self.conn.commit()

    def seed_data(self):
        eventos = [
            ("Neon Festival", "Festival de musica com DJs e atracoes ao vivo.", "2027-03-15", "19:00", "Novo Hamburgo", 500),
            ("Dev Summit 2027", "Evento de tecnologia e desenvolvimento de software.", "2027-04-20", "09:00", "Sao Leopoldo", 300),
            ("Feira Criativa", "Feira de arte, artesanato e empreendedorismo.", "2027-05-10", "14:00", "Novo Hamburgo", 200),
            ("Urban Vibes", "Evento cultural com musica, danca e arte urbana.", "2027-06-05", "18:30", "Porto Alegre", 800)
        ]

        participantes = [
            ("Ana Souza", "ana@email.com", "(51) 99911-1001"),
            ("Bruno Lima", "bruno@email.com", "(51) 99911-1002"),
            ("Carla Mendes", "carla@email.com", "(51) 99911-1003"),
            ("Daniel Rocha", "daniel@email.com", "(51) 99911-1004"),
            ("Eduarda Alves", "eduarda@email.com", "(51) 99911-1005"),
            ("Felipe Costa", "felipe@email.com", "(51) 99911-1006"),
            ("Gabriela Martins", "gabriela@email.com", "(51) 99911-1007"),
            ("Henrique Silva", "henrique@email.com", "(51) 99911-1008"),
            ("Isabela Freitas", "isabela@email.com", "(51) 99911-1009"),
            ("Joao Pereira", "joao@email.com", "(51) 99911-1010")
        ]

        ingressos = [
            (1, "VIP", 150.00, "Vendido"),
            (1, "Pista", 80.00, "Vendido"),
            (2, "VIP", 200.00, "Vendido"),
            (2, "Pista", 100.00, "Vendido"),
            (3, "Camarote", 250.00, "Vendido"),
            (3, "Pista", 120.00, "Vendido"),
            (4, "VIP", 180.00, "Vendido"),
            (4, "Pista", 90.00, "Vendido"),
            (1, "Pista", 80.00, "Disponível"),
            (2, "VIP", 200.00, "Disponível")
        ]

        cursor = self.conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM eventos")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO eventos (nome, descricao, data, horario, local, capacidade) VALUES (?, ?, ?, ?, ?, ?)",
                eventos
            )

        cursor.execute("SELECT COUNT(*) FROM participantes")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO participantes (nome, email, telefone) VALUES (?, ?, ?)",
                participantes
            )

        cursor.execute("SELECT COUNT(*) FROM ingressos")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO ingressos (id_evento, tipo, valor, status) VALUES (?, ?, ?, ?)",
                ingressos
            )

        self.conn.commit()

    # CRUD de eventos
    def listar_eventos(self):
        return self.conn.execute(
            "SELECT id, nome, descricao, data, horario, local, capacidade FROM eventos ORDER BY id"
        ).fetchall()

    def buscar_eventos(self, user_id):
        return self.conn.execute(
            "SELECT id, nome, descricao, data, horario, local, capacidade FROM eventos WHERE id = ?",
            (user_id,)
        ).fetchone()

    def inserir_eventos(self, nome, descricao, data, horario, local, capacidade):
        self.conn.execute(
            "INSERT INTO eventos (nome, descricao, data, horario, local, capacidade) VALUES (?, ?, ?, ?, ?, ?)",
            (nome, descricao, data, horario, local, capacidade)
        )
        self.conn.commit()

    def atualizar_eventos(self, user_id, nome, descricao, data, horario, local, capacidade):
        self.conn.execute(
            "UPDATE eventos SET nome = ?, descricao = ?, data = ?, horario = ?, local = ?, capacidade = ? WHERE id = ?",
            (nome, descricao, data, horario, local, capacidade, user_id)
        )
        self.conn.commit()

    def deletar_eventos(self, user_id):
        self.conn.execute("DELETE FROM eventos WHERE id = ?", (user_id,))
        self.conn.commit()

    # CRUD de Participantes
    def listar_participantes(self):
        return self.conn.execute(
            "SELECT id, nome, email, telefone FROM participantes ORDER BY id"
        ).fetchall()

    def buscar_participantes(self, participantes_id):
        return self.conn.execute(
            "SELECT id, nome, email, telefone FROM participantes WHERE id = ?",
            (participantes_id,)
        ).fetchone()

    def inserir_participantes(self, nome, email, telefone):
        self.conn.execute(
            "INSERT INTO participantes (nome, email, telefone) VALUES (?, ?, ?)",
            (nome, email, telefone)
        )
        self.conn.commit()

    def atualizar_participantes(self, participantes_id, nome, email, telefone):
        self.conn.execute(
            """UPDATE participantes
                SET nome = ?, email = ?, telefone = ?
                WHERE id = ?
            """,
            (nome, email, telefone, participantes_id)
        )
        self.conn.commit()

    def delete_participantes(self, participantes_id):
        self.conn.execute("DELETE FROM participantes WHERE id = ?", (participantes_id,))
        self.conn.commit()

# CRUD De Ingressos
    def listar_ingressos(self):
        return self.conn.execute(
            "SELECT id, id_evento, id_participante, tipo, valor, status FROM ingressos ORDER BY id"
        ).fetchall()

    def buscar_ingressos(self, ingresso_id):
        return self.conn.execute(
            "SELECT id, id_evento, id_participante, tipo, valor, status FROM ingressos WHERE id = ?",
            (ingresso_id,)
        ).fetchone()

    def inserir_ingressos(self, id_evento, id_participante, tipo, valor, status="Disponível"):
        self.conn.execute(
            "INSERT INTO ingressos (id_evento, id_participante, tipo, valor, status) VALUES (?, ?, ?, ?, ?)",
            (id_evento, id_participante, tipo, valor, status)
        )
        self.conn.commit()

    def atualizar_ingressos(self, ingresso_id, id_evento, id_participante, tipo, valor, status):
        self.conn.execute(
            "UPDATE ingressos SET id_evento = ?, id_participante = ?, tipo = ?, valor = ?, status = ? WHERE id = ?",
            (id_evento, id_participante, tipo, valor, status, ingresso_id)
        )
        self.conn.commit()

    def deletar_ingressos(self, ingresso_id):
        self.conn.execute("DELETE FROM ingressos WHERE id = ?", (ingresso_id,))
        self.conn.commit()
class Dashboard(ctk.CTk):
    

    AZUL = "#0B63E5"
    AZUL_ESCURO = "#0850BD"
    CINZA = "#F5F5F5"
    TEXTO = "#111111"
    TEXTO_SUAVE = "#777777"

    def __init__(self):
        super().__init__()
        self.title("EventsSpace")
        self.geometry("900x600")
        self.minsize(850, 560)
        self.configure(fg_color="white")

        self.db = Database()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.criar_topo()
        self.area = ctk.CTkFrame(self, fg_color="white")
        self.area.grid(row=1, column=0, sticky="nsew", padx=40, pady=(10, 20))
        self.mostrar_inicio()

        self.protocol("WM_DELETE_WINDOW", self.ao_fechar)

    def criar_botao(self, master, texto, comando, largura=120):
        return ctk.CTkButton(
            master, text=texto, command=comando, width=largura, corner_radius=20,fg_color=self.AZUL, hover_color=self.AZUL_ESCURO
        )
    
    def criar_topo(self):
        topo = ctk.CTkFrame(self, fg_color=self.CINZA, corner_radius=25, height=56)
        topo.grid(row=0, column=0, sticky="ew", padx=40, pady=(20, 10))

        ctk.CTkButton(
            topo, text="📅  EVENTSSPACE", command=self.mostrar_inicio,
            fg_color="transparent", hover_color="#EAEAEA", text_color=self.TEXTO,
            font=("Poppins", 14, "bold")
        ).pack(side="left", padx=15, pady=12)

        for nome in ("Ingressos", "Participantes", "Eventos"):
            self.criar_botao(
                topo, nome, lambda n=nome: self.mostrar_tela(n)
            ).pack(side="right", padx=12, pady=12)

    def limpar_area(self):
        for widget in self.area.winfo_children():
            widget.destroy()

    def contar(self, sql):
        return self.db.conn.execute(sql).fetchone()[0]

    def mostrar_inicio(self):
        self.limpar_area()

        ctk.CTkLabel(
            self.area, text="Dashboard EventsSpace",
            font=("Poppins", 30, "bold"), text_color=self.TEXTO
        ).pack(anchor="w")
        ctk.CTkLabel(
            self.area, text="Gerenciamento de eventos", text_color=self.TEXTO_SUAVE  
        ).pack(anchor="w", pady=(0, 15))

        cards = ctk.CTkFrame(self.area, fg_color="white")
        cards.pack(fill="x")

        dados = [
            ("Eventos Cadastrados", "SELECT COUNT(*) FROM eventos"),
            ("Participantes", "SELECT COUNT(*) FROM participantes"),
            ("Ingressos Vendidos", "SELECT COUNT(*) FROM ingressos WHERE status = 'Vendido'"),
            ("Ingressos Disponíveis", "SELECT COUNT(*) FROM ingressos WHERE status = 'Disponível'")
        ]

        for coluna, (titulo, sql) in enumerate(dados):
            destaque = coluna == 0
            cards.grid_columnconfigure(coluna, weight=1, uniform="card")
            card = ctk.CTkFrame(
                cards, corner_radius=10, fg_color=self.AZUL if destaque else self.CINZA
            )
            card.grid(row=0, column=coluna, sticky="nsew", padx=(0 if coluna == 0 else 10, 0))
            ctk.CTkLabel(
                card, text=titulo,
                text_color="white" if destaque else self.TEXTO_SUAVE
            ).pack(anchor="w", padx=15, pady=(12, 0))
            ctk.CTkLabel(
                card, text=f"{self.contar(sql):,}", font=("Poppins", 24, "bold"),
                text_color="white" if destaque else self.AZUL
            ).pack(anchor="w", padx=15, pady=(0, 12))

        proximos = ctk.CTkFrame(self.area, fg_color=self.CINZA, corner_radius=10, width=480)
        proximos.pack(anchor="w", pady=20, ipadx=10, ipady=10)

        ctk.CTkLabel(
            proximos, text="Próximos Eventos:", text_color=self.TEXTO_SUAVE, width=440, anchor="w"
        ).pack(anchor="w", padx=15, pady=(10, 5))

        eventos = self.db.conn.execute(
            "SELECT nome FROM eventos WHERE data >= date('now', 'localtime') ORDER BY data, horario LIMIT 4"
        ).fetchall()

        for (nome,) in eventos or [("Nenhum evento agendado",)]:
            ctk.CTkLabel(
                proximos, text=nome, font=("Poppins", 13, "bold"), text_color=self.TEXTO
            ).pack(anchor="w", padx=15)

        self.criar_botao(self.area, "Sair", self.ao_fechar, 80).pack(side="bottom", anchor="e")

    def mostrar_tela(self, nome):
        self.limpar_area()
        ctk.CTkLabel(
            self.area, text=nome, font=("poppins", 30, "bold"), text_color=self.TEXTO
        ).pack(anchor="w")

    def ao_fechar(self):
        self.db.conn.close()
        self.destroy()

if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()