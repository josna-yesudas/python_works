text="goodmorning"

ch_count={}

for ch in text:

    if ch in ch_count:

        ch_count[ch]+=1

        break

    else:

        ch_count[ch]=1

print(ch_count)



