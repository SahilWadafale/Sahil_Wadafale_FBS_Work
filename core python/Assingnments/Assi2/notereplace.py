# Rs replace with notes 

rs = 4856

tth = rs//2000
rtth = rs%2000

fh = rtth//500
rfh = rtth%500

th = rfh//200
rth = rfh%200

oh = rth//100
roh = rth%100

f=roh//50
rf=roh%50

tw = rf//20
rtw = rf%20

tn = rtw//10
rtn = rtw%10

totalnotes = tth + fh + th + oh + f + tw + tn

print("Total Rs:", rs)
print("Total Notes:", totalnotes)