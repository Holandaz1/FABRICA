# DEPURANDO
# Exercicio 1 - Identificando um Erro de Sintaxe
"""
                            print("Olá, mundo!"
Correção:
"""
print("Olá, mundo!")

"""
Explicação do que aconteceu e por que o erro ocorreu: 
Erro cometido pela causa de não existir o fechamento de parenteses
"""

# Exercicio 2 - Lidando com um NameError 
"""
                            print(nome) 
Correção:                         
"""

nome = "Lucas"
print(nome)

"""
Porque o erro ocorreu: 
Acontece quando o python não consegue encontrar uma função, modulo ou nome de uma variável
"""

# Exercicio 3 - Erro de tipagem(TypeError)
"""
                        def somar(a, b):
                            return a + b

                        resultado = somar(10, "5")
                        print(resultado)
Porque o erro ocorreu: O erro acontece pelo motivo de querer juntar uma str com int
Correção:
"""
try:
    def somar(a, b):
        return a + b
    resultado = somar(10, "5")
    print(resultado)
except TypeError:
    print("Error: Não é possível a junção de str + int")


# Exercício 4 - Corrigindo um Erro de Índice (IndexError)
