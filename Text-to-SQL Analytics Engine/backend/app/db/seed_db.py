import os
import sqlite3
from pathlib import Path
from faker import Faker
import random
from datetime import timedelta

SEED = int(os.getenv('SEED', '42'))
random.seed(SEED)
fake = Faker()
Faker.seed(SEED)

BASE = Path(__file__).resolve().parent
DB_PATH = BASE.parent / 'data' / 'ecommerce.db'
SCHEMA_PATH = BASE / 'schema.sql'

NUM_CUSTOMERS = 5000
NUM_PRODUCTS = 500
NUM_ORDERS = 1200

STATUSES = ['pending', 'paid', 'shipped', 'delivered', 'cancelled']
PAYMENT_METHODS = ['card', 'paypal', 'bank', 'cash']


def run():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys=ON;')
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())

    cur = conn.cursor()

    customers = []
    for i in range(NUM_CUSTOMERS):
        fn, ln = fake.first_name(), fake.last_name()
        email = f"{fn.lower()}.{ln.lower()}_{i}@example.com"
        customers.append((fn, ln, email, fake.date_time_between(start_date='-3y', end_date='-1y').isoformat()))
    cur.executemany('INSERT INTO customers(first_name,last_name,email,created_at) VALUES (?,?,?,?)', customers)

    products = []
    categories = ['electronics','books','fashion','home','toys','beauty','sports']
    for i in range(NUM_PRODUCTS):
        name = f"{fake.word().capitalize()} {fake.word().capitalize()}"
        cat = random.choice(categories)
        price = round(random.uniform(5, 800), 2)
        products.append((name, cat, price, fake.date_time_between(start_date='-3y', end_date='-1y').isoformat()))
    cur.executemany('INSERT INTO products(name,category,unit_price,created_at) VALUES (?,?,?,?)', products)

    conn.commit()

    def compute_total(items):
        total = 0.0
        for q, up, disc in items:
            total += q * up - disc
        return round(total, 2)

    for oid in range(1, NUM_ORDERS + 1):
        cust_id = random.randint(1, NUM_CUSTOMERS)
        order_date = fake.date_time_between(start_date='-365d', end_date='now')
        items_count = random.randint(1, 5)
        chosen_products = random.sample(range(1, NUM_PRODUCTS + 1), items_count)
        items = []
        for pid in chosen_products:
            q = random.randint(1, 4)
            cur.execute('SELECT unit_price FROM products WHERE id=?', (pid,))
            up = cur.fetchone()[0]
            disc = round(random.choice([0, 0, 0, random.uniform(0, up * 0.3)]), 2)
            items.append((q, up, disc, pid))
        total = compute_total([(q, up, disc) for q, up, disc, _ in items])
        status = random.choices(STATUSES, weights=[10, 40, 20, 25, 5])[0]
        cur.execute('INSERT INTO orders(customer_id, order_date, status, total_amount) VALUES (?,?,?,?)',
                    (cust_id, order_date.isoformat(), status, total))
        order_id = cur.lastrowid
        for q, up, disc, pid in items:
            cur.execute('INSERT INTO order_items(order_id, product_id, quantity, unit_price, discount) VALUES (?,?,?,?,?)',
                        (order_id, pid, q, up, disc))

        paid_so_far = 0.0
        parts = random.randint(1, 3)
        for part in range(parts):
            remaining = max(total - paid_so_far, 0)
            if part == parts - 1:
                amt = remaining if random.random() > 0.2 else round(remaining * random.uniform(0.3, 0.9), 2)
            else:
                amt = round(remaining * random.uniform(0.2, 0.7), 2)
            if amt <= 0:
                continue
            paid_so_far = round(paid_so_far + amt, 2)
            pstatus = 'completed' if random.random() > 0.1 else 'failed'
            cur.execute('INSERT INTO payments(order_id, payment_date, amount, method, status) VALUES (?,?,?,?,?)',
                        (order_id, (order_date + timedelta(days=random.randint(0, 5))).isoformat(), amt,
                         random.choice(PAYMENT_METHODS), pstatus))

        if random.random() > 0.15:
            ship_status = random.choice(['preparing','shipped','delivered'])
            cur.execute('INSERT INTO shipments(order_id, shipped_date, carrier, tracking_number, status) VALUES (?,?,?,?,?)',
                        (order_id, (order_date + timedelta(days=random.randint(1, 10))).isoformat(),
                         random.choice(['UPS','FedEx','DHL','USPS']),
                         f"{fake.bothify(text='???-########')}", ship_status))

        if oid % 200 == 0:
            conn.commit()
    conn.commit()
    conn.close()

if __name__ == '__main__':
    run()
