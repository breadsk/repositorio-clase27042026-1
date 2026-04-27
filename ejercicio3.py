
# nombre = "ana"#nombre
# largo = len(nombre)
# print(largo)
print("=" * 10)
frase = "Hola Mundo"
frase = frase.lower()
nueva = frase.replace("hola","chao")
frase = nueva.split()
lista_palabras = []
for palabra in frase:
    lista_palabras.append(palabra.capitalize())

nuevaFrase = " ".join(lista_palabras)
print(nuevaFrase)
    