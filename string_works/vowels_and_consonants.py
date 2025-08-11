
text=input("enter text:")

vowels="aeiou"

v_count=0

c_count=0

for ch in text:

    if ch in vowels:

        v_count+=1

    elif ch.isalpha():

         c_count+=1

   

print(f"vowel_count={v_count} ,consonant_count={c_count}")

