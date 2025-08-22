text="hello hai hello hai hai"

#step 1:split text into words

words=text.split(" ")

#step 2:create an empty dictionary

wc={}

#step 3:extract each word from words

for w in words:
    # add w as key and value as 1 if w not exist else update as current value +1

    if w in wc:

        wc[w]+=1 #update

    else:

        wc[w]=1 #add

print(wc)