python3 -c "
from cfg import C
for v in (2,3,4,5,6,7):
    n=round(C[v]['end']*30)
    for a in range(0,n,300):print(v,a,min(n,a+300))" | xargs -P4 -n3 sh -c 'V=$0 python3 r.py $1 $2 2>>err.log || echo "EROARE $0 $1"'
echo gata
