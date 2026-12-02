class Pet:
    def __init__(
        self,
        nome: str = "",
        especie: str = "",
        idade: int = 0,
        peso: float = 0.0,
        vacinado: bool = False,
    ):
        # 1. Atributos
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.peso = peso
        self.vacinado = vacinado

    # 2. Métodos (Ações)
    def emitir_som(self) -> None:
        print(f"{self.nome} fez um som!")

    def vacinar(self) -> None:
        self.vacinado = True
        print(f"{self.nome} agora está vacinado!")

    def envelhecer(self) -> None:
        self.idade = self.idade + 1