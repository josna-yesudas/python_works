# create a function last_digit_max with two parameters num1 and num2
# function should return num1 if last digit of num1 is greater than num 
# else return num2
#   
def last_digit_max(num1,num2):

    num1_last_digit= num1 % 10

    num2_last_digit= num2 % 10

    if num1_last_digit>num2_last_digit:

         return num1
    
    else:
         return num2

print(last_digit_max(179,871))


# simple step

def last_digit_max(num1,num2):
     
     return num1 if num1 % 10> num2 % 10 else num2

print(last_digit_max(171,879))
