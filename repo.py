import sqlite3
from datetime import datetime

def save_to_database(raw_data, ai_summary):
    print("[4/4] Saving records to SQLite Database...")
    
    # Connect to a local SQLite database file (it creates it if it doesn't exist)
    conn = sqlite3.connect('market_intelligence.db')
    cursor = conn.cursor()
    
    # Create the table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS intelligence_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            raw_headlines TEXT,
            ai_analysis TEXT
        )
    ''')
    
    # Insert the data
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO intelligence_logs (timestamp, raw_headlines, ai_analysis)
        VALUES (?, ?, ?)
    ''', (current_time, raw_data, ai_summary))
    
    conn.commit()
    
    # Verify the save by counting the rows
    cursor.execute('SELECT COUNT(*) FROM intelligence_logs')
    count = cursor.fetchone()[0]
    print(f"      ✅ Success! Database updated. Total records saved: {count}")
    
    conn.close()