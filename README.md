# ☕ Python OOP Exercise: Build a Café Ordering System

**Difficulty:** Beginner–Intermediate  
**Topic:** Object-Oriented Programming (OOP)  
**Estimated Time:** 2–3 hours  


## 🏗️ The Exercise

Build a **Café Ordering System** step by step. The final program will:

1. Show a menu of coffee drinks
2. Let the customer pick a drink and a size
3. Keep taking orders until the customer says they are done
4. Print a bill with subtotal, tax, and tip

---

## 📂 File Structure

Create a single file called `cafe_order_system.py`. All your code goes there.

---

## 🔨 Step-by-Step Instructions

---

### Step 1 — Create the `Coffee` Class

This class represents **one type of coffee** on the menu.

**Create a class called `Coffee` with these attributes:**

| Attribute     | Type    | Description                              |
|---------------|---------|------------------------------------------|
| `name`        | `str`   | The name of the drink (e.g. "Latte")     |
| `description` | `str`   | A short description of the drink         |
| `base_price`  | `float` | The starting price before size is added  |

**Add a method called `__str__`** that returns a nicely formatted string describing the coffee. This method is called automatically when you `print()` an object.


### Step 2 — Create the `Order` Class

This class represents **a single item** a customer has ordered (one drink, one size).

**Create a class called `Order` with these attributes:**

| Attribute | Type     | Description                                  |
|-----------|----------|----------------------------------------------|
| `coffee`  | `Coffee` | The Coffee object the customer chose         |
| `size`    | `str`    | The size: `"Small"`, `"Medium"`, or `"Large"`|
| `price`   | `float`  | Calculated final price for this order item   |

**Size pricing rules — add these to the price on top of `base_price`:**

| Size   | Extra Cost |
|--------|------------|
| Small  | $0.00      |
| Medium | $0.50      |
| Large  | $1.00      |

**Add a method called `calculate_price`** that takes the size and returns the correct total price.
    # Start with the coffee's base price
        # Add extra cost based on size
        # Return the final price
        # YOUR CODE HERE


### Step 3 — Create the `Cafe` Class

This class manages the whole café: the menu and the customer's list of orders.

**Create a class called `Cafe` with these attributes:**

| Attribute | Type   | Description                              |
|-----------|--------|------------------------------------------|
| `name`    | `str`  | The name of the café                     |
| `menu`    | `list` | A list of `Coffee` objects               |
| `orders`  | `list` | A list of `Order` objects (starts empty) |
| `tax_rate`| `float`| Tax rate as a decimal (e.g. `0.08` = 8%)|

        # Print a formatted receipt
        # Example output:
        # ==========================================
        #        SUNNY BEAN CAFÉ — YOUR BILL
        # ==========================================
        #  Medium Latte                      $4.00
        #  Large Cappuccino                  $5.50
        # ------------------------------------------
        #  Subtotal:                         $9.50
        #  Tax (8%):                         $0.76
        #  Tip (15%):                        $1.43
        # ==========================================
        #  TOTAL:                           $11.69
        # ==========================================
        #
        # YOUR CODE HERE
        pass


### Step 4 — Set Up the Menu Data


### Step 5 — Build the Interactive Menu (The `while` Loop)

This is the main ordering loop. It keeps running until the customer chooses to check out.


## ✅ Sample Output

```
Welcome to Sunny Bean Café! ☕

========================================
What would you like to do?
1. View menu and order a drink
2. View current order
3. Checkout and pay
========================================
Enter your choice (1/2/3): 1

=== SUNNY BEAN CAFÉ MENU ===
1. Espresso       - Strong and bold shot of coffee          - $2.50
2. Americano      - Espresso diluted with hot water         - $3.00
3. Cappuccino     - Equal parts espresso, foam, and milk    - $3.75
...

Enter the number of the drink you want (or 0 to cancel): 3

Sizes available:
1. Small  (+$0.00)
2. Medium (+$0.50)
3. Large  (+$1.00)
Enter the number of the size you want: 3

✅ Added: Large Cappuccino - $4.75

...

==========================================
       SUNNY BEAN CAFÉ — YOUR BILL
==========================================
 Large Cappuccino                   $4.75
 Medium Latte                       $4.00
------------------------------------------
 Subtotal:                          $8.75
 Tax (8%):                          $0.70
 Tip (15%):                         $1.31
==========================================
 TOTAL:                            $10.76
==========================================

Thank you for visiting! Have a great day! ☕
```

---

## 🚀 Bonus Challenges

Once you finish the main exercise, try these extensions:

1. **Remove an item:** Add a menu option that lets the customer remove a drink from their order.                    ✅ 
2. **Quantity:** Let the customer order more than one of the same drink (add a `quantity` attribute to `Order`).    ✅ 
3. **Loyalty discount:** If the customer orders 3 or more items, apply a 5% discount.                               ✅ 
4. **Specials:** Add a `daily_special` attribute to `Cafe` and display it at the top of the menu.                   ✅ 
5. **Save the receipt:** Write the bill to a `.txt` file instead of just printing it.                               ✅ 

---

## 🗺️ Class Diagram (Quick Reference)

```
+---------------------------+
|         Coffee            |
+---------------------------+
| name: str                 |
| description: str          |
| base_price: float         |
+---------------------------+
| __str__() -> str          |
+---------------------------+

+---------------------------+
|          Order            |
+---------------------------+
| coffee: Coffee            |
| size: str                 |
| price: float              |
+---------------------------+
| calculate_price() -> float|
| __str__() -> str          |
+---------------------------+

+---------------------------+
|           Cafe            |
+---------------------------+
| name: str                 |
| menu: list[Coffee]        |
| orders: list[Order]       |
| tax_rate: float           |
+---------------------------+
| add_to_menu(coffee)       |
| display_menu()            |
| display_sizes()           |
| add_order(coffee, size)   |
| calculate_subtotal()      |
| print_bill(tip_percent)   |
+---------------------------+
```



*Enjoy your coffee! ☕*