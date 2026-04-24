def read_products(filename='products.txt'):
    try:
        with open(filename, 'r') as f:
            return [
                {
                    'name': name.strip(),
                    'brand': brand.strip(),
                    'quantity': int(quantity.strip()),
                    'cost_price': float(cost_price.strip()),
                    'country': country.strip()
                }
                for line in f.readlines() if line.strip()
                for name, brand, quantity, cost_price, country in [line.strip().split(',')]
            ]
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
        return []
