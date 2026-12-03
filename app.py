import os, sys, sqlite3, datetime as dt
from pathlib import Path
import webview

BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
DB = Path(os.environ.get("TICKETS_DB") or Path.home() / "Documents" / "TicketsTI" / "tickets.db")
COLS = ["id", "abertura", "fecho", "requerente", "servico", "tipo", "cat", "pri",
        "estado", "equip", "prazo", "min", "desc", "sol"]
SQL = {c: {"desc": "descr", "min": "minutos"}.get(c, c) for c in COLS}


def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def init():
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = conn()
    c.execute("""CREATE TABLE IF NOT EXISTS tickets(
        id INTEGER PRIMARY KEY, abertura TEXT, fecho TEXT, requerente TEXT, servico TEXT,
        tipo TEXT, cat TEXT, pri TEXT, estado TEXT, equip TEXT, prazo TEXT,
        minutos INTEGER DEFAULT 0, descr TEXT, sol TEXT)""")
    c.commit(); c.close()
    backup()


def backup():
    """Uma cópia por dia na pasta 'copias', ao lado da base de dados (guarda as últimas 30)."""
    d = DB.parent / "copias"
    d.mkdir(exist_ok=True)
    f = d / f"tickets-{dt.date.today()}.db"
    if f.exists():
        return
    src, dst = sqlite3.connect(DB), sqlite3.connect(f)
    src.backup(dst); dst.close(); src.close()
    for old in sorted(d.glob("tickets-*.db"))[:-30]:
        old.unlink()


def save(c, t):
    cols = ",".join(SQL[k] for k in COLS)
    c.execute(f"INSERT OR REPLACE INTO tickets({cols}) VALUES({','.join('?' * len(COLS))})",
              [t.get(k) for k in COLS])


class Api:
    def listar(self):
        c = conn()
        rows = [{k: r[SQL[k]] for k in COLS} for r in c.execute("SELECT * FROM tickets")]
        c.close()
        return rows

    def guardar(self, t):
        c = conn(); save(c, t); c.commit(); c.close()
        return True

    def importar(self, lista):
        c = conn()
        for t in lista:
            save(c, t)
        c.commit(); c.close()
        return len(lista)

    def apagar(self, id):
        c = conn(); c.execute("DELETE FROM tickets WHERE id=?", (int(id),)); c.commit(); c.close()
        return True

    def guardar_ficheiro(self, nome, dados):
        r = window.create_file_dialog(webview.SAVE_DIALOG, save_filename=nome)
        if not r:
            return False
        with open(r if isinstance(r, str) else r[0], "w", encoding="utf-8", newline="") as f:
            f.write(dados)
        return True


if __name__ == "__main__":
    init()
    window = webview.create_window("Tickets de TI", str(BASE / "ui" / "index.html"),
                                   js_api=Api(), width=1180, height=800, min_size=(900, 600))
    webview.start()
