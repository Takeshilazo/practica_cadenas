a =input("escriba cualquier frase: ")
b =input("escriba lo que desar buscar en frase: ")
lista1 = a.split()
resultado = []
for i,i1 in enumerate(lista1):
  
       
 for posicion,i2 in enumerate(i1):
    if i2 == b:
        resultado.append((i, posicion))

print(f"la posicion{resultado}")  
print("emma clara lazo layme")