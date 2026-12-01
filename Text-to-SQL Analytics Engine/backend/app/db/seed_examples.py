import sys
from pathlib import Path

# Add project root to python path so we can import backend packages
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from backend.app.core.examples_retriever import ExamplesStore
from backend.app.config import settings

examples = [
    # Simple Selects
    {"question": "Show all customers", "sql": "SELECT * FROM customers"},
    {"question": "List all products", "sql": "SELECT * FROM products"},
    {"question": "Get all orders", "sql": "SELECT * FROM orders"},
    {"question": "Find all payments", "sql": "SELECT * FROM payments"},
    {"question": "Show all shipments", "sql": "SELECT * FROM shipments"},
    
    # Aggregates
    {"question": "How many customers are there?", "sql": "SELECT COUNT(*) FROM customers"},
    {"question": "What is the total revenue?", "sql": "SELECT SUM(total_amount) FROM orders"},
    {"question": "What is the average order value?", "sql": "SELECT AVG(total_amount) FROM orders"},
    {"question": "Count the total number of products", "sql": "SELECT COUNT(*) FROM products"},
    {"question": "What is the maximum payment amount?", "sql": "SELECT MAX(amount) FROM payments"},
    
    # Filtering / WHERE
    {"question": "List pending orders", "sql": "SELECT * FROM orders WHERE status = 'pending'"},
    {"question": "Show cancelled orders", "sql": "SELECT * FROM orders WHERE status = 'cancelled'"},
    {"question": "Find products over $100", "sql": "SELECT * FROM products WHERE unit_price > 100"},
    {"question": "Get payments that failed", "sql": "SELECT * FROM payments WHERE status = 'failed'"},
    {"question": "Show shipments by UPS", "sql": "SELECT * FROM shipments WHERE carrier = 'UPS'"},
    
    # Joins
    {"question": "Show orders with customer details", "sql": "SELECT o.*, c.first_name, c.last_name FROM orders o JOIN customers c ON o.customer_id = c.id"},
    {"question": "List order items for order 123", "sql": "SELECT oi.*, p.name FROM order_items oi JOIN products p ON oi.product_id = p.id WHERE oi.order_id = 123"},
    {"question": "Find the payment method for order 456", "sql": "SELECT p.method FROM payments p JOIN orders o ON p.order_id = o.id WHERE o.id = 456"},
    {"question": "Show shipment tracking for customer 789", "sql": "SELECT s.tracking_number FROM shipments s JOIN orders o ON s.order_id = o.id WHERE o.customer_id = 789"},
    {"question": "Get products bought by customer 10", "sql": "SELECT p.name FROM products p JOIN order_items oi ON p.id = oi.product_id JOIN orders o ON oi.order_id = o.id WHERE o.customer_id = 10"},
    
    # Group By & Order By
    {"question": "Top 5 customers by spend", "sql": "SELECT c.id, c.first_name, c.last_name, SUM(o.total_amount) AS total_spend FROM customers c JOIN orders o ON c.id = o.customer_id GROUP BY c.id ORDER BY total_spend DESC LIMIT 5"},
    {"question": "Top 5 products by quantity sold", "sql": "SELECT p.id, p.name, SUM(oi.quantity) AS qty FROM order_items oi JOIN products p ON p.id=oi.product_id GROUP BY p.id, p.name ORDER BY qty DESC LIMIT 5"},
    {"question": "Revenue by product category", "sql": "SELECT p.category, SUM(oi.quantity * oi.unit_price) AS category_revenue FROM products p JOIN order_items oi ON p.id = oi.product_id GROUP BY p.category"},
    {"question": "Number of orders per status", "sql": "SELECT status, COUNT(*) FROM orders GROUP BY status"},
    {"question": "Total payments by method", "sql": "SELECT method, SUM(amount) FROM payments GROUP BY method"},
    
    # Date / Temporal Arithmetic
    {"question": "Orders from the last 30 days", "sql": "SELECT * FROM orders WHERE order_date >= date('now', '-30 days')"},
    {"question": "Revenue this year", "sql": "SELECT SUM(total_amount) FROM orders WHERE strftime('%Y', order_date) = strftime('%Y', 'now')"},
    {"question": "Customers joined in 2024", "sql": "SELECT * FROM customers WHERE strftime('%Y', created_at) = '2024'"},
    {"question": "Recent shipments", "sql": "SELECT * FROM shipments ORDER BY shipped_date DESC LIMIT 10"},
    {"question": "Payments received last month", "sql": "SELECT * FROM payments WHERE payment_date >= date('now', '-1 month') AND payment_date < date('now')"}
]

def seed_examples():
    store = ExamplesStore(settings.vector_store)
    
    # Clear existing examples if possible or just add them.
    # We will fetch existing and delete them first
    existing = store.list()
    for ex in existing:
        store.delete(ex['id'])
    
    print(f"Adding {len(examples)} few-shot examples to ChromaDB...")
    for ex in examples:
        store.add(ex)
    print("Done seeding examples.")

if __name__ == "__main__":
    seed_examples()
