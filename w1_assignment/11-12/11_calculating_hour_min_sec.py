totalSec=int(input())
hour=totalSec//3600
min=(totalSec-hour*3600)//60
sec=totalSec-hour*3600-min*60
print(hour,":",min,":",sec,sep="")