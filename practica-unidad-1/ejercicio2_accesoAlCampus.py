### EJ 2: Acceso al campus y menú seguro ###
######### Alumno: Facundo González #########

intentos_maximos = 3
intentos_actuales = 1
usuario_correcto = "alumno"
clave_correcta = "python123"

usuario_ingresado = input("Ingrese usuario > ")
clave_ingresada = input("Ingrese clave > ")

while not usuario_ingresado == usuario_correcto and not clave_ingresada == clave_correcta:
    if intentos_actuales >= intentos_maximos:
        print(" >> Cuenta bloqueada << ")
        exit()
    print(f" >> Credenciales incorrectas | Intento {intentos_actuales}/{intentos_maximos} << ")
    usuario_ingresado = input("Ingrese usuario > ")
    clave_ingresada = input("Ingrese clave > ")
    intentos_actuales += 1
print("Acceso concedido\n")

menu_activo = True
while menu_activo:
    print("""1) Estado  2) Cambiar clave  3) Mensaje  4) Salir""")
    opcion = input("Opcion > ")

    if opcion.isdigit() and opcion in ["1", "2", "3", "4"]:
        match int(opcion):
            case 1:
                print(" Inscripto ")
            case 2:
                nueva_clave = input("Ingrese su clave nueva > ")
                if len(nueva_clave) >= 6 and nueva_clave == input("Vuelva a ingresarla > "):
                    print(" >> Clave cambiada con éxito <<")
                else:
                    print(">> Error: debe contener al menos 6 caracteres <<") 
            case 3:
                print('\n\t "El código no funciona hasta que funciona" \n')
            case 4:
                exit()
    else:
        print(" \n>> Ingrese un número entre 1 y 4 <<\n")