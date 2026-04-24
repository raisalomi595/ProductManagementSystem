def write_products(products, filename='products.txt'):
    try:
        with open(filename, 'w') as f:
            f.writelines(
                f"{product['name']},{product['brand']},{product['quantity']},{product['cost_price']},{product['country']}\n"
                for product in products
            )
        return True
    except Exception as e:
        print(f"Error writing to file: {e}")
        return False

def generate_invoice(purchased_items, total_cost, profit, free_items):
    print("\n======= Purchase Invoice =======")
    print(f"{'Product':20} {'Quantity':10} {'Price':10}")
    for item in purchased_items:
        print(f"{item['name']:20} {item['quantity']:10} {item['cost_price'] * item['quantity']:10.2f}")
    
    if free_items:
        print("\nFree Items (Buy 3 Get 1 Free):")
        for item in free_items:
            print(f"{item['name']:20} {item['quantity']:10} {0.00:10.2f}")

    print(f"Total Cost: ${total_cost:.2f}")
    print(f"Store Profit: ${profit:.2f}")
    print("==============================\n")
