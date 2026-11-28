PRICE_LIST = {
    "rice": {"price": 280, "unit": "kg", "name": "Rice"},
    "milk": {"price": 220, "unit": "carton", "name": "Milk"},
    "eggs": {"price": 35, "unit": "egg", "name": "Eggs"},
}


def calculate_subtotal(items):
    subtotal = 0
    for item in items:
        subtotal = subtotal + item["quantity"] * item["price"]
    return subtotal


def main():
    items = []
    product_count = int(input("How many products? "))

    if product_count < 1 or product_count > 3:
        print("Error: enter a product count from 1 to 3.")
    else:
        valid_order = True

        for number in range(product_count):
            product_name = input("Product: ").strip().lower()

            if product_name in PRICE_LIST:
                quantity = float(input("Quantity: "))
                if quantity > 0:
                    found_item = False
                    for item in items:
                        if item["product"] == product_name:
                            item["quantity"] = item["quantity"] + quantity
                            found_item = True

                    if found_item == False:
                        item = {
                            "product": product_name,
                            "name": PRICE_LIST[product_name]["name"],
                            "unit": PRICE_LIST[product_name]["unit"],
                            "quantity": quantity,
                            "price": PRICE_LIST[product_name]["price"],
                        }
                        items.append(item)
                else:
                    print("Error: quantity must be greater than zero.")
                    valid_order = False
            else:
                print("Error: unknown product. Choose Rice, Milk, or Eggs.")
                valid_order = False

        if valid_order:
            for item in items:
                cost = item["quantity"] * item["price"]
                quantity_text = format(item["quantity"], "g")
                print(item["name"] + " (" + quantity_text + " " + item["unit"] + "): Rs. " + format(cost, ".2f"))

            subtotal = calculate_subtotal(items)
            if subtotal >= 1000:
                discount = subtotal * 0.10
            else:
                discount = 0

            final_bill = subtotal - discount
            print("Subtotal: Rs. " + format(subtotal, ".2f"))
            print("Discount: Rs. " + format(discount, ".2f"))
            print("Final bill: Rs. " + format(final_bill, ".2f"))


if __name__ == "__main__":
    main()
