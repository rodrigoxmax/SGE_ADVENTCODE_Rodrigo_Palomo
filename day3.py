from pathlib import Path
base=Path(__file__).resolve().parent
ruta=base/"intput3.txt"
lista=[]

with open(ruta,"r", encoding="utf-8") as f:
    for l in f:
        if  not l.strip():
            continue
           
        limpia=l.rstrip("\r\n")
        lista.append(limpia)
arboles=set()
for r in range(len(lista)):
    fila=lista[r]
    for c in range (len(fila)):
        ch=fila[c]
        if ch =="#":
            
            arboles.add((r,c))

resta1=0
resta2=0
cuadrados=0

num_colum=0
num_filas=len(lista)
for fila in lista:
    if len(fila)> num_colum:
        num_colum=len(fila)

for r, c in arboles:
    abajo=num_filas-1-r

    derecha=num_colum-1-c
    if abajo<derecha:
        max_d=abajo
    else:
        max_d=derecha

    for d in range(1, max_d+ 1):
        
        if((r,c+d) in arboles and(r+d,c) in arboles and(r+d, c+d) in arboles):
            cuadrados+=1
print (cuadrados)
cuadrados2=0
for r1, c1 in arboles:
    for r2, c2 in arboles:
        
        if(r1,c1)==(r2,c2):
            continue
        resta1=r1-r2
        resta2=c1-c2
        if((r1-resta2, c1+resta1) in arboles and (r2-resta2, c2+resta1) in arboles ):
            cuadrados2+=1
       
    
totaldecuadrados=cuadrados2//4   
   

print(totaldecuadrados)
        



        