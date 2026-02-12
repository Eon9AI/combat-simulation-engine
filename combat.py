import random

class Fighter:
    def __init__(self, name, technique, strength, health):
        self.name = name
        self.technique = technique  # Escala 1-100
        self.strength = strength    # Escala 1-100
        self.health = health

    def is_alive(self):
        return self.health > 0

    def calculate_attack(self, round_num):
        # Lógica de "Estrategia": Si el nombre tiene "BJJ", gana +2 de técnica por round
        bonus_estilo = round_num * 2 if "BJJ" in self.name else 0
        
        # Factor de suerte 
        luck = random.randint(1, 20)
        
        # Fórmula matemática de poder:
        # Poder = (Técnica * 0.6) + (Fuerza * 0.4) + Azar + Bonus
        attack_power = (self.technique * 0.6) + (self.strength * 0.4) + luck + bonus_estilo
        return attack_power

def simulate_fight(f1, f2):
    print(f"--- SIMULACIÓN PROFESIONAL: {f1.name} vs {f2.name} ---")
    
    round_count = 1
    while f1.is_alive() and f2.is_alive():
        print(f"\n--- Round {round_count} ---")
        
        # Turno del Peleador 1
        atk1 = f1.calculate_attack(round_count)
        f2.health -= (atk1 * 0.2)
        print(f"{f1.name} ataca con {atk1:.1f} pts. Salud de {f2.name}: {max(0, f2.health):.1f}")

        if not f2.is_alive():
            print(f"\n¡{f1.name} gana por sumisión táctica!")
            break

        # Turno del Peleador 2
        atk2 = f2.calculate_attack(round_count)
        f1.health -= (atk2 * 0.2)
        print(f"{f2.name} ataca con {atk2:.1f} pts. Salud de {f1.name}: {max(0, f1.health):.1f}")

        if not f1.is_alive():
            print(f"\n¡{f2.name} gana el combate!")
            break
        
        round_count += 1
    print("\n--- Fin de la Simulación ---")

# --- ÁREA DE PRUEBAS ---
# Creamos a los competidores
peleador_judo = Fighter("Judoka Pro", technique=80, strength=85, health=100)
peleador_bjj = Fighter("BJJ Specialist", technique=90, strength=75, health=100)

# Ejecutamos la función
simulate_fight(peleador_judo, peleador_bjj)