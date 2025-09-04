from pyscript import display

restaurant_name = "Early Bird"
owner_name = "Dwayne Kyle B.Evangelista"
year_established = 2010
popular_item_price = 350
has_delivery = True
product_names = ["Burger", "Pizza", "Pasta"]
business_hours = ("9:00 AM", "5:00 PM")
menu_prices = [("Burger", 350), ("Pizza", 800), ("Pasta", 580), ("Salad", 340), ("Fries", 220)]




display(f"Owner: {owner_name}", )
display(f"Year Established: {year_established}", )
display(f"Business Hours: {business_hours[0]} - {business_hours[1]}", )

display("Menu Prices:", )
for item, price in menu_prices:
    display(f"{item} - ₱{price}", )




