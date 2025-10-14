#!/usr/bin/env python3
"""
Script: hipotenusa.py
Descrição: Calcula o quadrado da hipotenusa de um triângulo retângulo
           a partir de dois lados inteiros positivos fornecidos na linha de comando.
Autor: [Heric Yuji Silveira Sebata]
"""

import sys
import math

def main():
    # Verifica se o usuário passou exatamente 2 argumentos além do nome do script
    if len(sys.argv) != 3:
        print("Erro: você deve fornecer exatamente 2 números inteiros positivos menores que 500.")
        print("Uso: python hipotenusa.py <a> <b>")
        sys.exit(1)

    try:
        # Tenta converter os argumentos para inteiros
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print("Erro: os valores fornecidos devem ser números inteiros.")
        sys.exit(1)

    # Verifica se os valores estão dentro do intervalo permitido
    if a <= 0 or b <= 0 or a >= 500 or b >= 500:
        print("Erro: os valores devem ser inteiros positivos menores que 500.")
        sys.exit(1)

    # Calcula o quadrado da hipotenusa usando o Teorema de Pitágoras
    # hipotenusa² = a² + b²
    quadrado_hipotenusa = math.pow(a, 2) + math.pow(b, 2)

    # Exibe o resultado no formato solicitado
    print(f"Quadrado da hipotenusa para o triângulo retângulo com lados a={a} e b={b} é {int(quadrado_hipotenusa)}")
# Executa a função main() apenas se este arquivo for rodado diretamente (não quando importado)
if __name__ == "__main__":
    main()
