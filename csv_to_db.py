import csv
import sqlite3

def create_table(cursor, table_name, columns):
    # Wrap each column name in double quotes to handle spaces
    columns_str = ', '.join([f'"{col}"' for col in columns])
    cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_str})")

def insert_data(cursor, table_name, columns, data):
    placeholders = ', '.join(['?' for _ in range(len(columns))])
    # Wrap column names in double quotes here as well
    columns_joined = ', '.join([f'"{col}"' for col in columns])
    cursor.executemany(f"INSERT INTO {table_name} ({columns_joined}) VALUES ({placeholders})", data)

def csv_to_sqlite(csv_file, db_file, table_name, columns):
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    create_table(cursor, table_name, columns)

    with open(csv_file, 'r', newline='', encoding='utf-8') as csvfile:
        csvreader = csv.reader(csvfile)
        next(csvreader) # Skip the header row
        data = [row for row in csvreader]

    insert_data(cursor, table_name, columns, data)

    conn.commit()
    conn.close()

# Kodu kullanma
csv_file = 'AI_Impact.csv'
db_file = 'AI_Impact_Digital_Media.db'
table_name = 'data'
columns = [
    'Country','Year','Industry','AI Adoption Rate','AI Generated Content Volume TBs per year','Job Loss Due to AI',
    'Revenue Increase Due to AI','Human AI Collaboration Rate','Top AI Tools Used','Regulation Status',
    'Consumer Trust in AI','Market Share of AI Companies'
]

csv_to_sqlite(csv_file, db_file, table_name, columns)