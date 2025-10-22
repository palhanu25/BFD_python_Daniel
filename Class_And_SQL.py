#                  EXERCICIO 1
#                 VVVVVVVVVVVVV

class Carros_informações:#criando a classe de informações de carros
    def __init__(self, modelo, marca, ano_de_lancamento, potencia, tipo_de_cambio, preco_lancamento):
    #colocando valores nos atributos
        self.modelo = modelo
        self.marca = marca
        self.ano_de_lancamento = ano_de_lancamento
        self.potencia = potencia
        self.tipo_de_cambio = tipo_de_cambio
        self.preco_lancamento = preco_lancamento
    
    #criando os metodos como foi pedido
    def retorna_modelo(self):
        return f"O modelo do carro é {self.modelo}"
    
    def retorna_marca(self):
        return f"A marca do {self.modelo} é {self.marca}"
    
    def retorna_ano_de_lancamento(self):
        return f"O ano de lançamento do {self.modelo} é {self.ano_de_lancamento}"
     {
    def retorna_potencia(self):
        return f"A potencia do {self.modelo} é deself.potencia}"
        
    def retorna_tipo_de_cambio(self):
        return f"O tipo de cambio do {self.modelo} é {self.tipo_de_cambio}"
    
    def retorna_preco_de_lancamento(self):
        return f"O preço de lançamento do {self.modelo} da marca {self.marca} é de {self.preco_lancamento}"

    #Criando as instancias/objetos com os atributos pedidos tbm       
Carro1 = Carros_informações(modelo="Chevrolet", marca="S10", ano_de_lancamento="2000", potencia="1.0", tipo_de_cambio="automatico", preco_lancamento="120,000R$")
Carro2 = Carros_informações(modelo="Fiat Argo", marca= "Fiat", ano_de_lancamento="2002", potencia="1.5", tipo_de_cambio="manual" ,preco_lancamento="110,000R$")
Carro3 = Carros_informações(modelo="Volkswagen" , marca="Polo" , ano_de_lancamento="2010" ,potencia="1.6" ,tipo_de_cambio="Automatico" ,preco_lancamento="155,000R$" ,)

#Chamando o veiculo 1
print("-------Veiculo 1-------")
print(Carro1.retorna_modelo())
print(Carro1.retorna_marca())
print(Carro1.retorna_ano_de_lancamento())
print(Carro1.retorna_potencia())
print(Carro1.retorna_tipo_de_cambio())
print(Carro1.retorna_preco_de_lancamento())

#pra deixar bonitin
print("/" * 125)

#chamando o veiculo 2
print("---------Veiculo 2----------")
print(Carro2.retorna_modelo())
print(Carro2.retorna_marca())
print(Carro2.retorna_ano_de_lancamento())
print(Carro2.retorna_potencia())
print(Carro2.retorna_tipo_de_cambio())
print(Carro2.retorna_preco_de_lancamento())

#mesma coisa(deixar bonitin)
print("/" * 125)

#chamando o veiculo 3
print("----------Veiculo 3------------")
print(Carro3.retorna_modelo())
print(Carro3.retorna_marca())
print(Carro3.retorna_ano_de_lancamento())
print(Carro3.retorna_potencia())
print(Carro3.retorna_tipo_de_cambio())
print(Carro3.retorna_preco_de_lancamento())












#       EXERCICIO 2 
#      VVVVVVVVVVVV

#Classe pai
class Cliente:
    def __init__(self,nome,cpf,endereco):
        self.nome= nome
        self.cpf = cpf
        self.endereco = endereco

#CLasse filha/filho 
class Conta_Corrente(Cliente):
    def __init__(self,nome,cpf,endereco,saldo):

        #para inicializar a classe filha
        super().__init__(nome,cpf,endereco) 
        self._saldo = saldo
        saldo = 0
    
    #Função depositar 
    def depositar(self, valor):
        if valor > 0:
            self._saldo = self._saldo + valor
            print(f"O valor do deposito foi de {valor}R$ e agora seu saldo é de {self._saldo}R$.")
        else:
            print("Valor insuficiente.")

    #Função sacar
    def sacar(self, valor):
        if valor > 0 and valor <= self._saldo:
            self._saldo = self._saldo - valor
            print(f"O valor sacado foi de {valor} seu saldo agora é de {self._saldo}.") 
        else:
            print("Voce não tem todo esse valor.")

    #Função Consutar saldo 
    def consultar_saldo(self):
        return print(f"Seu saldo é de {self._saldo}")

    #Função consultar informações do cliente
    def consultar_info_cliente(self):
        print(f"Nome = {self.nome}")
        print(f"CPF = {self.cpf}")
        print(f"Endereço = {self.endereco}")
        return
    #função alterar informações do cliente
    def alterar_inf_cliente(self,nome, endereco):
        self.nome = nome 
        self.endereco = endereco
     
        

    

#Objeto/Instancia
pessoa1 = Conta_Corrente(nome = "daniel", cpf = "231.212.122-12", endereco= "minas gerais", saldo=1000)


#pessoa1.depositar(1)
#pessoa1.sacar(10001)
#pessoa1.consutar_saldo()
#pessoa1.alterar_inf_cliente("pedro", "minas gerais")
#pessoa1.consultar_info_cliente()











#         EXERCICIO 3
#       VVVVVVVVVVVVVVV

#fun planetas
class Planeta:
    def __init__(self,nome, raio_equatorial, distancia_do_sol, composicao):
        self.nome = nome
        self.raio_equatorial = raio_equatorial
        self.distancia_do_sol = distancia_do_sol
        self.composicao = composicao

    def apresentacao(self):
        print(f"Nome = {self.nome}")
        print(f"Raio equatorial = {self.raio_equatorial}")
        print(f"Distancia do sol = {self.distancia_do_sol}")
    
def calc_distancia_planeta(distancia_do_sol):
    return distancia_do_sol / 150

#objetos/instancias 
planeta1 = Planeta("Terra", 6371, 149.6, "Rochoso")
planeta2 = Planeta("Vênus",6051.8 ,106, "Rochoso") 
planeta3 = Planeta("Júpiter", 69911, 778 , "Gasoso")

planeta1.apresentacao()

#planeta1.calc_distancia_planeta()                   

#chamando 
print(calc_distancia_planeta(planeta3.distancia_do_sol))
print(calc_distancia_planeta(planeta2.distancia_do_sol))
print(calc_distancia_planeta(planeta1.distancia_do_sol))4

#        EXERCICIO
#           SQL
#       VVVVVVVVVVV

#importando sqlite3
import sqlite3

#conectando com o banco 
con = sqlite3.connect("RIO.bd")

#cursor do banco(o que controla o banco)
cursor = con.cursor()

print("Conectado!")

#Crirando dados
cursor.execute("""CREATE TABLE IF NOT EXISTS cliente
              (id INTEGER PRIMARY KEY AUTOINCREMENT,
              nome TEXT NOT NULL,
              idade TEXT NOT NULL, 
              CPF TEXT NOT NULL,
              gmail TEXT NOT NULL,
              endereço TEXT NOT NULL,
              sexo TEXT NOT NULL,
              salario TEXT NOT NULL)""")

print("Tabela Criada!")