def ler_matrizes_arquivo(nome_arquivo):
    with open(nome_arquivo, 'r') as f:
        linhas = f.readlines()

    matriz_a, matriz_b = [], []
    lendo_a = True

    for linha in linhas:
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        valores = list(map(int, linha.split()))
        if lendo_a:
            matriz_a.append(valores)
            if len(matriz_a) == len(valores):  # Supondo matriz quadrada
                lendo_a = False
        else:
            matriz_b.append(valores)

    return matriz_a, matriz_b

def eh_quadrada(matriz):
    return all(len(linha) == len(matriz) for linha in matriz)

def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

def multiplicar_matrizes(matriz_a, matriz_b):
    n = len(matriz_a)
    resultado = [[0]*n for _ in range(n)]

    print("\n=== Passo a passo da multiplicação ===")
    for i in range(n):
        for j in range(n):
            soma = 0
            for k in range(n):
                parcial = multiplicar(matriz_a[i][k], matriz_b[k][j])
                print(f"A[{i}][{k}] * B[{k}][{j}] = {matriz_a[i][k]} * {matriz_b[k][j]} = {parcial}")
                soma = somar(soma, parcial)
            resultado[i][j] = soma
            print(f"Resultado[{i}][{j}] = {soma}\n")

    return resultado

def imprimir_matriz(nome, matriz):
    print(f"--- {nome} ---")
    for linha in matriz:
        print(" ".join(map(str, linha)))
    print()

def main():
    matriz_a, matriz_b = ler_matrizes_arquivo("matrizes.txt")

    if not (eh_quadrada(matriz_a) and eh_quadrada(matriz_b)):
        print("Erro: As matrizes não são quadradas.")
        return

    if len(matriz_a) != len(matriz_b):
        print("Erro: As matrizes não têm o mesmo tamanho.")
        return

    imprimir_matriz("Matriz A", matriz_a)
    imprimir_matriz("Matriz B", matriz_b)

    resultado = multiplicar_matrizes(matriz_a, matriz_b)

    imprimir_matriz("Resultado (A x B)", resultado)

if __name__ == "__main__":
    main()
