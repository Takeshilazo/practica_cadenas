palabra1 =input("escriba otra frase: ")
palabra2 =input("escriba otra frase:")
separados1 =palabra1.split() # lo convierte en una lsita de  cadenas 
separados2 =palabra2.split()
resultado = []
max_long = max(len(separados1),len(separados2))
for i in range(max_long):
    if i < len(separados1):
        resultado.append(separados1[i])
    if  i < len(separados2):
        resultado.append(separados2[i])
intercalado = " ".join(resultado)#une la lista depalabras en un solo string
print(f"frase intercalada {intercalado}")
print("EMMA CLARA LAZO LAYME")
#ejemplo 
# palabra1 = hola emma  palabra2 = como estas
# separados1 = ["hola", "emma"]  -> separados2 = ["como", "estas"]
# en max_long ) busca cual de las dos listas tiene  nas palabras y devuelve el mayor 
# los dos tieene el max_long porque los dos son (2)
# FOR en el for va usar al "max_long" se va a repetir entonces 9 veces 
# en el IF va a ir iterando con la ayuda de len lo que hara es devolver el (# de palabras en lista)
#ejemplo sepado 1 ["hola", "emma"] -> len(separados1)=2
# lo que hara los if 
# i = 0 [hola] se guarda en appened [] en ele separado1 en el otro  i = 0 [como] se guarda en appened []
# resultado = ["hola","como"]
# i = 1 [emma] se guarda en appened [] en el sepaeadoe 1 en el otro i  =1 [estas] se gurada en appened [
#resultado = ["hola","como","emma","estas"]
#lo que hace join ["]hola","como","emma","estas"] lo convierte en -> hola como emma estas
