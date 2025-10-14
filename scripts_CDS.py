
# O script recebe uma sequência de DNA e seis coordenadas,
# identifica as regiões codificantes (CDS1, CDS2 e CDS3),
# verifica as junções entre elas e exibe a sequência concatenada final.

import sys

# 1- Verificação de número de argumentos
if len(sys.argv) != 8:
    print("Uso correto: python3 script_CDS.py <sequência_DNA> <n1> <n2> <n3> <n4> <n5> <n6>")
    sys.exit()

# 2- Coleta os argumentos

seq = sys.argv[1].upper()
try:
    n1, n2, n3, n4, n5, n6 = map(int, sys.argv[2:])
except ValueError:
    print("Erro: as coordenadas devem ser números inteiros.")
    sys.exit()

# 3- Validação de limites

tamanho = len(seq)
for n in [n1, n2, n3, n4, n5, n6]:
    if n > tamanho or n < 0:
        print(f"Erro: coordenada {n} fora dos limites da sequência (0 - {tamanho}).")
        sys.exit()

# 4- Extração das regiões CDS

CDS1 = seq[n1:n2]
CDS2 = seq[n3:n4]
CDS3 = seq[n5:n6]


#  Verificação das Concatenações

intron1 = seq[n2:n3]
intron2 = seq[n4:n5]

if not (intron1.startswith("GT") and intron1.endswith("AG")):
    print("Erro: intron entre CDS1 e CDS2 não começa com GT e termina com AG.")
    sys.exit()

if not (intron2.startswith("GT") and intron2.endswith("AG")):
    print("Erro: intron entre CDS2 e CDS3 não começa com GT e termina com AG.")
    sys.exit()


#  Concatenação e Print da resposta

transcrito = CDS1 + CDS2 + CDS3
print("Sequência final concatenada:")
print(transcrito)

