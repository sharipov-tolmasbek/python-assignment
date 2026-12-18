
import json
from math import ceil


def parse_line(line):
    line = line.strip("\n")
    parts = line.split(",")

    if len(parts) != 2:
        raise ValueError("expected 2 values")

    colour = parts[0].strip().lower()
    litres_text = parts[1].strip()

    if not litres_text.isdigit():
        raise ValueError("litres must be a whole number")

    litres = int(litres_text)

    if litres < 1 or litres > 100:
        raise ValueError("litres must be from 1 to 100")

    row_entry = (colour, litres)
    return row_entry


def vans_needed(litres):
    return ceil(litres / 30)


def load_totals(filename):
    try:
        with open(filename, "r") as file:
            totals_map = json.load(file)
            return totals_map

    except FileNotFoundError:
        return {}


# Load previous totals
totals = load_totals("totals.json")

lines = []
found = True

try:
    with open("today.csv", "r") as file:
        file.readline()

        lines = file.readlines()

except FileNotFoundError:
    print("File today.csv not found")
    found = False


if found:

    accepted = 0
    rejected = 0
    today_litres = 0
    errors = []

    for line_number, line in enumerate(lines, start=2):

        if line.strip() == "":
            continue

        try:
            colour, litres = parse_line(line)

            totals[colour] = totals.get(colour, 0) + litres

            today_litres += litres
            accepted += 1

        except ValueError as error:
            rejected += 1

            errors.append(
                f"line {line_number}: {error}"
            )

    # Write errors
    with open("errors.txt", "w") as file:
        file.write("\n".join(errors))

    # Save updated totals
    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    # Save history
    with open("history.txt", "a") as file:
        file.write(
            f"{accepted} accepted, {rejected} rejected, "
            f"{today_litres} litres\n"
        )

    # Print results
    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Litres today: {today_litres}")
    print(f"Vans needed: {vans_needed(today_litres)}")

    # Print totals
    if len(totals) == 0:
        print("Totals: none")

    else:
        print("Totals:")

        for colour, litres in totals.items():
            print(f"  {colour}: {litres}")

        # Find top colour
        top_colour = max(totals, key=totals.get)

        print(
            f"Top colour: {top_colour} "
            f"({totals[top_colour]} litres)"
        )
