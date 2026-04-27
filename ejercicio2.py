
# nombre = input("Ingrese su nombre: ")
# nombre = nombre.title()
# nombre = nombre.strip()

# print(nombre)

# texto = "python es el mejor lenguaje del mundo"
# verdad = texto.replace("python","java")
# print(verdad)

# nombre = "nicolas"#nombre
# nombre = nombre.upper()

# cantidad = len(nombre)
# print(cantidad)

texto = "chao mundo"
texto = texto.split()

lista_palabras = []

for palabra in texto:
    lista_palabras.append(palabra.capitalize())

nuevaFrase = " ".join(lista_palabras)

print(nuevaFrase)
