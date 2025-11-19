#Hola profe, este trabajo está hecho en pareja con Edwin Ocampo - 1066280065
def main():
    while True:
        try:
            num_usuarios = int(input("¿Cuántos usuarios quiere registrar? "))
            if num_usuarios > 0:
                break
            else:
                print("El número debe ser mayor a 0")
        except ValueError:
            print("Ingrese un número válido")

    usuarios = {}

    print(f"\nRegistrando {num_usuarios} usuarios")
    for i in range(num_usuarios):
        print(f"\nUsuario {i+1}")
        
        nombre = input("Nombre y apellido: ").strip()
        
        while True:
            cuenta = input("Cuenta bancaria (8+ dígitos): ").strip()
            if cuenta.isdigit() and len(cuenta) >= 8:
                cuenta = int(cuenta)
                break
            else:
                print("La cuenta debe tener al menos 8 dígitos numéricos.")
        
        while True:
            clave = input("Clave de 3 dígitos: ").strip()
            if clave.isdigit() and len(clave) == 3:
                clave = int(clave)
                break
            else:
                print("La clave debe tener exactamente 3 dígitos.")

        usuarios[nombre] = {
            'cuenta': cuenta,
            'clave': clave
        }

    print(f"\nConsulta de usuario")
    usuario = input("Nombre del usuario a consultar: ").strip()

    if usuario not in usuarios:
        print("Usuario no encontrado")
        return

    clave_real = usuarios[usuario]['clave']

    print(f"\nAtacando usuario: {usuario}")
    print("Buscando clave...")

    intentos = 0
    encontrado = False

    for i in range(1000):
        intentos += 1
        if i == clave_real:
            encontrado = True
            break

    if encontrado:
        print(f"\nClave encontrada: {clave_real:03d}")
        print(f"Intentos: {intentos}")
    else:
        print("No se pudo encontrar la clave.")

    print(f"\nInformación de {usuario}:")
    print(f"Cuenta: {usuarios[usuario]['cuenta']}")
    print(f"Clave: {clave_real:03d}\n")


if __name__ == "__main__":
    main()