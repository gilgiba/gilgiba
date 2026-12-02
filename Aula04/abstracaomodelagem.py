class Celular:
    def __init__(self, marca, modelo, bateria=100):
        # Atributos públicos (consulta direta permitida)
        self.marca = marca
        self.modelo = modelo
        
        # Atributos protegidos (alteração controlada apenas por métodos)
        self._bateria = max(0, min(100, bateria))
        self._ligado = self._bateria > 0

    def carregar(self, quantidade):
        if quantidade > 0:
            self._bateria = min(100, self._bateria + quantidade)

    def consumir_bateria(self, quantidade):
        if not self._ligado:
            print(f"{self.modelo} está desligado. Não é possível consumir bateria.")
            return
            
        if quantidade > 0:
            self._bateria = max(0, self._bateria - quantidade)
            if self._bateria == 0:
                self._ligado = False
                print(f"{self.modelo} descarregou e desligou.")

    # Métodos de consulta (Getters) para atributos protegidos
    def consultar_bateria(self):
        return f"Bateria do {self.marca} {self.modelo}: {self._bateria}%"

    def esta_ligado(self):
        return self._ligado

# Exemplo de uso:
celular1 = Celular("Samsung", "Galaxy S24", 50)

# Consulta direta (permitida e segura)
print(f"Aparelho: {celular1.marca} {celular1.modelo}")

# Controle via métodos (protege a integridade dos dados)
celular1.consumir_bateria(50)
print(celular1.consultar_bateria())
print("Está ligado?", celular1.esta_ligado())