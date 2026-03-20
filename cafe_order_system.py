from datetime import date

class Coffee:
    def __init__(self, name, description, base_price: float):
        self.name = name
        self.description = description
        self.base_price = base_price
    

    def __str__(self):
        return f"{self.name} - {self.description} - ${self.base_price}"
    



class Order:
    """
    Class which represents a single item a customer has ordered(one drink, one size)
    """
    def __init__(self, coffee, size, quantity=1):
        self.coffee = coffee
        self.size = size
        self.quantity = quantity
        self.price = self.calculate_price()

    
    def calculate_price(self)->float:
        if self.size == "Small":            
            return (self.coffee.base_price + 0.00)*self.quantity
        elif self.size == "Medium":
            return (self.coffee.base_price + 0.50)*self.quantity
        elif self.size == "Large":
            return (self.coffee.base_price + 1.00)*self.quantity
                
    
    def __str__(self):
        return f"{self.size} {self.coffee.name} : x {self.quantity} --- ${self.price}"



class Cafe:
    def __init__(self, name, tax_rate=0.08):
        self.name = name
        self.menu = []
        self.orders = []
        self.daily_special = date.today()
        self.tax_rate = tax_rate

    
    def add_to_menu(self, coffee):
        """ Add a Coffee object to the menu list. """
        self.menu.append(coffee)
    
    def display_menu(self):
        """ Print the full menu with numbers so the customer can pick. """
        print(f"======== {self.name} ========")
        print(f"==== {self.daily_special} MENU ====")
        for index, item in enumerate(self.menu):
            print(f"{index+1}. {item.name}    -{item.description}    -${item.base_price}")
            pass
            
    
    def display_sizes(self):
        """Print the availables sizes"""
        print(f"1. Small:  -extrra coast  $0 ")
        print(f"2. Medium: -extrra coast  $0.50 ")
        print(f"3. Large:  -extrra coast  $1.00 ")
    
    
    def add_order(self, Coffee, size, quantity):
        """ Create a new Order and add it to the orders list."""
        new_order = Order(Coffee, size, quantity)
        self.orders.append(new_order)
        print(f"\n✅ Added: {new_order}")
    
    def calculate_subtotal(self)->float:
        """ Add up the price of every order and retur the total."""
        subtotal = 0.0
        for item in self.orders:
            subtotal = subtotal + item.price
        
        return subtotal
    
    def print_bill(self, tip_percent: int):
        """ Print a formatted receipt with subtotal, tax, tip, and grand total."""

        subtotal = self.calculate_subtotal()
        discount = 0
        loyalty = False
        if len(self.orders) >= 3:
            discount = (subtotal*5)/100
            loyalty = True

        
        tax = (subtotal-discount) * self.tax_rate
        tip = (subtotal-discount) * (tip_percent/100)
        total = (subtotal-discount) + tax + tip

        with open("output.txt", "w") as f:
           
            print("===" * 40, file=f)
            print(f"{self.name}.center(40, "")", file=f)
            print("===" * 40, file=f)
            for index, item in enumerate(self.orders):
                print(f"{index+1}. {item.size} {item.coffee.name} {' ' * 30}${item.price}", file=f)
            
            print("---" * 40, file=f)
            print(f"Subtotals: {' ' * 30} ${subtotal}", file=f)
            if loyalty:
                print(f"Discount  (5%):{' ' * 30} ${discount}", file=f)
            print(f"Tax  (8%):{' ' * 30} ${tax}", file=f)
            print(f"Tip ({tip_percent}%): {' ' * 30} ${tip}", file=f)

            print("===" * 40, file=f)
            print(f"TOTAL: {' ' * 30} ${total}", file=f)
            print("===" * 40, file=f)
                


        print("===" * 40)
        print(f"{self.name}")
        print("===" * 40)
        for index, item in enumerate(self.orders):
            print(f"{index+1}. {item.size} {item.coffee.name} {' ' * 30}${item.price}")
        
        print("---" * 40)
        print(f"Subtotals: {' ' * 30} ${subtotal}")
        if loyalty:
            print(f"Discount  (5%):{' ' * 30} ${discount}")
        print(f"Tax  (8%):{' ' * 30} ${tax}")
        print(f"Tip ({tip_percent}%): {' ' * 30} ${tip}")

        print("===" * 40)
        print(f"TOTAL: {' ' * 30} ${total}")
        print("===" * 40)

        

#                                               #
# --- SETUP: Creation of Cafe and it's menu --- #
#                                               #
cafe = Cafe("Sunny Bean Café", tax_rate=0.08)

# Create Coffee objects and add them to the menu
cafe.add_to_menu(Coffee("Espresso",    "Strong and bold shot of coffee",           2.50))
cafe.add_to_menu(Coffee("Americano",   "Espresso diluted with hot water",          3.00))
cafe.add_to_menu(Coffee("Cappuccino",  "Equal parts espresso, foam, and milk",     3.75))
cafe.add_to_menu(Coffee("Latte",       "Creamy espresso with lots of steamed milk",3.50))
cafe.add_to_menu(Coffee("Flat White",  "Velvety milk with a double espresso shot", 4.00))
cafe.add_to_menu(Coffee("Macchiato",   "Espresso 'stained' with a touch of foam",  3.25))
cafe.add_to_menu(Coffee("Mocha",       "Espresso with chocolate and steamed milk", 4.25))
cafe.add_to_menu(Coffee("Cold Brew",   "Slow-steeped coffee served cold",          4.00))

#                                                                                                           #
# -- Build the Interactive Menu (The While Loop) - keeps running until the customer chooses to check out -- #
#                                                                                                           #
SIZES = ["Small", "Medium", "Large"]

print(f"\n Welcome to {cafe.name}! ☕")

while True:
    print("\n" + "="*40)
    print("What would you like to do")
    print("1. View menu and order a drink")
    print("2. View current order")             
    print("3. Checkout and pay")
    if cafe.orders:
        print("4. Remove item from current order") 
        choice = input("Enter your choice (1/2/3/4):  ").strip()
    else:
        print("="*40)
        choice = input("Enter your choice (1/2/3):  ").strip()

    if choice == "1":
        # Show menu
        cafe.display_menu()

        #Ask the customer to pick a drink (validate input!)
        drink_imput = input("\n Enter the number of the drink you want (or 0 to cancel): ").strip()

        if drink_imput == "0":
            continue        #go back to the top of the while loop

        # Check that the input is a valid number
        if not drink_imput.isdigit():
            print("❌ Please enter a number.")
            continue

        drink_index = int(drink_imput) - 1      #substract 1 because lists start at 0

        if drink_index < 0 or drink_index >= len(cafe.menu):
            print("❌ That number is not on the menu. Try again.")
            continue

        select_coffee = cafe.menu[drink_index]

        #Show Sizes
        cafe.display_sizes()
        size_input = input("Enter the number of the size you want:  ").strip()

        if not size_input.isdigit():
            print("❌ Please enter a number.")
            continue

        size_index = int(size_input) - 1

        if size_index < 0 or size_index >= len(SIZES):
            print("❌ Invalid size. Try again.")
            continue

        selected_size = SIZES[size_index]

        #ADD QUANTITY
        qte = input(f"Indicate how many {selected_size} {select_coffee} you want to order: ")
        if not qte.isdigit() and qte <= 0:
            print("❌ Please enter a number bigger than Zero.")
            continue
        quantity_selected = int(qte)
        # Add the order
        cafe.add_order(select_coffee, selected_size, quantity_selected)

        

    elif choice == "2":
        if not cafe.orders:
            print("\n🛒 Your order is empty.")
        else:
            print("\n--- Your Current Order ---")
            for i, order in enumerate(cafe.orders, start=1):
                print(f"  {i}. {order}")
            print(f"  Subtotal so far:  ${cafe.calculate_subtotal():.2f}")
    
    elif choice == "4":
        print("\n--- Your Current Order ---")
        for i, order in enumerate(cafe.orders, start=1):
            print(f"  {i}. {order}")
            print(f"  Subtotal so far:  ${cafe.calculate_subtotal():.2f}")
      
        second_choice = input("Enter the number of the item you want to remove (or 0 to cancel):  ").strip()        
        
        if not second_choice.isdigit():
            print("❌ Please enter a number.")
            continue
       
        if second_choice == 0:
            continue

        remove_index = int(second_choice) - 1   
        if remove_index < 0 or remove_index >= len(cafe.orders):
            print("❌ That number is not on your current order. Try again.")
            
      
        print(f"✅ item:  {cafe.orders[remove_index]} Delete Successfuly ")
        del cafe.orders[remove_index]
        
        

    
    elif choice == "3":
        if not cafe.orders:
            print("\n❌ You have not ordered anything yet!")
            continue

        # Ask for tip percentage
        print("\nHow much would you like to tip?")
        print("1. 10%,    2. 15%,    3. 20%,    4. No tip ")
        tip_choice = input("Enter your choice (1/2/3/4): ").strip()

        tip_map = {"1": 10, "2": 15, "3": 20, "4": 0}
        tip_percent = int(tip_map.get(tip_choice, 0))
        
        cafe.print_bill(tip_percent)
        print("\nThank you for visiting! Have a great day ! ☕\n")
        break       # Exit the while loop - we are done!


else:
    print("❌ Invalid choice. Please enter 1, 2, or 3.")


    

