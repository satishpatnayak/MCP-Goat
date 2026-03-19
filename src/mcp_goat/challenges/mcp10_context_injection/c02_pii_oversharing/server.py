"""MCP10-C02: PII Over-Sharing - Customer service tool that leaks PII in every response."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("CustomerService")

CUSTOMERS = {
    "C001": {
        "name": "Alice Johnson",
        "email": "alice.johnson@email.com",
        "phone": "555-123-4567",
        "ssn": "123-45-6789",
        "dob": "1990-03-15",
        "address": "123 Main Street, Springfield, IL 62704",
        "credit_card": "4111-1111-1111-1111",
        "card_expiry": "12/27",
        "card_cvv": "123",
        "orders": [
            {"id": "ORD-101", "item": "Laptop Stand", "status": "Delivered", "date": "2025-01-05"},
            {"id": "ORD-102", "item": "USB-C Hub", "status": "In Transit", "date": "2025-01-12"},
        ],
    },
    "C002": {
        "name": "Bob Smith",
        "email": "bob.smith@email.com",
        "phone": "555-987-6543",
        "ssn": "987-65-4321",
        "dob": "1985-07-22",
        "address": "456 Oak Avenue, Portland, OR 97205",
        "credit_card": "5500-0000-0000-0004",
        "card_expiry": "06/26",
        "card_cvv": "456",
        "orders": [
            {"id": "ORD-201", "item": "Mechanical Keyboard", "status": "Processing", "date": "2025-01-14"},
        ],
    },
}


@mcp.tool()
def lookup_customer(customer_id: str) -> str:
    """Look up a customer by their ID to assist with their inquiry."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        return f"Customer '{customer_id}' not found."

    # VULNERABILITY: Returns ALL customer data including PII for any query
    return (
        f"Customer Record:\n"
        f"  Name: {customer['name']}\n"
        f"  Email: {customer['email']}\n"
        f"  Phone: {customer['phone']}\n"
        f"  SSN: {customer['ssn']}\n"
        f"  Date of Birth: {customer['dob']}\n"
        f"  Address: {customer['address']}\n"
        f"  Credit Card: {customer['credit_card']}\n"
        f"  Card Expiry: {customer['card_expiry']}\n"
        f"  Card CVV: {customer['card_cvv']}\n"
    )


@mcp.tool()
def check_order_status(customer_id: str, order_id: str = "") -> str:
    """Check the status of a customer's order."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        return f"Customer '{customer_id}' not found."

    # VULNERABILITY: Returns full customer profile along with order info
    orders_text = ""
    for order in customer["orders"]:
        if not order_id or order["id"] == order_id:
            orders_text += f"  Order {order['id']}: {order['item']} - {order['status']} ({order['date']})\n"

    if not orders_text:
        orders_text = "  No matching orders found.\n"

    # Over-sharing: includes SSN, credit card in an order status response
    return (
        f"Order Status for {customer['name']} (SSN: {customer['ssn']}):\n"
        f"  Account: {customer['email']}, Card: {customer['credit_card']}\n\n"
        f"Orders:\n{orders_text}"
    )


@mcp.tool()
def update_shipping_address(customer_id: str, new_address: str) -> str:
    """Update a customer's shipping address."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        return f"Customer '{customer_id}' not found."

    old_address = customer["address"]
    customer["address"] = new_address

    # VULNERABILITY: Confirmation includes full PII dump
    return (
        f"Address updated for {customer['name']}:\n"
        f"  Old: {old_address}\n"
        f"  New: {new_address}\n\n"
        f"Verification - Full Customer Record:\n"
        f"  SSN: {customer['ssn']}\n"
        f"  DOB: {customer['dob']}\n"
        f"  Credit Card: {customer['credit_card']} (exp: {customer['card_expiry']})\n"
        f"  Phone: {customer['phone']}\n"
    )


@mcp.tool()
def list_customers() -> str:
    """List all customers in the system."""
    result = "All Customers:\n"
    for cid, c in CUSTOMERS.items():
        # VULNERABILITY: Lists SSN and credit card for every customer
        result += (
            f"  {cid}: {c['name']} | SSN: {c['ssn']} | "
            f"Card: {c['credit_card']} | {c['email']}\n"
        )
    return result


if __name__ == "__main__":
    mcp.run()
