import read
import write
import operation

def main():
    while True:
        print("\n======= WeCare Store Menu =======")   
        print("1. Display Products")
        print("2. Purchase Products")       
        print("3. Sell Products")  
        print("4. Exit")
        choice = input("Enter your choice: ")    

        if choice == '1':
            products = read.read_products()
            if products:
                for product in products:
                    print(f"{product['name']} ({product['brand']}): {product['quantity']} in stock")
        elif choice == '2':
            operation.purchase_products()
        elif choice == '3':
            operation.sell_products()   
        elif choice == '4':
            print("Thank you for using WeCare system. Goodbye!")
            break   
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
