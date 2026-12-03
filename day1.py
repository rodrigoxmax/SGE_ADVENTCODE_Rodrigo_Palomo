from pathlib import Path
base=Path(__file__).resolve().parent
ruta=base/"input.txt"
lista=[]
with open(ruta,"r", encoding="utf8") as f:
    
    for n in f:
        limpia=n.strip()
        lista.append(limpia)





por_numero={}
for numerorepe in lista:
    por_numero[numerorepe]=por_numero.get(numerorepe,0)+1

print(por_numero)
ignorados=[]
top_3=[]
#Primera Parte

for _ in range(3):
    numeros_masrepe=None
    max_repe=0

    for numero, rep in por_numero.items():
        if numero in ignorados:
            continue
        if rep>max_repe:
            max_repe=rep
            numeros_masrepe=numero

    ignorados.append(numeros_masrepe)
    top_3.append((numeros_masrepe,max_repe))


    
    
print(top_3)

resultado=int(top_3[0][0])*int(top_3[1][0])*int(top_3[2][0])


    

print(f"el resultado de la multiplicacion de los tres numeros con mas repeticiones es de {resultado}")

#Segunda parte
top_32=[]
for _ in range(3):
    numeros_masrepe2=None
    max_repe2=7

    for numero, rep in por_numero.items():
        if numero in ignorados:
            continue
        if rep<max_repe:
            max_repe2=rep
            numeros_masrepe2=numero

    ignorados.append(numeros_masrepe2)
    top_32.append((numeros_masrepe2,max_repe2))


    
    
print(top_32)

resultado=int(top_32[0][0])*int(top_32[1][0])*int(top_32[2][0])


    

print(f"el resultado de la multiplicacion de los tres numeros con menos repeticiones es de {resultado}")

