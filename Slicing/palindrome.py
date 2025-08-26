arr=["word","madam","racecar","car"]

for word in arr:

    if word==word[::-1]:

        print(word)

palindrome_words=[w for w in arr if  w ==w[::-1]]

print(palindrome_words)

reversed_array=arr[::-1]

print(reversed_array)