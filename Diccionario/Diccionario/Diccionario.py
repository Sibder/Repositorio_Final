persona = {
    "nombre": "Carlos",
    "edad": 28,
    "profesion": "Ingeniero"
    }

print("Diccionario inicial:")
print(persona)

# 2. Adicionar un elemento al diccionario
persona["ciudad"] = "Bogotá"
print("\nDiccionario después de agregar 'ciudad':")
print(persona)

# 3. Eliminar un elemento del diccionario
del persona["edad"]
print("\nDiccionario después de eliminar 'edad':")
print(persona)

# 4. Uso de input para solicitar información al usuario
print("\n--- Solicitud de información al usuario ---")
nombre_usuario = input("Por favor ingresa tu nombre: ")
print("Hola,", nombre_usuario)

# 5. Crear varios tipos de bucles for

# a) Bucle for normal
print("\nBucle for normal:")
for i in range(5):
    print(i)

# b) Bucle for con paso (step)
print("\nBucle for con paso de 2:")
for i in range(0, 10, 2):
    print(i)

# c) Bucle for con un solo argumento
print("\nBucle for con un solo argumento:")
for i in range(4):
    print(i)