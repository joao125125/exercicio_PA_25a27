class produto:
    def __init__ (self, nome, preco):
     self.preco = preco
     self.nome = nome

    def mostrar(self):
        print (f"nome do produto {self.nome} preço do produto {self.preco}")
        
produto1 = produto ("leite", 4.50)
produto2 = produto ("creme de leite", 3.99)

