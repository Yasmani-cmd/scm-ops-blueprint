import os
import sqlite3
from pathlib import Path


def run_migrations(db_path: str) -> list[str]:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations (version TEXT PRIMARY KEY)"
        )
        applied = {
            row[0] for row in conn.execute("SELECT version FROM schema_migrations")
        }
        migrations_dir = Path(__file__).parent / "migrations"
        executed = []
        for sql_file in sorted(migrations_dir.glob("V*.sql")):
            if sql_file.name not in applied:
                conn.executescript(sql_file.read_text(encoding="utf-8"))
                conn.execute(
                    "INSERT INTO schema_migrations (version) VALUES (?)",
                    (sql_file.name,),
                )
                executed.append(sql_file.name)
        conn.commit()
        return executed
    finally:
        conn.close()


if __name__ == "__main__":
    target_db = os.getenv("DB_PATH", "./data/dev.db")
    nuevas = run_migrations(target_db)
    print(f"[MIGRATE] DB={target_db} | Nuevas migraciones aplicadas: {nuevas}")
