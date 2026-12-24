products = {
    "Rice": 60,
    "Sugar": 45,
    "Milk": 30,
    "Oil": 150,
    "Biscuits": 20,
    "Soap": 35
}

print("Welcome to Retail Billing System")
print("Available Products:")
for product, price in products.items():
    print(product,"- Rs.", price)

cart = []
while True:
    name = input("\nEnter product name (or 'done' to finish): ")
    if name == "Done":
        break
    if name in products:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
         print("Please enter a valid quantity!")
         continue
        price= products[name]
        total= price * quantity
        cart.append({
            "name": name,
            "price": price,
            "quantity": quantity,
            "total": total
        })
        print("Product added successfully!")
    else:
        print("Product not available!")

subtotal = 0
for item in cart:
    subtotal = subtotal + item["total"]
discount = 0
if subtotal >= 1000:
    discount = subtotal * 0.10
taxable_amount = subtotal - discount
gst = taxable_amount * 0.05
final_amount = taxable_amount + gst
print("\nSubtotal: Rs.", subtotal)
print("Discount: Rs.", discount)
print("GST (5%): Rs.", gst)
print("Final Amount: Rs.", final_amount)
print("\n==========================================")
print("              RETAIL BILL")
print("==========================================")
print("Product\t\tPrice\tQuantity\tTotal")
print("------------------------------------------")
for item in cart:
    print(item["name"], "\t\t", item["price"], "\t",
          item["quantity"], "\t\t", item["total"])
print("------------------------------------------")
print("Subtotal: Rs.", round(subtotal, 2))
print("Discount: Rs.", round(discount, 2))
print("GST (5%): Rs.", round(gst, 2))
print("------------------------------------------")
print("Final Amount: Rs.", round(final_amount, 2))
print("==========================================")
print("       Thank you for shopping!")
print("==========================================")