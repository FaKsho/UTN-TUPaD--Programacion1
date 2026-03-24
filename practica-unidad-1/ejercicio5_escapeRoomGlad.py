### EJ 5: Escape Room: La arena del gladiador ###
########### Alumno: Facundo González ############

import time

nombre_jugador = input("Ingresá tu nombre > ")
while not nombre_jugador.isalpha():
    print("Solo se admiten letras")
    nombre_jugador = input("Ingresá tu nombre > ")
        

vida_gladiador = 100
vida_enemigo = 100

dmg_gladiador = 15
dmg_enemigo = 12

cantidad_pociones = 3

turno_gladiador = True

while vida_gladiador > 0 and vida_enemigo > 0:
    print("====================//Gladiador\\\\====================")
    print(f"""
    {nombre_jugador}:
        HP: {vida_gladiador:.2f}
        POC: {cantidad_pociones}

    Enemigo:
        HP: {vida_enemigo:.2f}

    ## MENÚ DE ACCIONES ##
    1) Ataque pesado 
    2) Ráfaga Veloz
    3) Curar
    """)
    
    opcion_menu = input("   Ingrese opción > ")
    while not opcion_menu.isdigit():
        print(" >> Solo se admiten números <<")
        opcion_menu = input("   Ingrese opción > ")

    match int(opcion_menu):
        case 1:
            if vida_enemigo < 20:
                dmg = dmg_gladiador * 1.5
                vida_enemigo -= dmg
                print("\t\t<<Acertaste un golpe crítico>>")
                print(f"\t\t[Tu golpe hizo {dmg:.2f} puntos de daño]")
            else:
                vida_enemigo -= dmg_gladiador
                print(f"\t\t[Tu golpe hizo {dmg_gladiador} puntos de daño]")

        case 2:
            
            dmg = 5
            for i in range(3):

                time.sleep(0.7)
                vida_enemigo -= dmg
                print(f"\t\t[Tu golpe hizo {dmg} puntos de daño]")

        case 3:
            
            if cantidad_pociones > 0:
                vida_gladiador += 30
                cantidad_pociones -= 1
                print("\t\t[Usaste una poción | +30HP]")
            else:
                print("\t\t[No te quedan pociones!!]")

        case _:
            print(" >> Opción no existente << ")
            continue

    time.sleep(0.7)
    vida_gladiador -= dmg_enemigo
    print(f"\t\t[El enemigo te hizo {dmg_enemigo} puntos de daño]")

    time.sleep(0.7)

if vida_enemigo <= 0:
    print(f"\n\t FELICITACIONES {nombre_jugador}, derrotaste a tu enemigo con éxito! !")
else:
    print(f"\n\t GAME OVER, más suerte la próxima {nombre_jugador}")

    
    


    