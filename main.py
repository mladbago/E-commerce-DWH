import pandas as pd
from faker import Faker
import random
import hashlib
from datetime import datetime, timedelta
import os

fake = Faker()
Faker.seed(42)
random.seed(42)

NUM_CUSTOMERS = 5000
NUM_PRODUCTS = 1000
NUM_SALES = 25000
OUTPUT_DIR = "data"

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)


def generate_md5(input_string):
    return hashlib.md5(str(input_string).encode('utf-8')).hexdigest()

print("Generating Dimensions...")
# --- dim_date ---
start_date = datetime(2025, 1, 1)
date_list = [start_date + timedelta(days=x) for x in range(730)]
dim_date = pd.DataFrame({
    'date_key': [int(d.strftime('%Y%m%d')) for d in date_list],
    'full_date': [d.strftime('%Y-%m-%d') for d in date_list],
    'day_of_week': [d.strftime('%A') for d in date_list],
    'day': [d.day for d in date_list],
    'month': [d.month for d in date_list],
    'year': [d.year for d in date_list],
    'quarter': [(d.month - 1) // 3 + 1 for d in date_list]
})

# --- dim_customer
customers = []
states = ['NY', 'New York', 'CA', 'California', 'TX', 'texas', ' FL ']
for _ in range(NUM_CUSTOMERS):
    customer_id = fake.uuid4()

    # whitespace and weird casing in emails
    raw_email = fake.ascii_safe_email()
    email = f"  {raw_email.upper()} " if random.random() > 0.7 else raw_email

    customers.append({
        'customer_key': generate_md5(customer_id),
        'customer_id': customer_id,
        'email': email,
        'address': fake.street_address(),
        'city': fake.city(),
        'state': random.choice(states),  # Needs standardizing later
        'postal_code': fake.postcode(),
        'phone_number': fake.phone_number()[:15],
        'valid_from': '2025-01-01 00:00:00',
        'valid_to': None,
        'is_current': True
    })
dim_customer = pd.DataFrame(customers)

# --- dim_product
categories = ['Electronics', 'Apparel', 'Home & Garden', 'Sports', 'Toys']
products = []
for _ in range(NUM_PRODUCTS):
    sku = f"SKU-{fake.unique.random_int(min=10000, max=99999)}"

    products.append({
        'product_key': generate_md5(sku),
        'sku': sku,
        'product_name': f" {fake.catch_phrase()}  ",  # Intentional trailing spaces
        'category': random.choice(categories),
        'valid_from': '2025-01-01 00:00:00',
        'valid_to': None,
        'is_current': True
    })
dim_product = pd.DataFrame(products)

# --- dim_promotion (50 Promotions) ---
promos = [{'promo_code': 'NONE', 'discount': 0.00}]
promo_prefixes = ['SUMMER', 'WINTER', 'FALL', 'SPRING', 'VIP', 'SAVE', 'FLASH', 'WELCOME', 'HOLIDAY']
for i in range(50):
    code = f"{random.choice(promo_prefixes)}{random.randint(10, 90)}"
    discount = round(random.uniform(5.0, 60.0), 2)
    promos.append({'promo_code': code, 'discount': discount})

unique_promos = {p['promo_code']: p for p in promos}.values()
dim_promotion = pd.DataFrame([{
    'promotion_key': generate_md5(p['promo_code']),
    'promo_code': p['promo_code'],
    'discount_percentage': p['discount']
} for p in unique_promos])

# --- dim_carrier (25 Carriers) ---
carrier_bases = ['FedEx', 'UPS', 'USPS', 'DHL', 'Polska Express', 'EuroShip', 'Global Freight', 'FastTrack Logistics']
levels = ['Next Day', '2-Day Air', 'Ground', 'Standard', 'Economy', 'International']
carriers = []
for i in range(25):
    code = f"CR-{100 + i}"
    name = random.choice(carrier_bases) + " " + random.choice(['Inc.', 'LLC', 'Logistics', ''])
    carriers.append({
        'carrier_key': generate_md5(code),
        'carrier_code': code,
        'carrier_name': name.strip(),
        'service_level': random.choice(levels),
        'contact_phone': fake.phone_number()[:15]
    })
dim_carrier = pd.DataFrame(carriers)

# --- dim_agent (100 Support Agents) ---
departments = ['Tier 1 Support', 'Tier 2 Support', 'Billing Specialist', 'Returns & Refunds', 'Technical Support']
agents = []
for i in range(1, 101):
    emp_id = f"EMP-{1000 + i}"
    agents.append({
        'agent_key': generate_md5(emp_id),
        'employee_id': emp_id,
        'agent_name': fake.name(),
        'department': random.choice(departments)
    })
dim_agent = pd.DataFrame(agents)

# --- dim_issue_type (30 Issue Types) ---
issue_categories = ['Refund', 'Delivery', 'Product Quality', 'Billing', 'Website/App', 'Account']
severities = ['Low', 'Medium', 'High', 'Critical']
issues = []
for i in range(1, 31):
    code = f"ISSUE-{100 + i}"
    cat = random.choice(issue_categories)

    # Assign realistic names based on category
    if cat == 'Delivery':
        name = random.choice(['Package Lost', 'Late Delivery', 'Delivered to Wrong Address', 'Damaged in Transit'])
    elif cat == 'Product Quality':
        name = random.choice(['Defective Item', 'Wrong Size/Color', 'Missing Parts', 'Does Not Match Description'])
    elif cat == 'Billing':
        name = random.choice(['Double Charged', 'Promo Code Not Applied', 'Overcharged', 'Refund Not Received'])
    elif cat == 'Website/App':
        name = random.choice(['Cannot Checkout', 'Cart Glitch', 'Page Crash', 'Payment Gateway Error'])
    else:
        name = random.choice(['General Inquiry', 'Password Reset', 'Account Locked', 'Policy Question'])

    issues.append({
        'issue_key': generate_md5(code),
        'issue_code': code,
        'issue_category': cat,
        'issue_name': name,
        'severity_level': random.choice(severities)
    })
dim_issue_type = pd.DataFrame(issues)

print("Generating Facts...")

date_keys = dim_date['date_key'].tolist()
customer_keys = dim_customer['customer_key'].tolist()
product_keys = dim_product['product_key'].tolist()
carrier_keys = dim_carrier['carrier_key'].tolist()
promo_keys = dim_promotion['promotion_key'].tolist()
agent_keys = dim_agent['agent_key'].tolist()
issue_keys = dim_issue_type['issue_key'].tolist()

# --- fact_sales & fact_shipments
sales_data = []
shipments_data = []

for _ in range(NUM_SALES):
    order_id = f"ORD-{fake.unique.random_int(min=100000, max=999999)}"
    sale_date_key = random.choice(date_keys)
    cust_key = random.choice(customer_keys)

    # Negative or Zero Quantities
    qty = random.choice([-1, 0, 1, 2, 3, 4, 5])
    price = round(random.uniform(10.0, 250.0), 2)

    sales_data.append({
        'sale_date_key': sale_date_key,
        'customer_key': cust_key,
        'product_key': random.choice(product_keys),
        'promotion_key': random.choice(promo_keys),
        'quantity_sold': qty,
        'unit_price': price,
        'total_amount': round(qty * price, 2),
        'order_id': order_id
    })

    # Shipping before selling
    if random.random() > 0.9:
        ship_date_obj = datetime.strptime(str(sale_date_key), '%Y%m%d') - timedelta(days=random.randint(1, 5))
    else:
        ship_date_obj = datetime.strptime(str(sale_date_key), '%Y%m%d') + timedelta(days=random.randint(1, 5))

    ship_date_key = int(ship_date_obj.strftime('%Y%m%d'))

    # Negative package weights
    weight = round(random.uniform(-2.0, 15.0), 2)

    shipments_data.append({
        'ship_date_key': ship_date_key,
        'carrier_key': random.choice(carrier_keys),
        'customer_key': cust_key,
        'tracking_number': fake.bothify(text='1Z##################'),
        'order_id': order_id,
        'shipping_cost': round(random.uniform(5.0, 50.0), 2),
        'package_weight_kg': weight
    })

fact_sales = pd.DataFrame(sales_data)
fact_shipments = pd.DataFrame(shipments_data)

# --- fact_support
support_data = []
for _ in range(int(NUM_SALES * 0.2)):
    # Impossible resolution times
    res_time = round(random.uniform(-10.0, 72.0), 2)

    support_data.append({
        'open_date_key': random.choice(date_keys),
        'agent_key': random.choice(agent_keys),
        'issue_key': random.choice(issue_keys),
        'customer_key': random.choice(customer_keys),
        'ticket_id': f"TCK-{fake.unique.random_int(min=10000, max=99999)}",
        'resolution_time_hrs': res_time,
        'customer_satisfaction_score': random.choice([1, 2, 3, 4, 5]),
        'interactions_count': random.randint(1, 10)
    })
fact_support = pd.DataFrame(support_data)


print("Exporting to CSV with pipe (|) delimiter...")

dim_date.to_csv(f"{OUTPUT_DIR}/dim_date.csv", sep='|', index=False)
dim_customer.to_csv(f"{OUTPUT_DIR}/dim_customer.csv", sep='|', index=False)
dim_product.to_csv(f"{OUTPUT_DIR}/dim_product.csv", sep='|', index=False)
dim_promotion.to_csv(f"{OUTPUT_DIR}/dim_promotion.csv", sep='|', index=False)
dim_carrier.to_csv(f"{OUTPUT_DIR}/dim_carrier.csv", sep='|', index=False)
dim_agent.to_csv(f"{OUTPUT_DIR}/dim_agent.csv", sep='|', index=False)
dim_issue_type.to_csv(f"{OUTPUT_DIR}/dim_issue_type.csv", sep='|', index=False)

fact_sales.to_csv(f"{OUTPUT_DIR}/fact_sales.csv", sep='|', index=False)
fact_shipments.to_csv(f"{OUTPUT_DIR}/fact_shipments.csv", sep='|', index=False)
fact_support.to_csv(f"{OUTPUT_DIR}/fact_support.csv", sep='|', index=False)

print(f"Success! All 10 files saved to '{OUTPUT_DIR}' using the pipe delimiter.")