from app.database import engine
from sqlalchemy import text

def reset_database():
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS votes CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS posts CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS users CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS alembic_version CASCADE"))
        conn.commit()
    print("Database reset successfully.")

if __name__ == "__main__":
    reset_database()