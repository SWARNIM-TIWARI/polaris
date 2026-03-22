import duckdb

con = duckdb.connect("data/polaris.duckdb")

print("TABLES:")
print(con.execute("SHOW TABLES").fetchdf())

print("\nRUNS:")
print(con.execute("SELECT * FROM runs").fetchdf())

print("\nPOLICIES:")
print(con.execute("SELECT * FROM policies").fetchdf())
