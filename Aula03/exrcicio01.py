class Celular:
    def __init__(self, marca, modelo, bateria=100):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria

    def carregar(self, quantidade):
        self.bateria += quantidade

    def consumir_bateria(self, quantidade):
        self.bateria -= quantidade

    def consultar_bateria(self):
        return f"Bateria do {self.marca} {self.modelo}: {self.bateria}%"


# 3. Instanciando dois celulares diferentes
celular1 = Celular("Samsung", "Galaxy S24", 50)
celular2 = Celular("Apple", "iPhone 15", 80)


# Estado inicial
print("--- Estado Inicial ---")
print(celular1.consultar_bateria())
print(celular2.consultar_bateria())

# Realizando operações independentes em cada aparelho
celular1.carregar(30)          # Vai de 50% para 80%
celular2.consumir_bateria(25)  # Vai de 80% para 55%

# Demonstrando que os estados são independentes
print("\n--- Após as Operações ---")
print(celular1.consultar_bateria())
print(celular2.consultar_bateria())