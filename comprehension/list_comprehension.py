# print squares

arr=[2,3,4,5,6]

squares=[num**2 for num in arr]

print(squares)

# print cubes

arr=[2,3,4,5,6]

cubes=[num**3 for num in arr]

print(cubes)

# print evenlist

even_list=[num for num in arr if num%2==0 ]

print(even_list)

# print oddlist

odd_list=[num for num in arr if num%2!=0]

print(odd_list)

#num greater than 5

num_gt_five=[num for num in arr if num>5]

print(num_gt_five)

# print fruits in uppercase

fruits=["apple","banana","carrot","drumstick"]

new_list=[items.upper() for items in fruits]

print(new_list)