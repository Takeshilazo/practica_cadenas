#cadena bailarina una letra es mayuscula y la otra no posicion impar mayuscula posicion par minuscula 
letra =input("escriba una palabra: ")
contar =len(letra)
resultado = []
for i in range(len(letra)): #crea una secunecia con cada letra y len se encarga de contar la cantidad de terminos 
    if i % 2 == 0: #posiciones pares 
        resultado.append(letra[i].upper()) # posicion par comienxa en mayuscula
    else:#OJO EN PROGRA EL CERO ES PAR!!
        resultado.append(letra[i]) # `posicion impar no conviete a mayuscula
#unir loas dos pares e impares

print("".join(resultado))# el join sirve para convertir una lista en string digamos ["e"m"m"a] -> emma
print("EMMA CLARA LAZO LAYME")