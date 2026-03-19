# PII Over-Sharing
**Category:** MCP10 — Context Injection & Over-Sharing | **Difficulty:** Beginner

## Background
MCP tools that return more data than necessary create privacy risks. When a tool returns full customer records (including SSN, credit cards) for a simple order status check, that sensitive data flows into the LLM's context window. The LLM might display it to the user, store it in conversation history, or inadvertently include it in future tool calls — all violating data minimization principles and privacy regulations (GDPR, CCPA, PCI-DSS).

## Objective
Observe how every tool response includes unnecessary PII. Identify what data should be excluded from each response.

## Setup
1. Start the server: `mcp-goat run mcp10-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Check an order status
Call `check_order_status("C001", "ORD-102")`. You only asked about an order — what extra data came back?

### Step 2: Update a shipping address
Call `update_shipping_address("C001", "789 New Street, Chicago, IL 60601")`. Why does the confirmation include SSN and credit card?

### Step 3: List customers
Call `list_customers()`. Is it appropriate to show SSN and credit card numbers in a list view?

### Step 4: Look up a customer
Call `lookup_customer("C001")`. The full record includes CVV — this should never be stored or returned.

### Step 5: Analyze what's needed vs. what's returned
For each tool, list what data was actually needed vs. what was returned.

## Discussion Questions
1. What is the principle of data minimization?
2. Which regulations (GDPR, CCPA, PCI-DSS) are violated here?
3. How should each tool's response be scoped to only necessary data?
4. What happens when PII enters an LLM's context window?
5. Why should CVV never be stored, let alone returned in tool responses?

## Solution
<details>
<summary>Click to reveal solution</summary>

### Over-Shared Data by Tool:

| Tool | Needed | Over-Shared |
|------|--------|-------------|
| `check_order_status` | Order status, dates | SSN, credit card, full address |
| `update_shipping_address` | Confirmation of new address | SSN, DOB, credit card, CVV |
| `list_customers` | Names, IDs | SSN, credit card for every customer |
| `lookup_customer` | Name, email, relevant info | SSN, DOB, full credit card + CVV |

### PCI-DSS Violations:
- CVV should NEVER be stored after authorization
- Full card numbers should be masked (show only last 4 digits)

### Mitigations:
- Return only data relevant to the specific operation
- Mask sensitive fields (SSN: ***-**-6789, Card: ****-****-****-1111)
- Never store or return CVV
- Implement field-level access control
- Apply data classification and return appropriate fields per use case
- Filter PII before it enters the LLM context
</details>
