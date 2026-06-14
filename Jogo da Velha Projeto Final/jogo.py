import random, os, time, sys
from ia import ia_reagir, pensando

VERMELHO = "\033[31m"
AZUL = "\033[34m"
AMARELO = "\033[93m"

G1 = "\033[38;5;29m"   # Verde Escuro
G2 = "\033[38;5;72m"   # Verde Claro
G3 = "\033[38;5;116m"  # Azul Turquesa
G4 = "\033[38;5;255m"  # Branco
G5 = "\033[38;5;111m"  # Azul Claro
G6 = "\033[38;5;61m"   # Azul Médio
G7 = "\033[38;5;57m"   # Roxo Escuro

L1 = "\033[38;5;166m"  # Laranja Escuro
L2 = "\033[38;5;208m"  # Laranja Claro
L3 = "\033[38;5;216m"  # Rosa Alaranjado
L4 = "\033[38;5;255m"  # Branco
L5 = "\033[38;5;205m"  # Rosa Claro
L6 = "\033[38;5;163m"  # Rosa Médio
L7 = "\033[38;5;89m"   # Roxo/Carmim Escuro

T1 = "\033[38;5;117m"  # Azul Claro
T2 = "\033[38;5;211m"  # Rosa Claro
T3 = "\033[38;5;255m"  # Branco

# --- RESET ---
RESET = "\033[0m"

jogo_da_velha = jogo_da_velha = f"""
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║{G1}                                                                                                                      {RESET}║
║{G2}                                         ██╗ ██████╗  ██████╗  ██████╗                                                {RESET}║
║{G3}                                         ██║██╔═══██╗██╔════╝ ██╔═══██╗                                               {RESET}║
║{G4}                                         ██║██║   ██║██║  ███╗██║   ██║                                               {RESET}║
║{G5}                                    ██   ██║██║   ██║██║   ██║██║   ██║                                               {RESET}║
║{G6}                                    ╚█████╔╝╚██████╔╝╚██████╔╝╚██████╔╝                                               {RESET}║
║{G7}                                     ╚════╝  ╚═════╝  ╚═════╝  ╚═════╝                                                {RESET}║
║{L1}                                                                                                                      {RESET}║
║{L2}                      ██████╗  █████╗     ██╗   ██╗███████╗██╗     ██╗  ██╗ █████╗                                    {RESET}║
║{L3}                      ██╔══██╗██╔══██╗    ██║   ██║██╔════╝██║     ██║  ██║██╔══██╗                                   {RESET}║
║{L4}                      ██║  ██║███████║    ██║   ██║█████╗  ██║     ███████║███████║                                   {RESET}║
║{L5}                      ██║  ██║██╔══██║    ╚██╗ ██╔╝██╔══╝  ██║     ██╔══██║██╔══██║                                   {RESET}║
║{L6}                      ██████╔╝██║  ██║     ╚████╔╝ ███████╗███████╗██║  ██║██║  ██║                                   {RESET}║
║{L7}                      ╚═════╝ ╚═╝  ╚═╝      ╚═══╝  ╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝                                   {RESET}║
║{T1}                                                                                                                      {RESET}║
║{T1}                                            ██╗   ██╗███████╗                                                         {RESET}║
║{T2}                                            ██║   ██║██╔════╝                                                         {RESET}║
║{T2}                                            ██║   ██║███████╗                                                         {RESET}║
║{T3}                                            ╚██╗ ██╔╝╚════██║                                                         {RESET}║
║{T3}                                             ╚████╔╝ ███████║                                                         {RESET}║
║{T1}                                              ╚═══╝  ╚══════╝                                                         {RESET}║
║{T1}                                                                                                                      {RESET}║
║{T1}                                ██████╗  █████╗ ██████╗ ██╗██████╗ ██╗   ██╗                                          {RESET}║
║{T2}                               ██╔════╝ ██╔══██╗██╔══██╗██║██╔══██╗██║   ██║                                          {RESET}║
║{T2}                               ██║  ███╗███████║██████╔╝██║██████╔╝██║   ██║                                          {RESET}║
║{T3}                               ██║   ██║██╔══██║██╔══██╗██║██╔══██╗██║   ██║                                          {RESET}║
║{T3}                               ╚██████╔╝██║  ██║██████╔╝██║██║  ██║╚██████╔╝                                          {RESET}║
║{T1}                                ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚═╝╚═╝  ╚═╝ ╚═════╝                                           {RESET}║
║{T1}                                                                                                                      {RESET}║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝
"""

tamanho_tabuleiro = 9 # Para contar as casas, não suas posições
linhas = [(0, 1, 2), 
          (3, 4, 5), 
          (6, 7, 8)] # Matriz que representa o tabuleiro do jogo da velha

tabuleiro = [" "] * tamanho_tabuleiro

def apresentar_gabiru():
    print(f"""
{G3}╔════════════════════════════════════════════╗{RESET}
{G3}║           SISTEMA GABIRU ONLINE            ║{RESET}
{G3}╚════════════════════════════════════════════╝{RESET}

🔎 {G5}Buscando identidade...{RESET}

🤖 Nome: {G2}Gabiru 2.0 Evoluído{RESET}
⚙️ Versão: {G4}2.0 Evoluída{RESET}
🧠 Inteligência: {G2}97%{RESET}
🎭 Humor: {L5}Debochado{RESET}
❤️ Humildade: {VERMELHO}ERRO 404 - Não encontrada{RESET}
""")
    
    input(f"Pressione {AMARELO}ENTER{RESET} para continuar...")

def escanear_jogador(nome):
    titulo = f"ESCANEANDO {nome.upper()}"
    print(f"{G1}╔{'═'*45}╗")
    print(f"║{titulo.center(45)}║")
    print(f"╚{'═'*45}╝{RESET}")
    carregar(f"Analisando {nome.title()}")

    print(f"""

{G3}╔════════════ DADOS OBTIDOS ════════════╗{RESET}

👤 Nome.............. {G4}{nome}{RESET}
⚠️ Ameaça............ {VERMELHO}Baixa{RESET}
📊 Chance de vitória. {VERMELHO}0,001%{RESET}
🧠 Capacidade tática. {G2}Em análise...{RESET}

{G3}╚═══════════════════════════════════════╝{RESET}
""")

    input(f"Pressione {AMARELO}ENTER{RESET} para continuar...")

def carregar(nome, tempo=0.03):
    print(f"\n{nome}")

    barra = 30

    for i in range(barra + 1):
        porcentagem = int(i / barra * 100)

        sys.stdout.write(
            f"\r[{'█' * i}{' ' * (barra - i)}] {porcentagem}%"
        )

        sys.stdout.flush()
        time.sleep(tempo)

    print(" [OK]")

def inicializar_gabiru():
    print("═" * 50)
    print("\n          INICIALIZANDO GABIRU...\n")
    print("═" * 50)

    carregar("🔍 Verificando núcleo de personalidade")
    carregar("🧠 Carregando inteligência artificial")
    carregar("🎭 Carregando emoções")
    carregar("💬 Preparando falas sarcásticas")
    carregar("👁️ Ativando sistema visual")

    print("═" * 50)

def colorir(texto, simbolo=None):
    if simbolo == "X":
        return f"{VERMELHO}{texto}{RESET}"
    elif simbolo == "O":
        return f"{AZUL}{texto}{RESET}"

    if texto == "X":
        return f"{VERMELHO}X{RESET}"
    elif texto == "O":
        return f"{AZUL}O{RESET}"

    return texto

# Imprime o tabuleiro com todas as configurações da partida
def mostrar_tabuleiro(nome_jogador, simbolo_jogador, nome_ia, simbolo_ia):
    def valor(pos):
        if tabuleiro[pos] == " ":
            return f"\033[90m{pos + 1}\033[0m" # Números guia em cinza escuro
        return colorir(tabuleiro[pos])

    largura = 110  # Largura ajustada para o tamanho do Banner principal
    titulo = (
        f"{nome_ia} "
        f"({colorir(simbolo_ia)}) vs "
        f"{nome_jogador} "
        f"({colorir(simbolo_jogador)})"
    )

    print("\033[1m" + "═" * largura + RESET)
    print(titulo.center(largura + 20)) # Compensação de caracteres ANSI das cores
    print("\033[1m" + "═" * largura + RESET + "\n")

    # Tabuleiro ampliado com linhas duplas e espaçamento generoso
    print("             ║             ║             ".center(largura))
    print(f"                                 {valor(0)}      ║      {valor(1)}      ║      {valor(2)}      ".center(largura))
    print("             ║             ║             ".center(largura))
    print("═════════════╬═════════════╬═════════════".center(largura))
    print("             ║             ║             ".center(largura))
    print(f"                                 {valor(3)}      ║      {valor(4)}      ║      {valor(5)}      ".center(largura))
    print("             ║             ║             ".center(largura))
    print("═════════════╬═════════════╬═════════════".center(largura))
    print("             ║             ║             ".center(largura))
    print(f"                                 {valor(6)}      ║      {valor(7)}      ║      {valor(8)}      ".center(largura))
    print("             ║             ║             ".center(largura))
    print()

# Limpa a tela
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Limpa todos os espaços definindo-os como " "
def resetar_tabuleiro():
    tabuleiro[:] = [" "] * tamanho_tabuleiro

# Escolhe o símbolo do jogador, definindo o outro como o da IA
def escolher_simbolo():
    while True:
        print("\n" + "─" * 40)
        escolha = input(f"👉 Escolha seu símbolo ({VERMELHO}X{RESET}/{AZUL}O{RESET}): ").upper()

        if escolha in ["X", "O"]:
            jogador = escolha
            ia = "O" if jogador == "X" else "X"
            return jogador, ia
        
        print("\n" + "─" * 40)
        print("Escolha inválida.")

# Obter o nome do jogador para usar posteriormente no jogo
def obter_nome():
    print("\n" + "─" * 40)
    nome = input("👉 Digite seu nome: ").strip().title()
    return nome if nome else "Jogador"

# Loop central do jogo, onde reune todas as funções, fazendo o jogo acontecer repetidas vezes
def loop_jogo(nome_ia="Gabiru 2.0 Evoluido"):
    limpar_tela()
    print(jogo_da_velha)
    nome = obter_nome()
    escanear_jogador(nome)
    jogador, ia = escolher_simbolo()
    inicializar_gabiru()
    apresentar_gabiru()
    vitorias_jogador = 0
    vitorias_ia = 0
    empates = 0

    while True:
        limpar_tela()
        resetar_tabuleiro()

        while True:
            limpar_tela()
            print(jogo_da_velha)
            mostrar_tabuleiro(nome, jogador, nome_ia, ia)

            if not turno_jogador(jogador, nome_ia):
                continue

            if verificar_vitoria(jogador):
                limpar_tela()
                print(jogo_da_velha)
                mostrar_tabuleiro(nome, jogador, nome_ia, ia)
                print("\n" + "─" * 40)
                contexto, emocao = decidir_contexto(jogador, ia)
                ia_reagir(nome_ia, emocao, contexto)
                vitorias_jogador += 1
                break

            if verificar_empate():
                limpar_tela()
                print(jogo_da_velha)
                mostrar_tabuleiro(nome, jogador, nome_ia, ia)
                print("\n" + "─" * 40)
                ia_reagir(nome_ia, "neutro", "empate")
                empates += 1
                break

            pensando(nome_ia, 1.2)
            turno_ia(ia, jogador)

            if verificar_vitoria(ia):
                limpar_tela()
                print(jogo_da_velha)
                mostrar_tabuleiro(nome, jogador, nome_ia, ia)
                print("\n" + "─" * 40)
                contexto, emocao = decidir_contexto(jogador, ia)
                ia_reagir(nome_ia, emocao, contexto)
                vitorias_ia += 1
                break

            if verificar_empate():
                limpar_tela()
                print(jogo_da_velha)
                mostrar_tabuleiro(nome, jogador, nome_ia, ia)
                print("\n" + "─" * 40)
                contexto, emocao = decidir_contexto(jogador, ia)
                ia_reagir(nome_ia, emocao, contexto)
                empates += 1
                break
            
            print("\n" + "─" * 40)
            contexto, emocao = decidir_contexto(jogador, ia)
            ia_reagir(nome_ia, emocao, contexto)
            time.sleep(0.85)

        print("\n" + "╔══════════════════════════════════════╗")
        print("║              📊 PLACAR               ║")
        print("╠══════════════════════════════════════╣")
        print(f"║  {nome.ljust(22)} : {str(vitorias_jogador).center(11)}║")
        print(f"║  {nome_ia.ljust(22)} : {str(vitorias_ia).center(11)}║")
        print(f"║  {'Empates'.ljust(22)} : {str(empates).center(11)}║")
        print("╚══════════════════════════════════════╝\n")

        while True:
            print("\n" + "─" * 40)
            opcao = input(f"👉 Deseja jogar novamente? ({G2}S{RESET}/{VERMELHO}N{RESET}): ").strip().lower()

            if opcao == "s":
                break
            elif opcao == "n":
                print("\n" + "─" * 40)
                print("\n🚪 Encerrando o jogo... Obrigado por jogar!")
                return
            else:
                print("\n" + "─" * 40)
                print(f"❌ Opção inválida. Digite {G2}S{RESET} para {G2}SIM{RESET} ou {VERMELHO}N{RESET} para {VERMELHO}NÃO{RESET}.")

# Obtém as casas vazias, adquirindo as jogadas livres
def obter_posicoes_livres():
    return [indice for indice, valor in enumerate(tabuleiro) if valor == " "] # Retorna uma lista que so adiciona o valor se for igual a " ", pegando somente as casas vazias

def verificar_vitoria(simbolo):
    # Configurações possiveis de vitoria com base nos indices da matriz
    vitorias = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    
    # Procura se há alguma configuração de vitória no tabuleiro
    return any(
        tabuleiro[a] == tabuleiro[b] == tabuleiro[c] == simbolo
        for a, b, c in vitorias
    )

def verificar_empate():
    return " " not in tabuleiro and not verificar_vitoria("X") and not verificar_vitoria("O")

def verificar_perto_da_vitoria(simbolo):
    vitorias = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    
    for a, b, c in vitorias: # Para cada possiveis elementos de vitoria na lista de vitorias faça
        linha = [tabuleiro[a], tabuleiro[b], tabuleiro[c]]
        
        if linha.count(simbolo) == 2 and linha.count(" ") == 1: # Verifica se há dois locais com simbolos iguais e com o terceiro local vazio para ganhar
            if tabuleiro[a] == " ": # Retorna o primeiro elemento que está vazio
                return a
            elif tabuleiro[b] == " ": # Retorna o segundo elemento que está vazio
                return b
            else:
                return c # Retorna o ultimo possivel elemento que está vazio
    
    return None

def verificar_fork(simbolo):
    livres = obter_posicoes_livres()
    forks = []

    for pos in livres:
        # simula jogada
        tabuleiro[pos] = simbolo

        # conta quantas quase-vitórias surgem
        chances = 0
        for a, b, c in [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]:
            linha = [tabuleiro[a], tabuleiro[b], tabuleiro[c]]
            if linha.count(simbolo) == 2 and linha.count(" ") == 1:
                chances += 1

        # desfaz jogada
        tabuleiro[pos] = " "

        if chances >= 2:
            forks.append(pos)

    return forks

def decidir_contexto(jogador, ia):
    # fim de jogo

    if verificar_vitoria(ia):
        return "ganhou", random.choice(["feliz", "deboche"])

    if verificar_vitoria(jogador):
        return "perdeu", "triste"

    if verificar_empate():
        return "empate", random.choice(["neutro", "triste"])

    # análise

    def contar_quase_vitorias(simbolo):
        vitorias = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        return sum(
            1 for a,b,c in vitorias
            if [tabuleiro[a], tabuleiro[b], tabuleiro[c]].count(simbolo) == 2
            and [tabuleiro[a], tabuleiro[b], tabuleiro[c]].count(" ") == 1
        )

    quase_ia = contar_quase_vitorias(ia)
    quase_jogador = contar_quase_vitorias(jogador)

    # situações críticas

    if quase_ia >= 1:
        return "perto da vitoria", "feliz"

    if quase_jogador >= 1:
        return "perto de perder", random.choice(["nervoso", "triste"])

    # vantagem/desvantagem

    if quase_ia > quase_jogador:
        return "vantagem", random.choice(["feliz", "deboche", "neutro"])

    if quase_jogador > quase_ia:
        return "desvantagem", random.choice(["triste", "nervoso"])

    if verificar_fork(ia):
        return "vantagem", "feliz"

    if verificar_fork(jogador):
        return "desvantagem", "nervoso"
        
    # controle de posição

    centro = tabuleiro[4]

    if centro == ia:
        return random.choice([
            ("vantagem", "neutro"),
            ("jogada boa", "feliz")
        ])

    if centro == jogador:
        return random.choice([
            ("desvantagem", "neutro"),
            ("jogada boa", "espantado")
        ])

    # cantos

    cantos = [0, 2, 6, 8]
    cantos_ia = sum(1 for c in cantos if tabuleiro[c] == ia)
    cantos_jogador = sum(1 for c in cantos if tabuleiro[c] == jogador)

    if cantos_ia > cantos_jogador:
        return random.choice([
            ("vantagem", "neutro"),
            ("vantagem", "feliz")
        ])

    if cantos_jogador > cantos_ia:
        return random.choice([
            ("desvantagem", "triste"),
            ("jogada boa", "espantado")
        ])

    # padrão

    return "jogada normal", "neutro"

def jogada_jogador(posicao, simbolo="X"):
    livres = obter_posicoes_livres()
    
    if posicao in livres:
        tabuleiro[posicao] = simbolo
        return True
    return False

def jogada_ia(simbolo_ia, simbolo_jogador):
    # Tenta ganhar
    pos = verificar_perto_da_vitoria(simbolo_ia)
    if pos is not None: # Verifica se a posição está vazia para completar a própria vitória
        tabuleiro[pos] = simbolo_ia # Marca a posição para ganhar
        return

    # Bloqueia vitoria do jogador
    pos = verificar_perto_da_vitoria(simbolo_jogador)
    if pos is not None: # Verifica se a posição está vazia para completar a vitória do jogador
        tabuleiro[pos] = simbolo_ia # Marca a posição para bloquear a vitória
        return
    
    # Criar fork
    forks = verificar_fork(simbolo_ia)
    if forks:
        tabuleiro[random.choice(forks)] = simbolo_ia
        return

    # Bloquear fork do jogador
    forks = verificar_fork(simbolo_jogador)
    if forks:
        tabuleiro[random.choice(forks)] = simbolo_ia
        return

    # Pegar o centro (posição 4)
    if tabuleiro[4] == " ":
        tabuleiro[4] = simbolo_ia
        return

    # Priorizar os cantos
    cantos = [0, 2, 6, 8]
    cantos_livres = [c for c in cantos if tabuleiro[c] == " "]

    if cantos_livres:
        pos = random.choice(cantos_livres)
        tabuleiro[pos] = simbolo_ia
        return

    # Jogada aleatoria
    livres = obter_posicoes_livres()
    if livres:
        pos = random.choice(livres) # Escolhe um valor aleatório dentro das possibilidades da lista livres
        tabuleiro[pos] = simbolo_ia # Marca a posição
    
def turno_jogador(jogador, nome_ia):
    try:
        print("─" * 38)
        pos = int(input(f"👉 Sua jogada (Escolha um espaço de {AMARELO}1 a 9{RESET}): ")) - 1
    except ValueError:
        print("\n" + "─" * 40)
        ia_reagir(nome_ia, "deboche", "jogada invalida")
        time.sleep(0.6)
        return False

    if not jogada_jogador(pos, jogador):
        print("\n" + "─" * 40)
        ia_reagir(nome_ia, "deboche", "jogada invalida")
        time.sleep(0.6)
        return False

    return True

def turno_ia(ia, jogador):
    jogada_ia(ia, jogador)