# d={}
# for i in range(11,26):
#     d[i]=i**2

# dictionary comprehenssion 
# d={i:i**2 for i in range(11,26)}


d={i:"even" if i%2==0 else "odd" for i in range(11,26)}

# dict filtering
# d={i:i**2 for i in range(11,26) if i%2!=0}


print(d)