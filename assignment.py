stock = {"tomato": 10, "cucumber": 8, "melon": 12, "eggplant": 6}


def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 15:
        raise ValueError("amount must be from 1 to 15")
    return amount


def sell(stock, plant, amount):
    left = stock[plant]  # yo'q bo'lsa KeyError ko'tariladi
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[plant] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'plant: amount'")
    plant_part, amount_part = line.split(":")
    plant = plant_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, plant, amount)
    sale_record = (plant, amount)
    return sale_record


# Test
assert read_amount(" 3 ") == 3
assert read_amount("15") == 15

test = {"tomato": 10, "cucumber": 8}
sell(test, "tomato", 2)
assert test == {"tomato": 8, "cucumber": 8}

test = {"tomato": 10, "cucumber": 8}
assert handle_line(test, " Tomato : 3") == ("tomato", 3)
assert test == {"tomato": 7, "cucumber": 8}

# Main
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        plant, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown plant {error}")
    else:
        sold[plant] = sold.get(plant, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    best_plant = None
    best_amount = 0
    for plant, amount in sold.items():
        print(f"  {plant}: {amount}")
        if amount > best_amount:
            best_plant = plant
            best_amount = amount
    print(f"Best seller: {best_plant} ({best_amount} seedlings)")
else:
    print("Sold: none")

empty = [plant for plant, left in stock.items() if left == 0]
if empty:
    print(f"Out of stock: {', '.join(empty)}")
else:
    print("Out of stock: none")