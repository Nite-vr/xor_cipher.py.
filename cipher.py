import random 

def encripDesencrip(Input, xorKey):
    resultado = ""
    for char, clave in zip(Input, xorKey):
        resultado += chr(ord(char) ^ ord(clave))    
    return resultado

cadena = "Hola"

key = ""
for _ in range(len(cadena)):
    key += random.choice(['0', '1'])

cifrado = encripDesencrip(cadena, key)
descifrado = encripDesencrip(cifrado, key)

print(f"Original: {cadena}")
print(f"Clave: {key}") 
print(f"Cifrado: {cifrado}")
print(f"Descifrado: {descifrado}")