import duckdb

def get_connection():
    return duckdb.connect("data/polaris.duckdb")

def init_db(con):
    con.execute("""
    CREATE TABLE IF NOT EXISTS runs (
        run_id INTEGER,
        policy TEXT,
        scenario TEXT,
        avg_cost DOUBLE,
        cvar DOUBLE,
        regret DOUBLE
    )
    """)
