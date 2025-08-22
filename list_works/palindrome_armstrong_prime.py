arr=[153,151,1634,1771,2332]

palindrome_list=[]

armstrong_list=[]

prime_list=[]


def is_armstrong(arr):

    digit_count = len(str(arr))

    original = arr
    
    sum =0

    while(arr!=0):

        digit = arr % 10

        expo = digit ** digit_count

        sum +=expo

        arr=arr //10
    
    return sum==original


arr=[153,151,1634,1771,2332]

for num in arr:

    if is_armstrong(armstrong_list):

        print(armstrong_list)
