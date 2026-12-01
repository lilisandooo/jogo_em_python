#Treino de vocabulário !

import random

dicionario1 = {
    "Lugar onde dormimos.":"Cama",
    "Animal que mia.":"Gato",
    "Objeto usado para escrever.":"Lápis",
    "Fruta amarela e curvada.":"Banana",
    "Lugar onde guardamos roupas.":"Armário",
    "O contrário de quente.":"Frio",
    "Objeto usado para abrir portas.":"Chave",
    "Animal que late.":"Cachorro",
    "Lugar onde estudamos.":"Escola",
    "Objeto usado para ver as horas.":"Relógio"
}

dicionario2 = {
    "Sensação de medo ou ansiedade diante de algo desconhecido.":"Apreensão",
    "Pessoa que escreve livros.":"Escritor",
    "Instrumento utilizado para medir a temperatura.":"Termômetro",
    "Ato de ajudar alguém sem esperar recompensa.":"Solidariedade",
    "Fenômeno em que a água passa do líquido para o gasoso.":"Evaporação",
    "Lugar onde objetos históricos são preservados.":"Museu",
    "Capacidade de compreender os sentimentos de outra pessoa.":"Empatia",
    "Aumento da quantidade ou tamanho de algo.":"Crescimento",
    "Algo que acontece de forma inesperada.":"Surpresa",
    "Pessoa que estuda os astros e o universo.":"Astrônomo"
}

dicionario3 = {
    "Que dura pouco tempo; passageiro ou transitório.":"Efêmero",
    "Característica de algo que não pode ser explicado facilmente.":"Enigmático",
    "Sentimento de profunda tristeza ou melancolia.":"Languidez",
    "Capacidade de se adaptar a situações difíceis.":"Resiliência",
    "Que demonstra grande conhecimento sobre determinado assunto.":"Erudito",
    "Ato de falar de maneira exagerada ou grandiosa.":"Ostentação",
    "Ausência de sentido ou lógica.":"Absurdo",
    "Que acontece ao mesmo tempo que outra coisa.":"Simultâneo",
    "Dificuldade de compreender ou interpretar algo.":"Obscuridade",
    "Característica de algo que é difícil de alcançar ou conquistar.":"Inacessível"
}

print("TREINO DE VOCABULÁRIO")

tutorial = input("Você deseja fazer o tutorial? (S/N): ").strip().upper()

while tutorial not in ["S", "N"]:
    print("Resposta inválida!")
    tutorial = input("Você deseja fazer o tutorial? (S/N): ").strip().upper()

if tutorial == "S":
    print("\nO jogo funciona da seguinte maneira:")
    print("1. Você escolhe quantas questões pretende responder.")
    print("2. Depois, escolhe o nível de dificuldade.")
    print("3. O jogo apresenta o significado de uma palavra aleatória.")
    print("4. Você deverá adivinhar qual palavra corresponde ao significado.")
    print("5. Cada resposta correta vale um ponto.")
    print("6. Ao final, o jogo apresenta sua pontuação.")
    print("\nExistem três níveis de dificuldade:")
    print("[1] Fácil")
    print("[2] Médio")
    print("[3] Difícil")
    print("\nDepois de terminar, você poderá escolher se deseja jogar novamente.")
    print("\nFim do tutorial! Aproveite o jogo!\n")

else:
    print("\nVamos iniciar o jogo!\n")

while True:

    tentativas = int(input("\nDigite quantas questões pretende fazer: "))

    while tentativas <= 0:
        print("Digite uma quantidade válida de questões!")
        tentativas = int(input("Digite quantas questões pretende fazer: "))

    pontos = 0

    dificuldade = int(input(f"Selecione a dificuldade do jogo:\n[1] Fácil\n[2] Médio\n[3] Difícil\nEscolha:)).strip().lower()

    while dificuldade not in ["1", "2", "3"]:
        print("Dificuldade inválida!")
        dificuldade = input("Selecione a dificuldade:\n[1] Fácil\n[2] Médio\n[3] Difícil\nEscolha: ").strip()

    if dificuldade == "1":
        dicionario = dicionario1
        nome_dificuldade = "Fácil"

    elif dificuldade == "2":
        dicionario = dicionario2
        nome_dificuldade = "Médio"

    else:
        dicionario = dicionario3
        nome_dificuldade = "Difícil"

    print(f"\nDificuldade selecionada: {nome_dificuldade}")
    print("\nBoa sorte!\n")

    for t in range(tentativas):

        pergunta = random.choice(list(dicionario))

        resposta = input(
            f"\nQuestão {t + 1}/{tentativas}\n"
            f'Qual palavra melhor define "{pergunta}"? '
        )

        if resposta.strip().lower() == dicionario[pergunta].lower():
            print("Correto! Você ganhou um ponto!")
            pontos += 1

        else:
            print(f"Errado! A resposta certa é {dicionario[pergunta]}.")

    print(f"\nDificuldade: {nome_dificuldade}")
    print(f"Questões respondidas: {tentativas}")
    print(f"Respostas corretas: {pontos}")
    print(f"Respostas incorretas: {tentativas - pontos}")
    print(f"\nSua pontuação foi: {pontos}/{tentativas}")

    jogar_dnv = input("Deseja jogar novamente? (Sim/Não): ").strip().lower()

    while jogar_dnv not in ["sim", "não", "nao"]:
        print("Resposta inválida!")
        jogar_dnv = input("Deseja jogar novamente? (Sim/Não): ").strip().lower()

    if jogar_dnv != "sim":
        print("Obrigado por jogar!")
        print("Até a próxima!")
        break
