
#print("=" * 60)
#         0123456
nombre = "nicolas"
#print(nombre[-1])
#print(len(nombre))


#         01234
#nombre = "nicolas"
#               desde hasta
#recorte = nombre[0:4]
#print(recorte)

texto = "Hola, Mundo! Bienvenido a Python. Python es increíble. "
# Aplicando métodos
texto_procesado = texto.strip() # Elimina espacios iniciales y finales
texto_min = texto_procesado.lower() # Convierte todo el texto a minúsculas
texto_may = texto_procesado.upper() # Convierte todo el texto a mayúsculas
texto_reemplazado = texto_min.replace("python", "java") # Reemplaza "python" por "programación"
posicion_mundo = texto_reemplazado.find("mundo") # Encuentra la posición de la palabra "mundo"
palabras_lista = texto_reemplazado.split() # Divide el texto en una lista de palabras

#            0       1         2        3
colores = ["rojo","verde","amarillo","azul"]

for color in colores:
    print(color)

autos = ["suzuki","chevrolet","chery"]


#print(texto_procesado)
