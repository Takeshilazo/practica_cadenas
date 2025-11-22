palabra = input("Escriba lo que sea: ")
resultado = ""

for i in range(len(palabra)):#para que itere letra por letra 
    letra_actual = palabra[i]
    
    if letra_actual.lower() in 'aeiou':  # Solo usamos .lower() para la comparación
        if i > 0:   
            resultado += palabra[i-1]    # Usamos la letra ORIGINAL (sin .lower())
    else:
        resultado += letra_actual         # Usamos la letra ORIGINAL

print(f"Original: {palabra}  Modificado: {resultado}")
print("emma clara lazo layme")