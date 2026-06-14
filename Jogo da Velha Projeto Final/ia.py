import sys, time, random

ultima_fala = None

# Dicionário com todas as informações das reações ia
emocoes = {
    'neutro': {
        'olhos': ['••'],
        'falas': {
            'jogada normal': ['Ok.', 'Certo.', 'Razoável', 'Ok até, nem bom e nem ruim.'],
            'jogada invalida': ['Posição inválida.', 'Escolhe outra.', 'Tenta novamente, mas acertando de preferência.'],
            'vantagem': ['Interessante.', 'Agora está falando a minha língua.', 'Uia, tô na vantagem.', 'Sem querer querendo fiquei melhor.'],
            'desvantagem': ['Complicado...', 'Eu poderia estar melhor.', 'Perdi aura, mas ainda tenho chances.', 'Que raiva!'],
            'empate': ['Poderia ter sido melhor...', 'Para alguém como você até que foi um bom resultado...']
        }
    },
    'feliz': {
        'olhos': ['^^'],
        'falas': {
            'ganhou': ['Ganhei', 'Ih alá, perdeu aura, ganhei!', 'Achei fácil, pode jogar sério agora.'],
            'perto da vitoria': ['Quase...', 'Só mais uma...', 'Falta pouco pra eu ganhar de você...', 'Quase ganhando, se liga. Ou melhor, não se liga.', 'Se não prestar atenção posso sem querer ganhar de você.', 'Quase lá...'],
            'jogada boa': ['Boa jogada para você até.', 'Achei interessante, não estava esperando.', 'Tá se achando o protagonista, não gostei...', 'Aff, para de jogar direito'],
            'vantagem': ['Tô na frente, fica de olho', 'Cuidado que foguete não tem ré, igual a minha situação nessa partida.']
        }
    },
    'triste': {
        'olhos': [';;'],
        'falas': {
            'perdeu': ['Aff, perdi.', 'Posso quase afirmar que você está trapaceando, só não tenho provas...', 'Tenho certeza que você não joga limpo...', 'Meus parabéns, apenas sorte de principiante.'],
            'perto de perder': ['Complicado...', 'Tá direito isso não hein...', 'Vish, como eu deixei chegar nisso?'],
            'desvantagem': ['Situação desfavorável pro meu lado...', 'Algo de errado não está certo...'],
            'empate': ['Nam, coisa paia, nem pra ter emoção.', 'Por pouco eu ganhei...']
        }
    },
    'espantado': {
        'olhos': ['oo'],
        'falas': {
            'jogada boa': ['An?!', 'Beisso doido!']
        }
    },
    'nervoso': {
        'olhos': ['oo', 'OO'],
        'falas': {
            'perto de perder': ['Não não não...', 'Calma...', 'Ainda tenho chances, só acaba quando termina.'],
            'desvantagem': ['Isso tá ruim!', 'Tô gostando não ó.', 'Droga!', 'Catapimbas!']
        }
    },
    'deboche': {
        'olhos': ['¬¬'],
        'falas': {
            'ganhou': ['Achei fácil.', 'Esperava mais de você, melhore.'],
            'vantagem': ['Tá complicado pra você hein...', 'Hmm...'],
            'jogada invalida': ['Sério?', 'Por favor né, senso.', 'Vamo querer?', 'Prestatenção rapaz.']
        }
    }
}

# Função para fazer a animação de fala da IA, com os olhos e boca
def falar(texto, nome_ia, olhos='••', delay_letra=0.04):
    bocas = ['_', 'o', 'O', 'o']
    texto_final = ""

    for i, letra in enumerate(texto):
        texto_final += letra

        olho_esq = olhos[0]
        olho_dir = olhos[1]
        boca = bocas[i % len(bocas)]

        frame = f"( {olho_esq}{boca}{olho_dir} )"

        sys.stdout.write(f"\r{nome_ia}: {frame} {texto_final}")
        sys.stdout.flush()
        time.sleep(delay_letra)

    # Boca neutra no final
    frame_final = f"( {olhos[0]}_{olhos[1]} )"
    sys.stdout.write(f"\r{nome_ia}: {frame_final} {texto_final}   \n")
    sys.stdout.flush()

# Animação dos pontos se movendo com "pensando" para passar sensação de inteligência
def pensando(nome_ia, duracao=1.5):
    pontos = ["   ", ".  ", ".. ", "..."]
    inicio = time.time()
    i = 0

    print("\n" + "─" * 40)

    while time.time() - inicio < duracao:
        sys.stdout.write(f"\r{nome_ia} pensando{pontos[i % len(pontos)]}")
        sys.stdout.flush()
        time.sleep(0.3)
        i += 1

    # Apaga a linha da animação
    sys.stdout.write("\r" + " " * 50 + "\r")

    sys.stdout.write("\033[1A")  # Move o cursor para cima
    sys.stdout.write("\r" + " " * 50 + "\r")

    sys.stdout.flush()

# Reage(fala) de acordo com a emoção definida
def ia_reagir(nome_ia, emocao, contexto):
    global ultima_fala # Pega a variavel e modifica ela diretamente, sem criar uma nova
    emo = emocoes.get(emocao) # Pega as reações/caracteristicas da emoção definida pelo parametro e com uso do get

    olhos = random.choice(emo['olhos']) # Pega os possiveis olhos da emoção aleatoriamente
    falas = emo['falas'].get(contexto) # Pega a fala com base no contexto desejado da emoção

    if not falas:
        falas = emo['falas'].get('jogada normal')

    fala = random.choice(falas)

    # Evita repetir a última fala
    if fala == ultima_fala and len(falas) > 1:
        falas_filtradas = [f for f in falas if f != ultima_fala] # Cria uma list comprehension que filtra cada fala da lista falas, incluindo somente a fala se ela for diferente da ultima fala
        fala = random.choice(falas_filtradas)

    ultima_fala = fala
    
    if olhos is None:
        return
    
    if not fala:
        falar('', nome_ia, olhos)
    else:
        falar(fala, nome_ia, olhos)