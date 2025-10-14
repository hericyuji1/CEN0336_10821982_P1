# script_ntcomp.py
# Este programa conta quantas vezes cada nucleotídeo (A, T, C, G) aparece em uma sequência de DNA.
# Solicita ao usuário que insira uma sequência de DNA
sequencia = input("Digite uma sequência de DNA (somente letras A, T, C, G): ").upper()

# Verifica se a sequência contém apenas caracteres válidos
for letra in sequencia:
    if letra not in ['A', 'T', 'C', 'G']:
        print("Erro: sequência contém caracteres inválidos.")
        exit()  # Encerra o programa se houver erro

# Inicializa contadores para cada nucleotídeo
contA = 0
contT = 0
contC = 0
contG = 0

# Percorre cada caractere da sequência e conta os nucleotídeos
for letra in sequencia:
    if letra == 'A':
        contA += 1
    elif letra == 'T':
        contT += 1
    elif letra == 'C':
        contC += 1
    elif letra == 'G':
        contG += 1

# Exibe os resultados da contagem dos caracteres
print("A:", contA)
print("T:", contT)
print("C:", contC)
print("G:", contG)

