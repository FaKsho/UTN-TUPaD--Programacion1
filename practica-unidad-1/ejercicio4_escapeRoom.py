### EJ 4: Escape Room: La bóveda ###
##### Alumno: Facundo González #####

import time

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

veces_forzado = 0

nombre_agente = input("Ingrese su nombre > ")
while not nombre_agente.isalpha():
    print(">> Solo se admiten letras <<")
    nombre_agente = input("Ingrese su nombre > ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3: 
    print(f"""\n | ENE:{energia}  TMP:{tiempo}  {'ALR:ON' if alarma else 'ALR:OFF'}  CAB:{cerraduras_abiertas}/3 |
1) Forzar cerradura (-20 ENE, -2 TMP)
2) Hackear panel (-10 ENE, -3 TMP)
3) Descansar (+15 ENE (max 100), -1 TMP)""")
    
    if alarma and tiempo <= 3: # verificacion de bloqueo
        print(" >> BLOQUEO POR ALARMA ACTIVADO << ")
        break

    opcion = input("   Acción > ")

    if not opcion.isdigit():
        print("\n >> Ingrese números <<")
        continue
    match int(opcion):
        case 1: # forzar cerradura

            if alarma: 
                print(" >> La alarma está activa, no podes forzar la cerradura <<")
                continue

            energia -= 20
            tiempo -= 2

            if veces_forzado >= 2: # regla anti-spam
                alarma = True
                print(" >> La cerradura se trabó, alarma activada <<")
                continue

            if energia < 40: # riesgo de alarma
                num = input(" > RIESGO DE ALARMA: < Ingrese un número del 1 al 3 > ")
                while not num.isdigit() or not num in ["1", "2", "3"]:
                    print(" >> Elegí una opción válida <<")
                    num = input(" > RIESGO DE ALARMA: < Ingrese un número del 1 al 3 > ")
                    if num == "3": 
                        alarma = True
                        print(" >> Se activó la alarma <<")
                    continue
            
            veces_forzado += 1
            cerraduras_abiertas += 1            

        case 2:

            energia -= 10
            tiempo -= 3

            print(" >> Hackeo en progreso <<")
            codigo_parcial += "AAAA"

            x = ""
            for i in range(4):
                time.sleep(0.7)
                x += ">"
                print(x)

            x += "<| Hackeo exitoso +4 caracteres descubierto"
            print(x)
            print(f"Clave: {codigo_parcial} | {len(codigo_parcial)}/8 CHR para desbloqueo")

            if len(codigo_parcial) == 8:
                print(" >> Longitud de contraseña alcanzado <<\n",
                      " >> +1 CAB (Cerradura Abierta) << ")
                cerraduras_abiertas += 1
                codigo_parcial = ""

            veces_forzado = 0

        case 3:

            tiempo -= 1 

            if alarma:
                energia += 5
                print(" >> ENE +5 (Alarma ON) <<")
            else:
                energia += 15
                print(" >> ENE +15 <<")

            if energia > 100: energia = 100

            veces_forzado = 0

        case _:
            print("\n >> Opción inválida <<")

if cerraduras_abiertas < 3:
    print(f"\n >> GAME OVER, suerte la próxima {nombre_agente} <<")
else:
    print(f"\nCAB 3/3 | Objetivo alcanzado\n >> {nombre_agente}, GANASTE!! <<\n")