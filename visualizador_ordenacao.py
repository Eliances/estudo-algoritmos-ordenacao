"""
Visualizador de algoritmos de ordenação: 6 algoritmos lado a lado.

  Bubble Sort, Merge Sort, Quick Sort, Insertion Sort, Selection Sort, Heap Sort

Todos recebem a MESMA lista aleatória e andam no MESMO ritmo:
cada "passo" = 1 operação (uma comparação, uma troca/escrita ou uma divisão).

Embaixo de cada gráfico aparece o código Python da função que está rodando,
com a linha atual destacada em amarelo. As linhas em azul são as chamadas
"de fora" que ainda estão esperando (a pilha de chamadas / recursão).
O código mostrado é lido DESTE arquivo (com o módulo `inspect`), então se
você alterar um algoritmo aqui, a tela mostra a sua versão.

Instalação:   pip install pygame
Execução:     python visualizador_ordenacao.py

Controles:
  ESPAÇO       pausar / continuar
  ↑ / ↓        mais rápido / mais devagar
  → (pausado)  avançar um passo de cada vez
  F            alternar entre barras e círculos (figuras)
  R            nova lista aleatória (reinicia todos)
  + / -        mais / menos elementos (reinicia)
  ESC          sair
  (a janela pode ser redimensionada)
"""

import inspect
import random

import pygame

# ---------------------------------------------------------------------------
# Configurações
# ---------------------------------------------------------------------------
FPS = 60
QTD_INICIAL = 30
COLUNAS, LINHAS = 3, 2

COR_FUNDO = (24, 26, 33)
COR_CELULA = (30, 33, 42)
COR_TEXTO = (230, 230, 230)
COR_TEXTO_FRACO = (150, 155, 170)
COR_NORMAL = (100, 150, 230)
COR_COMPARANDO = (240, 200, 60)    # amarelo: elementos sendo comparados
COR_TROCANDO = (235, 80, 80)       # vermelho: elemento sendo movido/escrito
COR_ORDENADO = (90, 200, 120)      # verde: já está na posição final
COR_FAIXA = (42, 48, 66)           # pedaço da lista em que o algoritmo trabalha
COR_CODIGO_FUNDO = (18, 19, 25)
COR_LINHA_ATUAL = (110, 90, 20)    # linha executando agora
COR_LINHA_PILHA = (35, 50, 85)     # chamadas que estão esperando (recursão)
COR_DEF = (120, 170, 255)

# Atraso entre passos em milissegundos (↑/↓ percorrem esta lista)
VELOCIDADES = [1000, 600, 300, 150, 80, 40, 20, 10, 5, 2, 0]


# ---------------------------------------------------------------------------
# Algoritmos
#
# Cada algoritmo é um GERADOR: em vez de ordenar tudo de uma vez, ele faz um
# pedacinho e usa `yield` para devolver o controle para a tela desenhar.
# O que ele "yielda" é um dicionário dizendo quais índices destacar.
#
# Convenção para a tela de código: o `yield {...}` vem logo ANTES da linha
# que faz a operação, então a linha destacada é a que vai ser executada.
# As linhas `estado[...]` e `yield {...}` são só "instrumentação" e ficam
# escondidas na tela; `yield from` aparece como uma chamada normal.
# ---------------------------------------------------------------------------

# --- Bubble Sort: compara vizinhos e troca; o maior "borbulha" pro final ---
def bubble_sort(lista, estado):
    n = len(lista)
    for fim in range(n - 1, 0, -1):
        houve_troca = False
        for i in range(fim):
            estado["comparacoes"] += 1
            yield {"comparando": (i, i + 1)}
            if lista[i] > lista[i + 1]:
                estado["trocas"] += 1
                yield {"trocando": (i, i + 1)}
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                houve_troca = True
        estado["ordenados"].add(fim)
        if not houve_troca:
            break


# --- Merge Sort: divide ao meio até sobrar 1, depois intercala as metades ---
def merge_sort(lista, estado, inicio, fim):
    if fim - inicio <= 1:
        return
    yield {"faixa": (inicio, fim)}
    meio = (inicio + fim) // 2
    yield from merge_sort(lista, estado, inicio, meio)
    yield from merge_sort(lista, estado, meio, fim)
    yield from intercalar(lista, estado, inicio, meio, fim)


def intercalar(lista, estado, inicio, meio, fim):
    esquerda, direita = lista[inicio:meio], lista[meio:fim]
    i = j = 0
    k = inicio
    while i < len(esquerda) and j < len(direita):
        estado["comparacoes"] += 1
        yield {"comparando": (inicio + i, meio + j), "faixa": (inicio, fim)}
        if esquerda[i] <= direita[j]:
            estado["trocas"] += 1
            yield {"trocando": (k,), "faixa": (inicio, fim)}
            lista[k] = esquerda[i]
            i += 1
        else:
            estado["trocas"] += 1
            yield {"trocando": (k,), "faixa": (inicio, fim)}
            lista[k] = direita[j]
            j += 1
        k += 1
    for valor in esquerda[i:] + direita[j:]:
        estado["trocas"] += 1
        yield {"trocando": (k,), "faixa": (inicio, fim)}
        lista[k] = valor
        k += 1


# --- Quick Sort: escolhe um pivô, menores à esquerda, maiores à direita ---
def quick_sort(lista, estado, inicio, fim):
    if inicio >= fim:
        if inicio == fim:
            estado["ordenados"].add(inicio)
        return
    p = yield from particionar(lista, estado, inicio, fim)
    yield from quick_sort(lista, estado, inicio, p - 1)
    yield from quick_sort(lista, estado, p + 1, fim)


def particionar(lista, estado, inicio, fim):
    pivo = lista[fim]
    i = inicio
    for j in range(inicio, fim):
        estado["comparacoes"] += 1
        yield {"comparando": (j, fim), "faixa": (inicio, fim + 1)}
        if lista[j] < pivo:
            estado["trocas"] += 1
            yield {"trocando": (i, j), "faixa": (inicio, fim + 1)}
            lista[i], lista[j] = lista[j], lista[i]
            i += 1
    estado["trocas"] += 1
    yield {"trocando": (i, fim), "faixa": (inicio, fim + 1)}
    lista[i], lista[fim] = lista[fim], lista[i]
    estado["ordenados"].add(i)
    return i


# --- Insertion Sort: pega o próximo e vai "empurrando" pra esquerda ---
def insertion_sort(lista, estado):
    for i in range(1, len(lista)):
        j = i
        while j > 0:
            estado["comparacoes"] += 1
            yield {"comparando": (j - 1, j), "faixa": (0, i + 1)}
            if lista[j - 1] <= lista[j]:
                break
            estado["trocas"] += 1
            yield {"trocando": (j - 1, j), "faixa": (0, i + 1)}
            lista[j - 1], lista[j] = lista[j], lista[j - 1]
            j -= 1


# --- Selection Sort: acha o menor do resto e coloca na próxima posição ---
def selection_sort(lista, estado):
    n = len(lista)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            estado["comparacoes"] += 1
            yield {"comparando": (menor, j)}
            if lista[j] < lista[menor]:
                menor = j
        if menor != i:
            estado["trocas"] += 1
            yield {"trocando": (i, menor)}
            lista[i], lista[menor] = lista[menor], lista[i]
        estado["ordenados"].add(i)


# --- Heap Sort: monta um "heap" (maior no topo) e tira o topo repetidamente ---
def heap_sort(lista, estado):
    n = len(lista)
    for i in range(n // 2 - 1, -1, -1):
        yield from afundar(lista, estado, i, n)
    for fim in range(n - 1, 0, -1):
        estado["trocas"] += 1
        yield {"trocando": (0, fim)}
        lista[0], lista[fim] = lista[fim], lista[0]
        estado["ordenados"].add(fim)
        yield from afundar(lista, estado, 0, fim)


def afundar(lista, estado, raiz, tamanho):
    while True:
        maior = raiz
        esq, dir_ = 2 * raiz + 1, 2 * raiz + 2
        if esq < tamanho:
            estado["comparacoes"] += 1
            yield {"comparando": (esq, maior), "faixa": (0, tamanho)}
            if lista[esq] > lista[maior]:
                maior = esq
        if dir_ < tamanho:
            estado["comparacoes"] += 1
            yield {"comparando": (dir_, maior), "faixa": (0, tamanho)}
            if lista[dir_] > lista[maior]:
                maior = dir_
        if maior == raiz:
            return
        estado["trocas"] += 1
        yield {"trocando": (raiz, maior), "faixa": (0, tamanho)}
        lista[raiz], lista[maior] = lista[maior], lista[raiz]
        raiz = maior


# Nome na tela, como iniciar o gerador, e quais funções mostrar no código
ALGORITMOS = [
    ("Bubble Sort", lambda l, e: bubble_sort(l, e), [bubble_sort]),
    ("Merge Sort", lambda l, e: merge_sort(l, e, 0, len(l)),
     [merge_sort, intercalar]),
    ("Quick Sort", lambda l, e: quick_sort(l, e, 0, len(l) - 1),
     [quick_sort, particionar]),
    ("Insertion Sort", lambda l, e: insertion_sort(l, e), [insertion_sort]),
    ("Selection Sort", lambda l, e: selection_sort(l, e), [selection_sort]),
    ("Heap Sort", lambda l, e: heap_sort(l, e), [heap_sort, afundar]),
]


# ---------------------------------------------------------------------------
# Código-fonte mostrado na tela
# ---------------------------------------------------------------------------
def eh_instrumentacao(texto):
    s = texto.strip()
    return (not s or s.startswith("#") or s.startswith("estado[")
            or s.startswith("yield {"))


class CodigoFonte:
    """Lê o código real das funções e cria um mapa
    (função, número da linha no arquivo) -> linha mostrada na tela."""

    def __init__(self, funcoes):
        self.linhas = []        # lista de (texto, eh_def)
        self.mapa = {}
        for funcao in funcoes:
            if self.linhas:
                self.linhas.append(("", False))
            fontes, primeira = inspect.getsourcelines(funcao)
            codigo = funcao.__code__
            pendentes = []
            ultima_visivel = None
            for k, texto in enumerate(fontes):
                numero = primeira + k
                if eh_instrumentacao(texto):
                    # linha escondida: aponta para a próxima linha visível
                    pendentes.append(numero)
                    continue
                texto = (texto.rstrip().replace("yield from ", "")
                         .replace(", estado", ""))
                idx = len(self.linhas)
                self.linhas.append((texto, texto.startswith("def ")))
                for n in pendentes + [numero]:
                    self.mapa[(codigo, n)] = idx
                pendentes = []
                ultima_visivel = idx
            for n in pendentes:
                self.mapa[(codigo, n)] = ultima_visivel


# ---------------------------------------------------------------------------
# Um "painel" = um algoritmo rodando sobre sua própria cópia da lista
# ---------------------------------------------------------------------------
class Painel:
    def __init__(self, nome, iniciar, funcoes, valores):
        self.nome = nome
        self.lista = list(valores)          # cópia própria
        self.estado = {"comparacoes": 0, "trocas": 0, "ordenados": set()}
        self.gerador = iniciar(self.lista, self.estado)
        self.codigo = CodigoFonte(funcoes)
        self.destaque = {}
        self.terminou = False
        self.passos = 0
        self.colocacao = None

    def passo(self):
        """Avança o algoritmo uma operação."""
        if self.terminou:
            return
        try:
            self.destaque = next(self.gerador)
            self.passos += 1
        except StopIteration:
            self.terminou = True
            self.destaque = {}

    def pilha_de_chamadas(self):
        """Segue a corrente de `yield from` até a função mais interna e
        devolve as linhas (na tela) em que cada chamada está parada."""
        linhas = []
        g = self.gerador
        while g is not None and g.gi_frame is not None:
            frame = g.gi_frame
            idx = self.codigo.mapa.get((frame.f_code, frame.f_lineno))
            if idx is not None:
                linhas.append(idx)
            g = g.gi_yieldfrom if inspect.isgenerator(g.gi_yieldfrom) else None
        return linhas

    # ----------------------------------------------------------------- desenho
    def desenhar(self, tela, r, fontes, modo_figuras, maximo, frac_codigo):
        fonte_titulo, fonte_info, fonte_codigo = fontes
        pygame.draw.rect(tela, COR_CELULA, r, border_radius=6)

        # Cabeçalho
        x, y = r.x + 10, r.y + 6
        titulo = self.nome
        if self.terminou:
            titulo += f"   PRONTO! {self.colocacao}º lugar"
        cor_titulo = COR_ORDENADO if self.terminou else COR_TEXTO
        tela.blit(fonte_titulo.render(titulo, True, cor_titulo), (x, y))
        y += fonte_titulo.get_linesize()
        pilha = self.pilha_de_chamadas()
        info = (f"Passos: {self.passos}   Comparações: "
                f"{self.estado['comparacoes']}   Trocas/escritas: "
                f"{self.estado['trocas']}   Pilha: {len(pilha)}")
        tela.blit(fonte_info.render(info, True, COR_TEXTO_FRACO), (x, y))
        y += fonte_info.get_linesize() + 4

        resto = r.bottom - 6 - y
        altura_codigo = int(resto * frac_codigo)
        barras = pygame.Rect(r.x + 8, y, r.width - 16,
                             resto - altura_codigo - 6)
        codigo = pygame.Rect(r.x + 8, barras.bottom + 6, r.width - 16,
                             altura_codigo)
        self.desenhar_barras(tela, barras, modo_figuras, maximo)
        self.desenhar_codigo(tela, codigo, fonte_codigo, pilha)

    def desenhar_barras(self, tela, a, modo_figuras, maximo):
        n = len(self.lista)
        largura_item = a.width / n

        faixa = self.destaque.get("faixa")
        if faixa and not self.terminou:
            x0 = a.x + faixa[0] * largura_item
            x1 = a.x + faixa[1] * largura_item
            pygame.draw.rect(tela, COR_FAIXA, (x0, a.y, x1 - x0, a.height))

        comparando = set(self.destaque.get("comparando", ()))
        trocando = set(self.destaque.get("trocando", ()))

        for idx, valor in enumerate(self.lista):
            if idx in trocando:
                cor = COR_TROCANDO
            elif idx in comparando:
                cor = COR_COMPARANDO
            elif self.terminou or idx in self.estado["ordenados"]:
                cor = COR_ORDENADO
            else:
                cor = COR_NORMAL

            proporcao = valor / maximo
            x = a.x + idx * largura_item
            if modo_figuras:
                raio = max(2, proporcao * min(largura_item / 2 - 1,
                                              a.height / 2))
                cx = int(x + largura_item / 2)
                cy = int(a.bottom - raio)
                pygame.draw.circle(tela, cor, (cx, cy), int(raio))
            else:
                h = proporcao * a.height
                pygame.draw.rect(tela, cor, (x + 1, a.bottom - h,
                                             max(1, largura_item - 2), h))

    def desenhar_codigo(self, tela, a, fonte, pilha):
        pygame.draw.rect(tela, COR_CODIGO_FUNDO, a, border_radius=4)
        tela.set_clip(a)
        altura_linha = fonte.get_linesize()
        atual = pilha[-1] if pilha and not self.terminou else None
        esperando = set(pilha[:-1]) if not self.terminou else set()

        # Rolagem automática: se não couber tudo, mantém a linha atual no meio
        total = len(self.codigo.linhas)
        cabem = max(1, (a.height - 6) // altura_linha)
        inicio = 0
        if total > cabem and atual is not None:
            inicio = min(max(0, atual - cabem // 2), total - cabem)

        for i, (texto, eh_def) in enumerate(self.codigo.linhas):
            if i < inicio:
                continue
            y = a.y + 3 + (i - inicio) * altura_linha
            if i == atual:
                pygame.draw.rect(tela, COR_LINHA_ATUAL,
                                 (a.x, y, a.width, altura_linha))
            elif i in esperando:
                pygame.draw.rect(tela, COR_LINHA_PILHA,
                                 (a.x, y, a.width, altura_linha))
            prefixo = "> " if i == atual else "  "
            cor = COR_DEF if eh_def else COR_TEXTO
            tela.blit(fonte.render(prefixo + texto, True, cor), (a.x + 4, y))
        tela.set_clip(None)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def criar_paineis(qtd):
    valores = [random.randint(1, 100) for _ in range(qtd)]
    return [Painel(nome, iniciar, funcoes, valores)
            for nome, iniciar, funcoes in ALGORITMOS], max(valores)


_cache_fontes = {}


def fonte(nome, tamanho, negrito=False):
    chave = (nome, tamanho, negrito)
    if chave not in _cache_fontes:
        _cache_fontes[chave] = pygame.font.SysFont(nome, tamanho, bold=negrito)
    return _cache_fontes[chave]


MONO = "dejavusansmono,consolas,menlo,couriernew,monospace"
FRAC_CODIGO = 0.66     # quanto da célula (abaixo do título) é do código


def calcular_layout(largura, altura, paineis):
    """Divide a janela em uma grade 3x2 e escolhe um tamanho de fonte
    para o código que caiba na célula."""
    topo = 34
    cel_w = (largura - 10) // COLUNAS
    cel_h = (altura - topo - 5) // LINHAS
    celulas = []
    for k in range(len(paineis)):
        col, lin = k % COLUNAS, k // COLUNAS
        celulas.append(pygame.Rect(5 + col * cel_w + 3, topo + lin * cel_h + 3,
                                   cel_w - 6, cel_h - 6))

    max_linhas = max(len(p.codigo.linhas) for p in paineis)
    max_chars = max(len(t) for p in paineis for t, _ in p.codigo.linhas) + 2
    tam_info = max(10, min(15, cel_w // 38))
    tam_titulo = tam_info + 5
    altura_codigo = (cel_h - 6 - 12 - (tam_titulo + 5) - (tam_info + 8)) * FRAC_CODIGO
    # Maior fonte (até 15) em que a linha mais longa cabe na largura.
    # Se o código não couber na altura, a gente aceita diminuir até 12;
    # abaixo disso fica ilegível, então o código passa a ROLAR sozinho.
    tam = 15
    while tam > 8 and fonte(MONO, tam).size("M" * max_chars)[0] > cel_w - 30:
        tam -= 1
    while (tam > 12 and
           fonte(MONO, tam).get_linesize() * max_linhas + 6 > altura_codigo):
        tam -= 1
    fontes = (fonte("arial", tam_titulo, True), fonte("arial", tam_info),
              fonte(MONO, tam))
    return celulas, fontes


def main():
    pygame.init()
    info = pygame.display.Info()
    largura = min(1800, info.current_w - 40) if info.current_w > 0 else 1600
    altura = min(1050, info.current_h - 90) if info.current_h > 0 else 950
    tela = pygame.display.set_mode((largura, altura), pygame.RESIZABLE)
    pygame.display.set_caption("Visualizador de algoritmos de ordenação")
    relogio = pygame.time.Clock()

    qtd = QTD_INICIAL
    paineis, maximo = criar_paineis(qtd)
    vel_idx = 4                     # começa em 80 ms por passo
    pausado = True                  # começa pausado: aperte ESPAÇO
    modo_figuras = False
    acumulado = 0
    terminados = 0

    rodando = True
    while rodando:
        dt = relogio.tick(FPS)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                reiniciar = False
                if evento.key == pygame.K_ESCAPE:
                    rodando = False
                elif evento.key == pygame.K_SPACE:
                    pausado = not pausado
                elif evento.key == pygame.K_UP:
                    vel_idx = min(vel_idx + 1, len(VELOCIDADES) - 1)
                elif evento.key == pygame.K_DOWN:
                    vel_idx = max(vel_idx - 1, 0)
                elif evento.key == pygame.K_RIGHT and pausado:
                    for p in paineis:
                        p.passo()
                elif evento.key == pygame.K_f:
                    modo_figuras = not modo_figuras
                elif evento.key == pygame.K_r:
                    reiniciar = True
                elif evento.key in (pygame.K_PLUS, pygame.K_EQUALS,
                                    pygame.K_KP_PLUS):
                    qtd = min(qtd + 10, 200)
                    reiniciar = True
                elif evento.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    qtd = max(qtd - 10, 10)
                    reiniciar = True
                if reiniciar:
                    paineis, maximo = criar_paineis(qtd)
                    pausado, terminados = True, 0

        # Avança TODOS os algoritmos juntos, no mesmo ritmo
        if not pausado:
            atraso = VELOCIDADES[vel_idx]
            acumulado += dt
            if atraso == 0:
                passos = 50                      # velocidade máxima
                acumulado = 0
            else:
                passos = int(acumulado // atraso)
                acumulado -= passos * atraso
            for _ in range(passos):
                for p in paineis:
                    p.passo()
        else:
            acumulado = 0

        # Ordem de chegada (quem termina no mesmo passo empata)
        novos = [p for p in paineis if p.terminou and p.colocacao is None]
        for p in novos:
            p.colocacao = terminados + 1
        terminados += len(novos)

        # Desenho
        largura, altura = tela.get_size()
        celulas, fontes = calcular_layout(largura, altura, paineis)
        tela.fill(COR_FUNDO)
        estado_txt = "PAUSADO (ESPAÇO inicia)" if pausado else "RODANDO"
        topo = (f"{estado_txt}   |   Atraso: {VELOCIDADES[vel_idx]} ms/passo   |   "
                f"{qtd} elementos   |   Setas cima/baixo: velocidade   "
                f"Seta dir.: 1 passo   F: figuras   R: nova lista   +/-: qtd")
        tela.blit(fontes[1].render(topo, True, COR_TEXTO), (10, 9))
        for p, cel in zip(paineis, celulas):
            p.desenhar(tela, cel, fontes, modo_figuras, maximo, FRAC_CODIGO)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
