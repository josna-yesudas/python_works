from random import randint

target=randint(1,10)

attempts=0


while True: 

    attempts+=1

    number=int(input("Guess the number:"))

    if number==target:
         
         print(attempts,"times")
         
         print("congrats")

         break

