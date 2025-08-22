text="A B C A B B"

word=text.split(" ")

wc={}

for w in word:

    if w in wc:

        wc[w]+=1

        break

    else:

        print(w)






    