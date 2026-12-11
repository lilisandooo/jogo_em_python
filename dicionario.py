#Treino de vocabulário !

import time
import random
import pygame


pygame.mixer.init()
#Ajustar dicas dps:   "Lugar onde dormimos.":["Cama", "Travesseiro(dica)"],

#Treino de vocabulário !

dicionario1 = {
    "Lugar onde dormimos.":["Cama", "Travesseiro"],
    "Animal que mia.":["Gato", "Felino"],
    "Objeto usado para escrever.":["Lápis", "Apontador"],
    "Fruta amarela e curvada.":["Banana", "Macaco"],
    "Lugar onde guardamos roupas.":["Armário", "Cabide"],
    "O contrário de quente.":["Frio", "Inverno"],
    "Objeto usado para abrir portas.":["Chave", "Cadeado"],
    "Animal que late.":["Cachorro", "Coleira"],
    "Lugar onde estudamos.":["Escola", "Intervalo"],
    "Objeto usado para ver as horas.":["Relógio", "Ponteiros"]
}

dicionario2 = {
    "Sensação de medo ou ansiedade diante de algo desconhecido.":["Apreensão", "Nervosismo"],
    "Pessoa que escreve livros.":["Escritor", "Literatura"],
    "Instrumento utilizado para medir a temperatura.":["Termômetro", "Febre"],
    "Ato de ajudar alguém sem esperar recompensa.":["Solidariedade", "Empatia"],
    "Fenômeno em que a água passa do líquido para o gasoso.":["Evaporação", "Vapor"],
    "Lugar onde objetos históricos são preservados.":["Museu", "Exposição"],
    "Capacidade de compreender os sentimentos de outra pessoa.":["Empatia", "Compreensão"],
    "Aumento da quantidade ou tamanho de algo.":["Crescimento", "Desenvolvimento"],
    "Algo que acontece de forma inesperada.":["Surpresa", "Festa"],
    "Pessoa que estuda os astros e o universo.":["Astrônomo", "Observação"]
}

dicionario3 = {
    "Que dura pouco tempo; passageiro ou transitório.":["Efêmero", "Momentâneo"],
    "Característica de algo que não pode ser explicado facilmente.":["Enigmático", "Ambíguo"],
    "Sentimento de profunda tristeza ou melancolia.":["Languidez", "Desmotivação"],
    "Capacidade de se adaptar a situações difíceis.":["Resiliência", "Determinação"],
    "Que demonstra grande conhecimento sobre determinado assunto.":["Erudito", "Estudioso"],
    "Ato de falar de maneira exagerada ou grandiosa.":["Ostentação", "Extravagância"],
    "Ausência de sentido ou lógica.":["Absurdo", "Irracional"],
    "Que acontece ao mesmo tempo que outra coisa.":["Simultâneo", "Coincidente"],
    "Dificuldade de compreender ou interpretar algo.":["Obscuridade", "Escuridão"],
    "Característica de algo que é difícil de alcançar ou conquistar.":["Inacessível", "Distante"]
}

print("TREINO DE VOCABULÁRIO: O JOGO")

tutorial = input("Você deseja fazer o tutorial? (S/N)").strip().lower()
if tutorial == "s":
    print("O jogo funciona da seguinte maneira:")
    time.sleep(4)
    print("Ao iniciar, o jogo vai te perguntar quantas vezes você pretende tentar, e quando você informar a quantidade de tentativas o jogo vai te perguntar em qual dificuldade você prefere jogar, e quando você informar a dificuldade o jogo vai ser iniciado.")
    time.sleep(4)
    print("Quando o jogo iniciar ele vai te dar o significado de uma palavra aleatória e você terá que adivinhar a qual palavra esse significado se refere, se você acertar receberá um ponto e passará para a próxima pergunta repetindo assim o processo até acabar a quantidade de tentativas que você informou.")
    time.sleep(4)
    print("Ao fim das tentativas o jogo irá informar o número de pontos acumulados e o número de tentativas. O número de pontos equivale a quantos acertos você tem.")
    time.sleep(4)
    print("Depois disso você poderá dizer se deseja jogar novamente.")
    time.sleep(4)
    print("Fim do tutorial, aproveite o jogo!")
    time.sleep(4)
elif tutorial == "n":
    print("Vamos iniciar o jogo!")
    time.sleep(4)

else:
    print("\nVamos iniciar o jogo!\n")
    time.sleep(4)

while True:

    tentativas = int(input("\nDigite quantas questões pretende fazer: "))

    if tentativas <= 0 or tentativas > 10:
        print("Digite uma quantidade válida de questões!")
        time.sleep(4)
        tentativas = int(input("Digite quantas questões pretende fazer: "))
        time.sleep(4)

    pontos = 0

    dificuldade = int(input(f"Selecione a dificuldade do jogo:\n[1] Fácil\n[2] Médio\n[3] Difícil\nEscolha: "))
    time.sleep(4)

    if dificuldade == 1:
        dicionario = dicionario1
        nome_dificuldade = "Fácil"

    elif dificuldade == 2:
        dicionario = dicionario2
        nome_dificuldade = "Médio"

    elif dificuldade == 3:
        dicionario = dicionario3
        nome_dificuldade = "Difícil"

    else:
        print("Dificuldade inválida!")

    print(f"\nDificuldade selecionada: {nome_dificuldade}")
    print("\nBoa sorte!\n")

    perguntas = list(dicionario.keys())
    random.shuffle(perguntas)

    for t in range(tentativas):
        pergunta = perguntas[t]

        print(f'Questão {t + 1}/{tentativas}\nQual palavra melhor define "{pergunta}"?')

        dica = input("Você deseja uma dica? (S/N): ").strip().lower()

        while dica != "s" and dica != "n":
            print("Resposta inválida! Digite S para sim ou N para não.")
            time.sleep(4)
            dica = input("Você deseja uma dica? (S/N): ").strip().lower()
            time.sleep(4)

        if dica == "s":
            print(f"Dica: {dicionario[pergunta][1]}")

        resposta = input("Sua resposta: ")

        if resposta.strip().lower() == dicionario[pergunta][0].lower():
            print("Correto! Você ganhou um ponto!")
            pontos += 1

        else:
            print(f"Errado! A resposta certa é {dicionario[pergunta][0]}.")
            pygame.mixer.music.load("fahhh.mp3")
            pygame.mixer.music.play()

    print(f"\nDificuldade: {nome_dificuldade}")
    time.sleep(4)
    print(f"Questões respondidas: {tentativas}")
    time.sleep(4)
    print(f"Respostas corretas: {pontos}")
    time.sleep(4)
    print(f"Respostas incorretas: {tentativas - pontos}")
    time.sleep(4)
    print(f"\nSua pontuação foi: {pontos}/{tentativas}")

    jogar_dnv = input("Deseja jogar novamente? (Sim/Não): ").strip().lower()

    if jogar_dnv != "sim":
        print("Obrigado por jogar!")
        time.sleep(4)
        print("Até a próxima!")
        break

        
# Ideias que podemos considerar adicionar; 
#Uma dica antes do jogador digitar a resposta - ok
#um tutorial antes de começar;explicando como o jogo funciona - ok
#uma opção no final de jogar novamente - ok
#deixar mais decorado os textos e tals. - ok
# barulho de FAH quando a pessoa errar - ehhh
#Mais palavras - ok
