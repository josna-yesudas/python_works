product={"code":123,"title":"linen shirt","brand":"allensolly","price":8000,"offer":1000}

#add offer as 1000 if offer exist else update offer +500
if "offer" in product:

    product["offer"]+=500

else:

    product["offer"]=1000

print(product)