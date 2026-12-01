
import random

dicionario1 = {
    "Que dura pouco tempo; passageiro ou transitório.": "Efêmero",
    "oi": "oie"
}

dicionario2 = {
    "Capacidade de se colocar no lugar de outra pessoa e sentir o que ela sente.": "Empatia",
    "Algo que faz parte da essência ou natureza de algo; inseparável.": "Inerente",
    "Que age com ordem, cuidado e atenção aos detalhes.": "Metódico",
    "Que é próprio ou característico de alguém ou algo; singular.": "Peculiar",
    "Firmeza e constância para alcançar um objetivo, mesmo diante de dificuldades.": "Perseverança",
    "Que tem percepção rápida, aguda e inteligência para notar detalhes.": "Perspicaz",
    "Que fala ou escreve usando palavras demais, de forma longa e pouco objetiva.": "Prolixo",
    "Capacidade de se adaptar e recuperar-se bem diante de adversidades.": "Resiliência",
    "Astuto, esperto, com facilidade para entender situações ou intenções.": "Sagaz",
    "blah": "bu"
}

dicionario3 = {
    "Descoberta feliz, valiosa ou interessante feita por acaso.": "Serendipidade",
    "Que eleva o espírito; de beleza ou grandeza extraordinária.": "Sublime",
    "Expressão de alegria por uma boa notícia recebida ou recompensa dada a quem traz novidades.": "Alvíssaras",
    "Estado de profundo encantamento, admiração ou êxtase diante de algo belo.": "Enlevo",
    "Aquilo que é tão grandioso, belo ou intenso que não pode ser descrito com palavras.": "Inefável",
    "Que demonstra fraqueza, abatimento ou uma melancolia suave e sonhadora.": "Lânguido",
    "O cheiro característico e agradável que sobe da terra seca quando começa a chover.": "Petricor",
    "Conversa que uma pessoa tem consigo mesma em voz alta, como uma reflexão solitária.": "Solilóquio",
    "Algo muito difícil de compreender, obscuro ou confuso.": "Abstruso",
    "Característica filosófica daquilo que existe por si mesmo, sem depender de outra causa.": "Asseidade",
    "Algo que causa dano, prejudica ou destrói lentamente.": "Nocivo"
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

    dificuldade = input("\nSelecione a dificuldade do jogo:\n[1] Fácil\n[2] Médio\n[3] Difícil\nEscolha:).strip()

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
