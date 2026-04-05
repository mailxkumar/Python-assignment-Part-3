# part3_api_files.py - Assignment Part 3: File I/O, APIs & Exception Handling
import requests
import json
from datetime import datetime

# ========================================
# TASK 1: File Read & Write Basics (6 marks)
# ========================================

print("=== TASK 1: File Operations ===")

# Part A - Write
notes = [
    "Topic 1: Variables store data. Python is dynamically typed.",
    "Topic 2: Lists are ordered and mutable.",
    "Topic 3: Dictionaries store key-value pairs.",
    "Topic 4: Loops automate repetitive tasks.",
    "Topic 5: Exception handling prevents crashes."
]

# Write initial notes
with open("python_notes.txt", "w", encoding="utf-8") as f:
    for note in notes:
        f.write(note + "\n")
print("File written successfully.")

# Append two more lines
extra_notes = [
    "Topic 6: Functions make code reusable.",
    "Topic 7: Classes create objects and inheritance."
]
with open("python_notes.txt", "a", encoding="utf-8") as f:
    for note in extra_notes:
        f.write(note + "\n")
print("Lines appended.")

# Part B - Read
print("\nReading file with line numbers:")
lines = []
with open("python_notes.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f.readlines()]

for i, line in enumerate(lines, 1):
    print(f"{i}. {line}")

print(f"\nTotal lines: {len(lines)}")

# Keyword search
keyword = input("\nEnter a keyword to search: ").lower()
found = False
for line in lines:
    if keyword in line.lower():
        print(f"Found: {line}")
        found = True
if not found:
    print("No matching lines found.")

print("\n" + "="*50)

# ========================================
# TASK 2: API Integration (8 marks)
# ========================================

print("=== TASK 2: API Integration ===")

def log_error(message):
    """Helper function to log errors with timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ERROR: {message}\n"
    with open("error_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)

# Step 1 - Fetch and display 20 products
print("\n1. Fetching 20 products...")
try:
    response = requests.get("https://dummyjson.com/products?limit=20", timeout=5)
    response.raise_for_status()
    products = response.json()["products"]
    
    print("ID  | Title                          | Category      | Price    | Rating")
    print("----|--------------------------------|---------------|----------|-------")
    for product in products:
        print(f"{product['id']:2}  | {product['title'][:30]:<30} | "
              f"{product['category']:<13} | {product['price']:>7}  | {product['rating']:.2f}")
              
except Exception as e:
    log_error(f"fetch_products: {str(e)}")
    print(f"Error fetching products: {e}")

# Step 2 - Filter rating >= 4.5 and sort by price descending
print("\n2. Filtered products (rating >= 4.5, sorted by price DESC):")
try:
    high_rated = [p for p in products if p['rating'] >= 4.5]
    high_rated.sort(key=lambda x: x['price'], reverse=True)
    
    for product in high_rated:
        print(f"{product['title']} - ${product['price']} (Rating: {product['rating']})")
        
except Exception as e:
    log_error(f"filter_products: {str(e)}")
    print(f"Error filtering products: {e}")

# Step 3 - Laptops category
print("\n3. Laptops category:")
try:
    response = requests.get("https://dummyjson.com/products/category/laptops", timeout=5)
    response.raise_for_status()
    laptops = response.json()["products"]
    
    for laptop in laptops[:5]:  # Show first 5
        print(f"{laptop['title']} - ${laptop['price']}")
        
except Exception as e:
    log_error(f"fetch_laptops: {str(e)}")
    print(f"Error fetching laptops: {e}")

# Step 4 - POST request
print("\n4. Simulated POST request:")
try:
    post_data = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }
    response = requests.post("https://dummyjson.com/products/add", json=post_data, timeout=5)
    response.raise_for_status()
    print("POST Response:", json.dumps(response.json(), indent=2))
    
except Exception as e:
    log_error(f"post_product: {str(e)}")
    print(f"Error in POST request: {e}")

print("\n" + "="*50)

# ========================================
# TASK 3: Exception Handling (7 marks)
# ========================================

print("=== TASK 3: Exception Handling ===")

# Part A - Guarded Calculator
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print("\nA. Safe Divide Tests:")
print("safe_divide(10, 2):", safe_divide(10, 2))
print("safe_divide(10, 0):", safe_divide(10, 0))
print('safe_divide("ten", 2):', safe_divide("ten", 2))

# Part B - Guarded File Reader
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None
    finally:
        print("File operation attempt complete.")

print("\nB. File Reader Tests:")
content = read_file_safe("python_notes.txt")
if content:
    print("File read successfully!")
read_file_safe("ghost_file.txt")

# Part C - Already implemented in Task 2 with try-except blocks

# Part D - Input validation loop
print("\nD. Product ID Lookup:")
while True:
    user_input = input("\nEnter product ID (1-100) or 'quit': ").strip()
    
    if user_input.lower() == 'quit':
        break
        
    try:
        product_id = int(user_input)
        if 1 <= product_id <= 100:
            response = requests.get(f"https://dummyjson.com/products/{product_id}", timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"Product: {data['title']} - ${data['price']}")
            elif response.status_code == 404:
                print("Product not found.")
                log_error(f"lookup_product: HTTP {response.status_code} for ID {product_id}")
            else:
                print(f"HTTP Error: {response.status_code}")
        else:
            print("Please enter ID between 1-100")
    except ValueError:
        print("Please enter a valid number")
    except requests.exceptions.ConnectionError:
        log_error("lookup_product: ConnectionError")
        print("Connection failed. Check internet.")
    except requests.exceptions.Timeout:
        log_error("lookup_product: Timeout")
        print("Request timed out.")
    except Exception as e:
        log_error(f"lookup_product: {str(e)}")
        print(f"Unexpected error: {e}")

print("\n" + "="*50)

# ========================================
# TASK 4: Logging (4 marks)
# ========================================

print("=== TASK 4: Error Logging Demo ===")

# Trigger ConnectionError
print("\nTriggering ConnectionError...")
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
except requests.exceptions.ConnectionError as e:
    log_error(f"demo_connection: ConnectionError — {str(e)[:50]}")

# Trigger HTTP 404 (not exception, manual check)
print("Triggering HTTP 404...")
try:
    response = requests.get("https://dummyjson.com/products/999", timeout=5)
    if response.status_code != 200:
        log_error(f"demo_product_999: HTTP {response.status_code} Not Found")
        print("Logged HTTP 404 error")
except Exception as e:
    log_error(f"demo_999: {str(e)}")

# Show log file
print("\nError log contents:")
try:
    with open("error_log.txt", "r", encoding="utf-8") as f:
        print(f.read())
except:
    print("No error log yet.")

print("\n=== ALL TASKS COMPLETED ===")
print("Check your repo: python_notes.txt and error_log.txt should exist!")