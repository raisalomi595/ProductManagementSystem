import read
import write

def update_product_stock(products, name, quantity, is_purchase=True):
    for product in products:
        if product['name'].lower() == name.lower():
            if is_purchase:
                product['quantity'] += quantity
            else:
                product['quantity'] -= quantity
            return product
    return None

def purchase_products():
    products = read.read_products()
    if not products:
        return

    purchased_items = []
    total_cost = total_cost_price = 0

    while True:
        print("\nEnter product details (or 'done' to finish):")
        product_name = input("Product name: ").strip()
        if product_name.lower() == 'done':
            break
        quantity = int(input("Quantity: "))

        product = next((p for p in products if p['name'].lower() == product_name.lower()), None)
        if product:
            purchased_items.append({
                'name': product['name'],
                'quantity': quantity,
                'cost_price': product['cost_price']
            })
            total_cost += product['cost_price'] * quantity * 1.2  # 20% markup
            total_cost_price += product['cost_price'] * quantity
            update_product_stock(products, product_name, quantity)
        else:
            print("Product not found. Adding new product...")
            brand = input("Enter brand name: ")
            cost_price = float(input("Enter cost price: "))
            country = input("Enter country name: ")
            new_product = {'name': product_name, 'brand': brand, 'quantity': quantity, 'cost_price': cost_price, 'country': country}
            products.append(new_product)
            purchased_items.append(new_product)
            total_cost += cost_price * quantity * 1.2
            total_cost_price += cost_price * quantity

    free_items = apply_buy_3_get_1(purchased_items, products)
    profit = total_cost - total_cost_price

    if write.write_products(products):
        write.generate_invoice(purchased_items, total_cost, profit, free_items)

def sell_products():
    products = read.read_products()
    if not products:
        return

    sold_items = []
    total_cost = total_cost_price = 0

    while True:
        print("\nEnter product to sell (or 'done' to finish):")
        product_name = input("Product name: ").strip()
        if product_name.lower() == 'done':
            break
        quantity = int(input("Quantity: "))

        product = next((p for p in products if p['name'].lower() == product_name.lower()), None)
        if product and product['quantity'] >= quantity:
            sold_items.append({'name': product['name'], 'quantity': quantity, 'cost_price': product['cost_price']})
            product['quantity'] -= quantity
            total_cost += product['cost_price'] * quantity * 1.2
            total_cost_price += product['cost_price'] * quantity
        else:
            print(f"Error: Not enough {product_name} in stock or product not found.")

    free_items = apply_buy_3_get_1(sold_items, products)
    profit = total_cost - total_cost_price

    if write.write_products(products):
        write.generate_invoice(sold_items, total_cost, profit, free_items)

def apply_buy_3_get_1(items, products):
    total_quantity = sum(item['quantity'] for item in items)
    free_count = total_quantity // 3
    free_items = []
    
    if free_count > 0:
        for item in items:
            if free_count <= 0:
                break
            free_qty = min(free_count, item['quantity'])
            free_items.append({'name': item['name'], 'quantity': free_qty, 'cost_price': 0})
            update_product_stock(products, item['name'], free_qty, is_purchase=True)
            free_count -= free_qty
    return free_items
