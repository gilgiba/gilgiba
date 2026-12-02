from Pet import Pet


def main() -> None:
    # Criando o primeiro objeto
    pet1 = Pet()
    pet1.nome = "Rex"
    pet1.especie = "Cão"
    pet1.idade = 3
    pet1.vacinado = False

    # Criando o segundo objeto
    pet2 = Pet()
    pet2.nome = "Mia"
    pet2.especie = "Gato"
    pet2.idade = 1
    pet2.vacinado = True

    # Etapa 4: Testando as ações e a mudança de estado
    print(f"Status da vacina do {pet1.nome}: {pet1.vacinado}")
    pet1.vacinar()  # Executa o método que muda vacinado para True
    print(f"Novo status da vacina do {pet1.nome}: {pet1.vacinado}")

    # Etapa 5: Independência entre objetos
    pet1.envelhecer()  # Rex passa a ter 4 anos

    print(f"Idade do Rex: {pet1.idade}")  # Imprime 4
    print(f"Idade da Mia: {pet2.idade}")  # Imprime 1


if __name__ == "__main__":
    main()