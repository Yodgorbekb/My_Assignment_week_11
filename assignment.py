"""
Assalomu alaykum!!!
This is my week 11 assigment from Computer programming 1
Name: Boltayev Yodgorbek
Group: FMC05

"""


def read_amount(text):
    space = text.strip()
    number = int(space)
    if not space.isdigit():
        raise ValueError("amount must be a whole number")
    elif number < 1 or number > 4:
        raise ValueError("amount must be from 1 to 4")
    else:
        return number
    
assert read_amount(" 3 ") == 3
assert read_amount("4") == 4


def sell(stock, part, amount):
    item = stock[part]
    if amount > item:
        raise ValueError(f"only {item} left")
    stock[part] -= amount
        
test = {"filter": 3, "bulb": 3}
sell(test, "filter", 2)
assert test == {"filter": 1, "bulb": 3}


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'part: amount'")
    part, amount = line.split(":")
    item = part.strip().lower()
    number = read_amount(amount)
    sell(stock, item, number)
        
    return (item, number)
        
test = {"filter": 3, "bulb": 3}
assert handle_line(test, " Filter : 3") == ("filter", 3)
assert test == {"filter": 0, "bulb": 3}

stock = {
    "filter": 3, 
    "bulb": 3, 
    "wiper": 2, 
    "mirror": 2
}

sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, sale)
        part, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown part {error}")
    else:
        sold[part] = sold.get(part, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")

print(f"Accepted: {accepted}, Rejected: {rejected}")

if not sold:
    print("Sold: none")
else:
    sold_list = [f"{part}: {qty}" for part, qty in sold.items()]
    print(f"Sold: {', '.join(sold_list)}")

    best_seller = ""
    most_sold = 0
    for part, qty in sold.items():
        if qty > most_sold:
            most_sold = qty
            best_seller = part
    print(f"Best seller: {best_seller}")

out_of_stock = [part for part, qty in stock.items() if qty == 0]
if not out_of_stock:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
