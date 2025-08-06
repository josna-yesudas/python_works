# create a function max_odd_num with one parameter num
#that will return largest odd number from num

def max_odd_number(number):

    while(number!=0):
         
         digit= number % 10 

         if digit % 2!=0:
               
               print(number)

               break
         
         number=number//10

max_odd_number(4371)








def max_even_num(number):
     
     while(number!=0):
          
          digit=number %10

          if digit%2==0:

           print(number)

           break
          
          number=number//10
max_even_num(3761)


