orders=["tea","dosa","tea","ghee-roast","tea","coffee","tea","idly"]

order_dict={item:orders.count(item) for item in orders}

print(order_dict)