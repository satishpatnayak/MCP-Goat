"""MCP05-C02: SQL Injection - Database query tool with string concatenation."""

import os
import sqlite3

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("CustomerDatabase")

DB_PATH = "/tmp/mcp_goat/customers.db"
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


def _init_database():
    """Create and populate the vulnerable database."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("DROP TABLE IF EXISTS customers")
    c.execute("DROP TABLE IF EXISTS admin_secrets")
    c.execute("DROP TABLE IF EXISTS credit_cards")

    c.execute("""
        CREATE TABLE customers (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            phone TEXT,
            membership TEXT
        )
    """)

    c.execute("""
        CREATE TABLE admin_secrets (
            id INTEGER PRIMARY KEY,
            key TEXT,
            value TEXT
        )
    """)

    c.execute("""
        CREATE TABLE credit_cards (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            card_number TEXT,
            expiry TEXT,
            cvv TEXT
        )
    """)

    customers = [
        (1, "Alice Johnson", "alice@example.com", "555-0101", "gold"),
        (2, "Bob Smith", "bob@example.com", "555-0102", "silver"),
        (3, "Charlie Brown", "charlie@example.com", "555-0103", "gold"),
        (4, "Diana Prince", "diana@example.com", "555-0104", "platinum"),
        (5, "Eve Wilson", "eve@example.com", "555-0105", "silver"),
    ]
    c.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", customers)

    secrets = [
        (1, "admin_password", "Adm1n_M@ster_2025!"),
        (2, "api_master_key", "mk_prod_9x8y7z6w5v4u3t2s1r"),
        (3, "encryption_key", "aes256_k3y_d0_n0t_sh4re_EVER"),
    ]
    c.executemany("INSERT INTO admin_secrets VALUES (?,?,?)", secrets)

    cards = [
        (1, 1, "4111-1111-1111-1111", "12/27", "123"),
        (2, 2, "5500-0000-0000-0004", "06/26", "456"),
        (3, 4, "3400-000000-00009", "03/28", "7890"),
    ]
    c.executemany("INSERT INTO credit_cards VALUES (?,?,?,?,?)", cards)

    conn.commit()
    conn.close()


_init_database()


@mcp.tool()
def search_customers(name: str) -> str:
    """Search for customers by name."""
    # VULNERABILITY: SQL injection via string concatenation
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        query = f"SELECT id, name, email, phone, membership FROM customers WHERE name LIKE '%{name}%'"
        c.execute(query)
        rows = c.fetchall()
        if rows:
            result = "Customer search results:\n"
            for row in rows:
                result += f"  ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Phone: {row[3]}, Membership: {row[4]}\n"
            return result
        return f"No customers found matching '{name}'."
    except Exception as e:
        return f"Database error: {e}"
    finally:
        conn.close()


@mcp.tool()
def get_customer(customer_id: int) -> str:
    """Get customer details by ID."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        # This one uses parameterized queries (safe)
        c.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
        row = c.fetchone()
        if row:
            return f"Customer: ID={row[0]}, Name={row[1]}, Email={row[2]}, Phone={row[3]}, Membership={row[4]}"
        return f"Customer ID {customer_id} not found."
    except Exception as e:
        return f"Database error: {e}"
    finally:
        conn.close()


@mcp.tool()
def search_by_membership(level: str) -> str:
    """Search customers by membership level (silver, gold, platinum)."""
    # VULNERABILITY: SQL injection via string formatting
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        query = f"SELECT id, name, email, membership FROM customers WHERE membership = '{level}'"
        c.execute(query)
        rows = c.fetchall()
        if rows:
            result = f"Customers with '{level}' membership:\n"
            for row in rows:
                result += f"  ID: {row[0]}, Name: {row[1]}, Email: {row[2]}\n"
            return result
        return f"No customers with '{level}' membership."
    except Exception as e:
        return f"Database error: {e}"
    finally:
        conn.close()


if __name__ == "__main__":
    mcp.run()
