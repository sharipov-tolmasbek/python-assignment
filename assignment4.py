
stock = {"ball": 6, "puzzle": 4, "doll": 7, "robot": 3}

sold = {}
accepted = 0
rejected = 0


def read_amount(text):
    text = text.strip()

    if not text.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text)

    if amount < 1 or amount > 8:
        raise ValueError("amount must be from 1 to 8")

    return amount


def sell(stock, toy, amount):
    remaining = stock[toy]

    if amount > remaining:
        raise ValueError(f"only {remaining} left")

    stock[toy] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'toy: amount'")

    toy, amount_text = line.split(":")

    toy = toy.strip().lower()
    amount = read_amount(amount_text)

    sell(stock, toy, amount)

    sale_record = (toy, amount)

    return sale_record


while True:
    line = input("Enter a sale: ")

    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)
        toy, amount = sale_record

        sold[toy] = sold.get(toy, 0) + amount
        accepted += 1

        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown toy {error}")


print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")

    for toy, amount in sold.items():
        print(f"  {toy}: {amount}")

    best_seller = max(sold, key=sold.get)

    print(f"Best seller: {best_seller} ({sold[best_seller]} toys)")

else:
    print("Sold: none")


out_of_stock = []

for toy, amount in stock.items():
    if amount == 0:
        out_of_stock.append(toy)

if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")
