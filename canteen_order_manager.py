orders = []

for i in range(1, 6):
    order = input(f"Enter Order {i}: ")
    orders.append(order)

print("Original Orders:")
print(orders)

additional_order = input("Enter additional order: ")
orders.append(additional_order)
print("Updated Orders:")
print(orders)

priority_order = input("Enter priority order: ")
orders.insert(0, priority_order)
print("Updated Orders:")
print(orders)

search_item = input("Search for an order: ")
occurrences = orders.count(search_item)
if occurrences > 0:
    first_index = orders.index(search_item)
    print(f"Number of Occurrences: {occurrences}")
    print(f"First Index: {first_index}")
else:
    print("Order not found.")

cancel_item = input("Enter order to cancel: ")
if cancel_item in orders:
    orders.remove(cancel_item)
    print("Updated Orders:")
    print(orders)
else:
    print("Order not found.")

removed_last = orders.pop()
print(f"Last Order Removed: {removed_last}")

orders.sort()

print("===== FINAL ORDER REPORT =====")
print(f"Orders: {orders}")
print(f"Total Remaining Orders: {len(orders)}")
