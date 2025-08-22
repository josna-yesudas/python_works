fruits={"a":"apple","b":"banana","c":"cherry","d":"dragon-fruit"}

print(fruits.get("a"))

popped=(fruits.pop("a"))

print(fruits)

all_keys=fruits.keys()

print(all_keys)

for k in all_keys:

    print(k)

for v in fruits.values():

    print(v)

for k,v in fruits.items():

    print(k,v)

fruits.update(o="orange")

print(fruits)