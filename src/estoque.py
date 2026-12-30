import json
from produto import Produto

class Estoque:

    def __init__(self):
        self.produtos = []
        self.carregarProdutos() # Explicação -> quando instanciar uma classe ele carrega informações do JSON "dados.json"

    def criarProduto(self):
        
        produto = Produto() # Explicação -> Iniciar uma nova classe para podermos colocar as instancias na classe

        produto.definirNomeProduto()

        if self.verificarProdutoExistente(produto.nome) is True:
            print("Produto já cadastrado!")

        else:
            
            produto.definirPrecoProduto()
        
            produto.definirQuantidadeProduto()

            produto.status = "ativo"

            while True:
                try:
                    salvar = int(input("Deseja salvar? (1- sim/ any - não): ")) 
                    if salvar == 1:

                        self.produtos.append(produto)

                        self.salvarProdutos() # Explicação -> salva as caracteristicas do produto dentro do arquivo json
                    else:
                        print("Produto não foi salvo!" )
                    break

                except ValueError as e:
                    print(f"Error: {e}")


# Explicação -> Metodo responsavel de salvar as alterações dentro de um arquivo JSON permanente

    def salvarProdutos(self):

        dados = []

        for produto in self.produtos:
            dados.append({
                    "nome":produto.nome,
                    "preco":produto.preco,
                    "quantidade":produto.quantidade,
                    "status":produto.status
            })

            with open("dados.json", "w", encoding="utf-8") as arquivo:
                json.dump(dados, arquivo, indent=4, ensure_ascii=False)


# Explicação -> Metodo responsavel de carregar as informações do arquivo JSON para dentro da classe Estoque
    def carregarProdutos(self):

        try:
            with open("dados.json", "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

                for item in dados:
                    produto = Produto()

                    produto.nome = item["nome"]
                    produto.preco = item["preco"]
                    produto.quantidade = item["quantidade"]
                    produto.status = item["status"]

                    self.produtos.append(produto)

        except FileNotFoundError:
            self.produtos = []

# Explicação -> Metodo responsavel de listar os produtos que estão dentro da classe Estoque
    def listarProdutos(self):
        print(f"\n >> Lista de Produtos cadastrados! << ")
        for produto in self.produtos:
                print(f"Nome:{produto.nome}")
                print(f"Preço: R${produto.preco:.2f}")
                print(f"Quantidade: {produto.quantidade}")
                print(f"Status: {produto.status}")
                print("=" * 24)


    # Explicação -> Metodo responsavel de buscar um produto dentro da classe Estoque

    def buscarProduto(self, nome):
            
        for produto in self.produtos:
            if nome.lower().strip() == produto.nome.lower().strip():
                return produto

        return None

            
    # Praque serve:
    # Responsável por localizar um produto dentro da lista de produtos do estoque.
    # O método percorre a lista e compara o nome informado com o nome de cada produto.
    # Caso encontre o produto, retorna seu objeto.
    # Caso contrário, retorna None, indicando que o produto não foi encontrado.

    # Explicação -> Metodo responsavel de atualizar as informações de um produto dentro da classe Estoque
    
    
    def atualizarProduto(self):

        print(f"\n>> Atualizar Produto! <<\n")

        nome = input("Insira o nome do produto para atualizar: ")
        prod = self.buscarProduto(nome)

        if prod is None:
            print("Produto não encontrado!")
            return

        print("\n>> Informe os novos dados <<\n")

        # Guardar os dados antigos para permitir cancelamento
        nome_antigo = prod.nome
        preco_antigo = prod.preco
        quantidade_antiga = prod.quantidade

        prod.definirNomeProduto()

        # Verificar se o novo nome pertence a outro produto
        produto_existente = self.buscarProduto(prod.nome)

        if produto_existente is not None and produto_existente is not prod:
            print("Já existe outro produto com esse nome!")

            prod.nome = nome_antigo
            return

        prod.definirPrecoProduto()
        prod.definirQuantidadeProduto()

        while True:
            try:
                salvar = int(input("\nDeseja salvar as alterações? (1 - sim / 0 - não): "))

                if salvar == 1:
                    self.salvarProdutos()
                    print("Produto atualizado com sucesso!")
                    break

                elif salvar == 0:
                    prod.nome = nome_antigo
                    prod.preco = preco_antigo
                    prod.quantidade = quantidade_antiga

                    print("Atualização cancelada!")
                    break

                else:
                    print("Opção inválida! Digite 1 ou 0.")

            except ValueError:
                print("Digite somente números!")


        # Pra que serve:
        # Responsável por atualizar as informações de um produto já existente no estoque.
        # Recebe o produto como parâmetro e chama os métodos responsáveis por alterar
        # seu nome, preço e quantidade.
        # Ao finalizar as alterações, chama o método salvarProdutos()
        # para registrar as informações atualizadas.


    # Explicação -> Remove o Produto e suas caracteristicas do estoque

    def removerProduto(self):

        nome = str(input("Insira o nome do Produto: "))
        prod_remover = self.buscarProduto(nome)

        if prod_remover is None:
            print("Produto não encontrado!")

        else:
            self.produtos.remove(prod_remover)
                            
            self.salvarProdutos()

    # Pra que serve:
    # Responsavel por excluir um registro selecionado dentro do arquivo JSON.
    # Recebe apenas o nome do objeto armazenado e exlui permanentemente.


    # Explicação -> Verifica se o produto desejado existe dentro do registro

    def verificarProdutoExistente(self, produto):
        if self.buscarProduto(produto) is None:
            return False
        
        else:
            return True

    # Pra que serve:
    # Responsavel por automatizar, impedir produtos duplicados e validação.
    # Recebe o nome do produto e retorna (True) se tiver item no estoque.
    # (False) caso não houver no estoque.