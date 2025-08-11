name="luminar"

new_name=name.capitalize()

print(new_name)


name="LUMINAR TECHNOLAB"

new_name=name.casefold()

print(new_name)




name="LUMINAR TECHNOLAB"

new_name=name.index("TECH")

print(new_name)



name="LUMINAR TECHNOLAB"

new_name=name.index("LAB")

print(new_name)



name="luminar"

new_name=name.isalpha()

print(new_name)


name="luminar"
print(name.isdigit())



name="luminar1"
print(name.isalnum())


name="string\n"

trimmed=name.strip("\n")

print(trimmed)

data="hello world luminar technolab"

words=data.split(",")

print(words)