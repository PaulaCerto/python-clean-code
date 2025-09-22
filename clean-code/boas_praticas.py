
#Exemplo: nomes significativos (escolher nomes que representem o propósito)
def calcular_imposto(salario: float) -> float: return salario * 0.15

#Exemplo: funções pequenas (fazer uma função fazer apenas uma coisa)
def calcular_imposto(salario: float) -> float:
    if salario < 1000:
        return salario * 0.15
    else:
        return salario * 0.20

#Exemplo: eliminar duplicação (evitar repetição de código)
def calcular_imposto(valor: float) -> float: return valor * 0.15
imposto_sal = calcular_imposto(salario)
imposto_bonus = calcular_imposto(bonus)

#Exemplo: comentários (explicar o porquê)

#Exemplo: tratamento de erros com intenção (evitar erros silenciosos)
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Erro: divisão por zero")
    logger.warning("Divisão por zero detectada", motivo="Usuário digitou zero")

#Exemplo: responsabilidade única (evitar funções que fazem mais de uma coisa)
def calcular_imposto(salario: float) -> float: return salario * 0.15
def enviar_email(imposto: float): print(f"Enviando email com imposto: {imposto}")
def processar_salario(salario: float):
    imposto = calcular_imposto(salario)
    enviar_email(imposto)

#Exemplo: OCP (Open/Closed Principle) - aberto para extensão, fechado para modificação
class CalculadoraImposto:
    def calcular(self, salario: float) -> float: return salario * 0.15
class CalculadoraImpostoCLT(CalculadoraImposto):
    def calcular(self, salario: float) -> float: return salario * 0.20

#Exemplo: LSP (Liskov Substitution Principle) - substituir objetos base por objetos derivados sem quebrar o código
class Animal:
    def mover(self): print("Movendo-se")
class Passaro(Animal):
    def mover(self): print("Voando")

#Exemplo: ISP (Interface Segregation Principle) - interfaces específicas para clientes
class Trabalhador:
    def trabalhar(self): print("Trabalhando")
class Comedor:
    def comer(self): print("Comendo")

#Exemplo: DIP (Dependency Inversion Principle) - depender de abstrações, não de implementações concretas
class BancoDados:
    def salvar(self, dados): print(f"Salvando dados: {dados}")
class Servico:
    def __init__(self, banco_dados: BancoDados):
        self.banco_dados = banco_dados
    def processar(self, dados): self.banco_dados.salvar(dados)

#Exemplo: complexidade ciclomática (CC) - número de caminhos independentes no código)
def calcular_media(notas):
    soma = 0
    for nota in notas:
        soma += nota
    media = soma / len(notas)
    return media


#Exemplo: complexidade cognitiva (CC) - dificuldade de entender o código)
def calcular_desconto(preco, desconto):
    if desconto > 0:
        if desconto <= 100:
            preco_final = preco - (preco * desconto / 100)
            return preco_final
        else:
            return "Desconto inválido"
    else:
        return "Desconto inválido"


