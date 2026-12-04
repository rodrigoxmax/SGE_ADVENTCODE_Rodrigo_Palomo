from pathlib import Path
base=Path(__file__).resolve().parent
ruta=base/"input2.txt"
lista=[]
movimientos=0
posicion_actual='r'
with open(ruta,"r", encoding="utf-8") as f:
    for letras in list(str(f.read())):
        lista.append(letras)


for i in lista:
    if posicion_actual=='r':
        if i =='r':
            movimientos+=6
            posicion_actual=i
        elif i=='o':
            movimientos+=1
            posicion_actual=i
        elif i=='y':
            movimientos+=2
            posicion_actual=i
        elif i=='g':
            movimientos+=3
            posicion_actual=i
        elif i=='b':
            movimientos+=4
            posicion_actual=i      #roygbv
        elif i=='v':
            movimientos+=5
            posicion_actual=i
    elif posicion_actual=='o':
            if i =='o':
                movimientos+=6
                posicion_actual=i
            elif i=='y':
                movimientos+=1
                posicion_actual=i
            elif i=='g':
                movimientos+=2
                posicion_actual=i
            elif i=='b':
                movimientos+=3
                posicion_actual=i
            elif i=='v':
                movimientos+=4
                posicion_actual=i
            elif i=='r':
                movimientos+=5
                posicion_actual=i
    elif posicion_actual=='y':
            if i =='y':
                movimientos+=6
                posicion_actual=i #roygbv
            elif i=='g':
                movimientos+=1
                posicion_actual=i
            elif i=='b':
                movimientos+=2
                posicion_actual=i
            elif i=='v':
                movimientos+=3
                posicion_actual=i
            elif i=='r':
                movimientos+=4
                posicion_actual=i
            elif i=='o':
                movimientos+=5
                posicion_actual=i
    elif posicion_actual=='g':
            if i =='g':
                movimientos+=6
                posicion_actual=i #roygbv
            elif i=='b':
                movimientos+=1
                posicion_actual=i
            elif i=='v':
                movimientos+=2
                posicion_actual=i
            elif i=='r':
                movimientos+=3
                posicion_actual=i
            elif i=='o':
                movimientos+=4
                posicion_actual=i
            elif i=='y':
                movimientos+=5
                posicion_actual=i
    elif posicion_actual=='b':
            if i =='b':
                movimientos+=6
                posicion_actual=i
            elif i=='v':                #roygbv
                movimientos+=1
                posicion_actual=i
            elif i=='r':
                movimientos+=2
                posicion_actual=i
            elif i=='o':
                movimientos+=3
                posicion_actual=i
            elif i=='y':
                movimientos+=4
                posicion_actual=i
            elif i=='g':
                movimientos+=5
                posicion_actual=i
    elif posicion_actual=='v': #roygbv
            if i =='v':
                movimientos+=6
                posicion_actual=i
            elif i=='r':
                movimientos+=1
                posicion_actual=i
            elif i=='o':
                movimientos+=2
                posicion_actual=i
            elif i=='y':
                movimientos+=3
                posicion_actual=i
            elif i=='g':
                movimientos+=4
                posicion_actual=i
            elif i=='b':
                movimientos+=5
                posicion_actual=i
print(movimientos)


#Parte 2 


lista2=[]

CICLO="roygbv"
COLORES_VALIDOS=set(CICLO)
for i in lista:
    if i in COLORES_VALIDOS:
        lista2.append(i)


def distancia(actual,destino):
    d=(CICLO.index(destino)-CICLO.index(actual)) %6
    if d==0:
        return 6
    else:
        return d

total=0
while lista2:
    mejor_letra=None
    mejor_dist=-1
    for letra in lista2:
        d= distancia(posicion_actual,letra)
        if d>mejor_dist:
            mejor_dist=d
            mejor_letra=letra
    total+=mejor_dist
    posicion_actual=mejor_letra
    lista2.remove(mejor_letra)

print(total)
    