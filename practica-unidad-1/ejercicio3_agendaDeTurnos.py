### EJ 3: Agenda de turnos con nombres (sin listas) ###
############## Alumno: Facundo González ###############

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

nombre_operador = input("Ingrese nombre del operador > ")
while not nombre_operador.isalpha(): 
    print(" >> Solo se admiten letras << ")
    nombre_operador = input("Ingrese nombre del operador > ")

while True: # menú
    print("""\n### MENÚ ###
1) Reservar turno  2) Cancelar turno  3) Ver agenda del día  4) Ver resumen general  5) Cerrar Sistema""")
    opcion = input("Ingrese su opción > ")
    while opcion == "" or not opcion.isdigit():
        print("\n >> Entrada inválida <<\n")
        opcion = input("Ingrese su opción > ")

    match int(opcion):
        case 1: # reserva turno
            opcion_dia = input("Día a reservar 1=Lunes, 2=Martes > ") # TODO:error handling en el input de opciones 
            nombre = input("Ingrese nombre del paciente > ").lower()

            # validacion de datos
            if not opcion_dia in ["1", "2"] and not nombre.isalpha():
                print("\n >> Ingrese datos válidos << \n")
            else:
                match int(opcion_dia):
                    case 1: # LUNES
                        for i in range(1,5): # verificar si ya tiene un turno
                            if globals()[f"lunes{i}"] == nombre:
                                print("\n >> Usted ya tiene un turno para ese día <<\n")
                                break
                        else:
                            for i in range(1,5): # buscar primer turno libre
                                if globals()[f"lunes{i}"] == "":
                                    globals()[f"lunes{i}"] = nombre
                                    print("\n >> Se le asignó un turno con éxito <<\n")
                                    break
                            else:
                                print("\n >> No existen turnos libres para este día <<\n")

                    case 2: # MARTES
                        for i in range(1,4): # verificar si ya tiene un turno
                            if globals()[f"martes{i}"] == nombre:
                                print("\n >> Usted ya tiene un turno para ese día <<\n")
                                break
                        else:
                            for i in range(1,4): # buscar primer turno libre
                                if globals()[f"martes{i}"] == "":
                                    globals()[f"martes{i}"] = nombre
                                    print("\n >> Se le asignó un turno con éxito <<\n")
                                    break
                            else:
                                print("\n >> No existen turnos libres para este día <<\n")

        case 2: # cancelar turno
            opcion_dia = input("Día del turno 1=Lunes, 2=Martes > ")
            nombre = input("Ingrese nombre del paciente > ").lower()

            # validacion de datos
            if not opcion_dia in ["1", "2"] and not nombre.isalpha():
                print("\n >> Ingrese datos válidos << \n")

            match int(opcion_dia):
                case 1:
                    for i in range(1,5): 
                        if globals()[f"lunes{i}"] == nombre:
                            globals()[f"lunes{i}"] = ""
                            print("\n >> Turno cancelado << \n")
                            break
                    else:
                        print("\n >> Usted no tiene turnos agendados << \n")
                case 2:
                    for i in range(1,4): 
                        if globals()[f"martes{i}"] == nombre:
                            globals()[f"martes{i}"] = ""
                            print("\n >> Turno cancelado << \n")
                            break
                    else:
                        print("\n >> Usted no tiene turnos agendados << \n")
            
        case 3: # agenda del dia
            
            opcion_dia = input("Día a revisar 1=Lunes, 2=Martes > ")

            # validacion de datos
            if not opcion_dia in ["1", "2"] or opcion_dia == "":
                print("\n >> Ingrese datos válidos << \n")

            match int(opcion_dia):
                case 1:
                    print("Turnos del día LUNES:")
                    for i in range(1,5):
                        if globals()[f"lunes{i}"] == "":
                            print(f" {i}: libre")
                        else:
                            print(f" {i}:", globals()[f"lunes{i}"])   
                case 2:
                    print("Turnos del día MARTES:")
                    for i in range(1,4):
                        if globals()[f"martes{i}"] == "":
                            print(f" Turno {i}: libre")
                        else:
                            print(f" {i}:", globals()[f"martes{i}"]) 
            
            
        case 4: # resumen general
            turnos_dia_lunes = 0
            turnos_dia_martes = 0
            
            for i in range(1,5):
                if globals()[f"lunes{i}"] != "":
                    turnos_dia_lunes += 1
            
            for i in range(1,4):
                if globals()[f"martes{i}"] != "":
                    turnos_dia_martes += 1

            mensaje = f"""Resumen General
Día Lunes: {turnos_dia_lunes} turnos reservados, {4-turnos_dia_lunes} libres.
Día Martes: {turnos_dia_martes} turnos reservados, {3-turnos_dia_martes} libres.\n"""
            
            if turnos_dia_lunes > turnos_dia_martes:
                mensaje += "Día con mas turnos: Lunes"
            elif turnos_dia_lunes == turnos_dia_martes:
                mensaje += "Día con mas turnos: EMPATE"
            else:
                mensaje += "Día con mas turnos: Martes"

            print(mensaje)
        case 5:
            exit()
        case _:
            print("\n >> No existe esa opción <<")