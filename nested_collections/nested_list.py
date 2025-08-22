
bikes=[
    ["passion-pro","hero",89000,"petrol",125],
    ["passion-plus","hero",89000,"petrol",125],
    ["activa","honda",120000,"petrol",125],
    ["xpulse","hero",139000,"petrol",150],
    ["hunter","re",200000,"petrol",350],
    ["metor","re",230000,"petrol",350],
    ["triumph-speed-400x","triumph",300000,"petrol",400],
    ["S1 pro","OLA",140000,"ev",120],
    ["ather-450x","ather",160000,"ev",150]
]

all_bikes_name=[b[0]for b in bikes]

print(all_bikes_name)

all_bikes_price=[b[2]for b in bikes]

print(all_bikes_price)

fuel_variants={b[3]for b in bikes}

print(fuel_variants)

price_filter=[b[0]for b in bikes if b[2]>100000]

print(price_filter)

price_filter_2=[b[0]for b in bikes if b[2]<100000]

print(price_filter_2)

ev_bikes=[b[0]for b in bikes if b[3]=="ev"]

print(ev_bikes)

def get_price(lst):

    return lst[2]

costly_bike=max(bikes,key=get_price)

print(costly_bike)

low_cost_bike=min(bikes,key=get_price)

print(low_cost_bike)