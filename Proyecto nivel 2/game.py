import random
clase = input( "¿que clase eres?  espadachin,arquero,,mago:").lower().strip()
jugador_vida = 100
habilidad_nombre=""
equipo_nombre=""
daño_min=0
daño_max=0
print("bienvenido la historia arranca llegando a la mansion calavera llamada asi por que esta repleta de esqueletos ")
print("de repente caes demayado y despierta a dentro de la mansion tu mision sal con vida")
if clase == "mago":
    jugador_vida=100
    habilidad_nombre="bola de fuego"
    equipo_nombre="baston magico y tunica de seda"
    daño_min,daño_max=20,50
elif clase == "espadachin":
    jugador_vida=140
    habilidad_nombre="corte rapido"
    equipo_nombre= "espada de acero"
    daño_min,daño_max=15,30
elif clase == "arquero":
    jugador_vida=90
    habilidad_nombre="flecha perforante"
    equipo_nombre="ARCO Y FLECHAS"
    daño_min,daño_max=30,60
else:
    print("clase no reconocida se te dara la clase novato por defecto ")
    clase="novato"
    jugador_vida=60
    habilidad_nombre="golpe de palo"
    daño_min,daño_max=0,15
print("eres un",clase,"tu habilidad es",habilidad_nombre,"tu vida es de ",jugador_vida,)

esqueletos_derrotados= 0
en_juego=True
while en_juego and jugador_vida > 0 and esqueletos_derrotados < 6:
     print("=" * 40)
     print("caminas por el pasillo del castillo ... pum un enemigo")
     esqueleto_vida=random.randint(40,60)
     while esqueleto_vida > 0 and jugador_vida > 0:
         print(f"\n[Tu Vida: {jugador_vida}] | [Vida del Esqueleto: {esqueleto_vida}]")
         accion = input("¿Qué deseas hacer? (1: Atacar / 2: Huir): ").strip() 
         if accion == "1":
            daño_jugador = random.randint(daño_min, daño_max) 
            esqueleto_vida -= daño_jugador
            print(f"-> Usas {habilidad_nombre} e infliges {daño_jugador} de daño al esqueleto.")
            if esqueleto_vida <= 0:
                 print("¡Has destruido al esqueleto!")
                 esqueletos_derrotados += 1
                 break
                 daño_esqueleto= random.randint(8, 18)
                 jugador_vida -= daño_esqueleto
                 print(f"<- El Esqueleto te ataca con sus garras y te inflige {daño_esqueleto} de daño.")
            
         elif accion == "2":
          print("Intentas huir de este esqueleto...")
            # Probabilidad de huir con éxito (50%)
          if random.choice([True, False]):
           print("¡Lograste escapar corriendo a otra habitación!")
           break
         else:
                print("te bloqueo el paso ")
                daño_esqueleto = random.randint(8, 18)
                jugador_vida -= daño_esqueleto
                print(f"<- El Esqueleto te golpea por la espalda infligiendo {daño_esqueleto} de daño.")
     else:
         print("Opción inválida. Pierdes el turno por dudar.")
         daño_esqueleto = random.randint(8, 18)
         jugador_vida -= daño_esqueleto
         print(f"<- El Esqueleto aprovecha tu distracción y te inflige {daño_esqueleto} de daño.")

if jugador_vida > 0:
            print(f"\n¡Has sobrevivido a este encuentro! Llevas {esqueletos_derrotados} esqueletos derrotados.") 
            if esqueletos_derrotados >= 6:
                print("\n¡Felicidades! Has derrotado a los 6 esqueletos y lograste escapar del castillo a salvo.") 
                en_juego = False
            else:
                # Si todavía no llegó a 6, no lo completaste
                print(f"Aún te faltan {6 - esqueletos_derrotados} esqueletos para poder escapar. ¡Sigue avanzando!")

#
print("\n" + "=" * 40)
if jugador_vida <= 0:
    print(" Has caído en combate... Los esqueletos ganan esta vez.")

# Sistema de puntuación dinámico al final
puntos_finales = esqueletos_derrotados * (daño_max // 2)
print(f"Puntuación final: {puntos_finales} puntos (Esqueletos derrotados: {esqueletos_derrotados})")
print("=" * 40)

