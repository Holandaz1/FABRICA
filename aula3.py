# DEPURANDO
# Exercicio 1 - Lidando com um NameError (FÁCIL)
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

# Exercicio 3 - Erro de tipagem(TypeError) (MÉDIO)
"""
                        def somar(a, b):
                            return a + b

                        resultado = somar(10, "5")
                        print(resultado)
Porque o erro ocorreu: O erro acontece pelo motivo de querer juntar uma str com int
Correção:
"""
try:
    def somar(a: int, b: int):
        return a + b
    resultado = somar(10, 5)
    print(resultado)
except TypeError:
    print("Error: Não é possível a junção de str + int")


# Exercício 6 -  Erro ao Trabalhar com Dicionários (DIFICIL)
"""
                        dados = {
                            "nome": "Isaac ",
                            "idade": 25,
                            "cidade": "São Paulo"
}

                        chave = input("Digite a chave que deseja acessar: ")

                        print(f"O valor da chave '{chave}' é: {dados[chave]}")
"""

dados = {
    "nome": "Isaac",
    "idade": 25,
    "cidade": "São Paulo"
}
chave = input("Digite a chave que deseja acessar: ")
try:
    valor = dados[chave]
    print(f"O valor da chave '{chave}' é: {valor}")
except KeyError:
    valor = dados.get(chave, f"Chave '{chave}' não encontrada.")
    print(valor)
