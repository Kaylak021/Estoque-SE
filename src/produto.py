import pandas as pd
import json

class Produto:
    def __init__(self):
        self.nome = None
        self.preco = None
        self.quantidade = 0

        self.status = "Ativo"

# -- Explicacão -> Ele é responsavel por coletar e futuramente instanciar na classe o nome inserido!

    def definirNomeProduto(self):
        while True:
            try:
                nome = input("Insira o nome do Produto: ").strip().lower()
                        
                if len(nome) <= 2:
                    raise ValueError("Quantidade de caracteres insuficientes!")

                self.nome = nome
                return
            
            except ValueError as e:
                print(f"ERROR: {e}")

# -- Explicacão -> Ele é responsavel por coletar e futuramente instanciar na classe o preco inserido!

    def definirPrecoProduto(self):
        while True:
            try:
                preco = float(input("Insira o preço: R$"))

                if preco <= 0 or preco > 100000:
                    raise ValueError("O valor inserido e invalido!")
                
                self.preco = preco
                return
            
            except ValueError as e:
                print(f"ERROR: {e}")

# -- Explicacão -> Ela é responsavel por coletar e futuramente instanciar na classe a quantidade inserida!

    def definirQuantidadeProduto(self):
        while True:
            try:

                quantidade = int(input("Insira a quantidade do produto disponivel: "))

                if quantidade < 0:
                    raise ValueError("Quantidade Inserida Invalida!")

                self.quantidade = quantidade
                return

            except ValueError as e:
                print(f"ERROR: {e}")

