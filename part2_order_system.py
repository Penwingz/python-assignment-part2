

import copy

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}






var_Categories = []
for var_ItemName, var_ItemInfo in menu.items():
    var_Cat = var_ItemInfo["category"]
    if var_Cat not in var_Categories:
        var_Categories.append(var_Cat)


for var_Cat in var_Categories:
    print(f"\n===== {var_Cat} =====")
    for var_ItemName, var_ItemInfo in menu.items():
        if var_ItemInfo["category"] == var_Cat:
            var_AvailLabel = "[Available]" if var_ItemInfo["available"] else "[Unavailable]"
            print(f"{var_ItemName:<18} ₹{var_ItemInfo['price']:.2f}   {var_AvailLabel}")


var_TotalItems     = len(menu)
var_AvailableCount = sum(1 for v in menu.values() if v["available"])  # count available only
var_MostExpensiveName  = ""
var_MostExpensivePrice = -1  # start at -1 so first real price always wins
for var_ItemName, var_ItemInfo in menu.items():
    if var_ItemInfo["price"] > var_MostExpensivePrice:
        var_MostExpensivePrice = var_ItemInfo["price"]
        var_MostExpensiveName  = var_ItemName
var_CheapItems = [(name, info["price"]) for name, info in menu.items() if info["price"] < 150]


print(f"\n  Total items on menu    : {var_TotalItems}")
print(f"  Available items        : {var_AvailableCount}")
print(f"  Most expensive item    : {var_MostExpensiveName} (₹{var_MostExpensivePrice:.2f})")
print(f"  Items under ₹150       :")
for var_CheapName, var_CheapPrice in var_CheapItems:
    print(f"      {var_CheapName} — ₹{var_CheapPrice:.2f}")






cart = []

def add_to_cart(var_CartList, var_ItemToAdd, var_Qty):
    if var_ItemToAdd not in menu:
        print(f"  ✗ '{var_ItemToAdd}' is not on the menu.")
        return
    if not menu[var_ItemToAdd]["available"]:
        print(f"  ✗ '{var_ItemToAdd}' is currently unavailable.")
        return
    for var_CartEntry in var_CartList:
        if var_CartEntry["item"] == var_ItemToAdd:
            var_CartEntry["quantity"] += var_Qty
            print(f"  ✓ Updated '{var_ItemToAdd}' quantity to {var_CartEntry['quantity']}")
            return
    var_UnitPrice = menu[var_ItemToAdd]["price"]
    var_CartList.append({"item": var_ItemToAdd, "quantity": var_Qty, "price": var_UnitPrice})
    print(f"  ✓ Added '{var_ItemToAdd}' x{var_Qty} to cart")


def remove_from_cart(var_CartList, var_ItemToRemove):
    for var_Idx, var_CartEntry in enumerate(var_CartList):
        if var_CartEntry["item"] == var_ItemToRemove:
            var_CartList.pop(var_Idx)
            print(f"  ✓ Removed '{var_ItemToRemove}' from cart")
            return
    print(f"  ✗ '{var_ItemToRemove}' is not in the cart.")


def update_cart_qty(var_CartList, var_ItemName, var_NewQty):
    for var_CartEntry in var_CartList:
        if var_CartEntry["item"] == var_ItemName:
            var_CartEntry["quantity"] = var_NewQty
            print(f"  ✓ Updated '{var_ItemName}' quantity to {var_NewQty}")
            return
    print(f"  ✗ '{var_ItemName}' is not in the cart.")


def print_cart_state(var_CartList):
    if not var_CartList:
        print("  [Cart is empty]")
    else:
        for var_Entry in var_CartList:
            var_LineTotal = var_Entry["quantity"] * var_Entry["price"]
            print(f"    {var_Entry['item']:<20} x{var_Entry['quantity']}  ₹{var_LineTotal:.2f}")




print("\n>> Add 'Paneer Tikka' x2")
add_to_cart(cart, "Paneer Tikka", 2)
print_cart_state(cart)

print("\n>> Add 'Gulab Jamun' x1")
add_to_cart(cart, "Gulab Jamun", 1)
print_cart_state(cart)

print("\n>> Add 'Paneer Tikka' x1 again (should update quantity to 3)")
add_to_cart(cart, "Paneer Tikka", 1)
print_cart_state(cart)

print("\n>> Try to add 'Mystery Burger' (not on menu)")
add_to_cart(cart, "Mystery Burger", 1)
print_cart_state(cart)

print("\n>> Try to add 'Chicken Wings' (unavailable)")
add_to_cart(cart, "Chicken Wings", 1)
print_cart_state(cart)

print("\n>> Remove 'Gulab Jamun'")
remove_from_cart(cart, "Gulab Jamun")
print_cart_state(cart)


print("\n========== Order Summary ==========")

var_Subtotal = 0.0  # accumulate line totals before tax
for var_CartEntry in cart:
    var_LineTotal  = var_CartEntry["quantity"] * var_CartEntry["price"]
    var_Subtotal  += var_LineTotal
    print(f"{var_CartEntry['item']:<19} x{var_CartEntry['quantity']}    ₹{var_LineTotal:.2f}")

var_GstRate    = 0.05
var_GstAmt     = round(var_Subtotal * var_GstRate, 2)
var_GrandTotal = round(var_Subtotal + var_GstAmt, 2)

print("------------------------------------")
print(f"{'Subtotal:':<25} ₹{var_Subtotal:.2f}")
print(f"{'GST (5%):':<25} ₹{var_GstAmt:.2f}")
print(f"{'Total Payable:':<25} ₹{var_GrandTotal:.2f}")
print("====================================")





var_InventoryBackup = copy.deepcopy(inventory)
inventory["Paneer Tikka"]["stock"] = 999
print("\n  [Deep Copy Demo] Temporarily set inventory['Paneer Tikka']['stock'] = 999")
print(f"  Live inventory stock   : {inventory['Paneer Tikka']['stock']}")
print(f"  Backup inventory stock : {var_InventoryBackup['Paneer Tikka']['stock']}")
print("  ✓ Backup is unaffected — deep copy works correctly!")
inventory["Paneer Tikka"]["stock"] = 10
print("  [Restored inventory back to original: stock = 10]")
for var_CartEntry in cart:
    var_ItemName     = var_CartEntry["item"]
    var_QtyNeeded    = var_CartEntry["quantity"]
    var_StockOnHand  = inventory[var_ItemName]["stock"]
    if var_StockOnHand >= var_QtyNeeded:
        inventory[var_ItemName]["stock"] -= var_QtyNeeded
        print(f"  ✓ Deducted {var_QtyNeeded} of '{var_ItemName}' — remaining: {inventory[var_ItemName]['stock']}")
    else:
        print(f"  ⚠ Insufficient stock for '{var_ItemName}'. Needed {var_QtyNeeded}, had {var_StockOnHand}. Deducting only {var_StockOnHand}.")
        inventory[var_ItemName]["stock"] = 0
var_AlertCount = 0
for var_ItemName, var_InvInfo in inventory.items():
    if var_InvInfo["stock"] <= var_InvInfo["reorder_level"]:
        print(f"  ⚠ Reorder Alert: {var_ItemName} — Only {var_InvInfo['stock']} unit(s) left (reorder level: {var_InvInfo['reorder_level']})")
        var_AlertCount += 1
if var_AlertCount == 0:
    print("  All items are above reorder level.")
print(f"\n  {'Item':<20} {'Live Stock':>12} {'Backup Stock':>14}")
print("  " + "-" * 48)
for var_ItemName in inventory:
    var_LiveStock   = inventory[var_ItemName]["stock"]
    var_BackupStock = var_InventoryBackup[var_ItemName]["stock"]
    var_DiffMarker = " ← changed" if var_LiveStock != var_BackupStock else ""
    print(f"  {var_ItemName:<20} {var_LiveStock:>12} {var_BackupStock:>14}{var_DiffMarker}")





def print_revenue_per_day(var_SalesDict):
    print(f"\n{'Date':<14} {'Revenue':>10}")
    print("-" * 26)
    var_BestDate    = ""
    var_BestRevenue = -1
    for var_Date, var_Orders in var_SalesDict.items():
        var_DayRevenue = sum(order["total"] for order in var_Orders)
        print(f"{var_Date:<14} ₹{var_DayRevenue:>8.2f}")
        if var_DayRevenue > var_BestRevenue:
            var_BestRevenue = var_DayRevenue
            var_BestDate    = var_Date
    print(f"\nBest-selling day: {var_BestDate} (₹{var_BestRevenue:.2f})")



print_revenue_per_day(sales_log)
var_ItemOrderCount = {}  # item name → how many orders it appeared in
for var_Date, var_Orders in sales_log.items():
    for var_Order in var_Orders:
        for var_Item in var_Order["items"]:
            if var_Item not in var_ItemOrderCount:
                var_ItemOrderCount[var_Item] = 0
            var_ItemOrderCount[var_Item] += 1
var_TopItem      = ""
var_TopItemCount = -1
for var_Item, var_Count in var_ItemOrderCount.items():
    if var_Count > var_TopItemCount:
        var_TopItemCount = var_Count
        var_TopItem      = var_Item
print(f"\nMost ordered item: '{var_TopItem}' (appeared in {var_TopItemCount} orders)")
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]
print_revenue_per_day(sales_log)
print("\nAll Orders (numbered):")
var_OrderCounter = 1
for var_Date, var_Orders in sales_log.items():
    for var_Order in var_Orders:
        var_ItemsStr = ", ".join(var_Order["items"])
        print(f"{var_OrderCounter}.  [{var_Date}] Order #{var_Order['order_id']}  — ₹{var_Order['total']:.2f} — Items: {var_ItemsStr}")
        var_OrderCounter += 1
