class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidade_atual = 0

    def acelerar(self, valor):
        self.velocidade_atual += valor

    def frear(self, valor):
        self.velocidade_atual -= valor

    def consultar_velocidade(self):
        return f"{self.marca} {self.modelo} - Velocidade atual: {self.velocidade_atual} km/h"


# 3. Instanciando dois veículos e simulando operações
veiculo1 = Veiculo("Volkswagen", "Gol")
veiculo2 = Veiculo("Fiat", "Uno")

print("--- Estado Inicial ---")
print(veiculo1.consultar_velocidade())
print(veiculo2.consultar_velocidade())

# Simulando acelerações e frenagens válidas
veiculo1.acelerar(60)
veiculo1.frear(20)

veiculo2.acelerar(80)
veiculo2.acelerar(30)
veiculo2.frear(50)

print("\n--- Após as Operações ---")
print(veiculo1.consultar_velocidade())
print(veiculo2.consultar_velocidade())