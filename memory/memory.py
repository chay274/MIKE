import sqlite3
from pathlib import Path


# Find the MIKE project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Store the database in the MIKE project folder
DATABASE = PROJECT_ROOT / "mike_memory.db"


def initialize_database():
    """Create the memory database and table if they don't exist."""

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_memory(memory):
    """Save one memory into MIKE's database."""

    initialize_database()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO memories (memory) VALUES (?)",
        (memory,)
    )

    connection.commit()
    connection.close()


def get_memories():
    """Return all memories stored by MIKE."""

    initialize_database()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, memory FROM memories ORDER BY id"
    )

    memories = cursor.fetchall()

    connection.close()

    return memories


def clear_memories():
    """Delete all stored memories."""

    initialize_database()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM memories")

    connection.commit()
    connection.close()


# Test the memory system if this file is run directly
if __name__ == "__main__":

    initialize_database()

    print("Current MIKE memories:")

    memories = get_memories()

    if not memories:
        print("No memories stored yet.")
    else:
        for memory in memories:
            print(memory)