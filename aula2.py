# QUARTA-FEIRA 04\09 - Uso do git e venv
import math
# QUINTA-FEIRA 05\09
"""O que é
import
if e else
booleano
operadores
O que é POO
O que é pip 
O que é requirements.txt , Como Criar e por que serve (sempre atualiza-lo, pip freeze > requiriments.txt)
cd (cd "nome do pasta (q quer ser direcionado, caso não esteja rodando"))
Deixar de usar print, e utilizar funções e return
O que é dict(dicionario) - armazenar valores (mesma coisa que usar variaveis)
O que é @staticmethod - criar metodos (usa-se @staticmethod quando cria uma classe, não utiliza-se muito no merado trabalho)
self - Ele é usado dentro dos métodos de uma classe para acessar atributos e outros métodos da instância atual.
"""

# PRATICA
# DESAFIO 1 - leia um n. do usuario e mostre a raiz quadrada dele, utilizando math.sqrt (usando return)

n = int(input('Escolha um número: '))
def raiz_quadrada(n):
    return "{:.2f}".format(math.sqrt(n))
print(raiz_quadrada(n))

# DESAFIO 2 Escreva um programa que leia um número real (float) do usuário e apresente: arrendondamento pra cima\baixo 
# e pelo n. real mais proximo, usando math.floor\ceil() e round()

n = float(input('Fale um número: '))

def cima(n):
    a = math.ceil(n)
    b = math.floor(n)
    c = round(n)
    return a, b, c
print(cima(n))

# DESAFIO 3 Crie uma classe chamada FiguraGeometrica que tenha métodos para calcular: A área de um círculo, dado o raio
# A área de um triângulo, dados base e altura; A hipotenusa de um triângulo retângulo, dados os catetos; O usuário 
# poderá escolher qual cálculo deseja realizar. usando math.pi() , pow e sqrt

class FiguraGeometrica:
    def area_triangulo(base, altura):
        return (base * altura) / 2
    def area_circulo(raio):
        return math.pi * math.pow(raio, 2)
    def tri_retangulo(cateto1, cateto2):
        return math.sqrt(math.pow(cateto1, 2) + math.pow(cateto2, 2))


# DESAFIO 4 Crie uma classe Animal com o método falar(). Crie as classes Gato e Cachorro, que herdam de Animal
# e sobrescrevem o método falar() para retornar: "Miau" para gatos e "Au au" para cachorros

class Animal:
    def falar(self):
        pass
class Gato(Animal):
    def falar(self):
        return "Miau"
class Cachorro(Animal):
    def falar(self):
        return "Au au"
gato = Gato()
cachorro = Cachorro()
print(gato.falar)
print(cachorro.falar)

# DESAFIO 5 Continuando a 4, crie atributos nome() e idade (); Na classe base Animal, implemente o método apresentar()
# que retorna uma string com o nome e a idade. As classes Gato e Cachorro herdam de Animal continuam sobrescrevendo 
# falar().

class Animal:
    def falar(self):
       pass
class Gato(Animal):
    def falar(self):
        return 'Miau'
class Cachorro(Animal):
    def falar(self):
        return 'Au au'
gato = Gato()
cachorro = Cachorro()
print(gato.falar)
print(cachorro.falar)

# DESAFIO 6

class Zoologico:
    def __init__(self):
        self.animais = []
    def adicionar_animal(self, animal):
        self.animais.append(animal)
    def listar_animais(self):
        return [f"(a.apresentar()) Faz: (a.falar())" for a in self.animais]
    def filtrar_por_tipo(self, tipo):
        return [a for a in self.animais if isinstance(a, tipo)]
