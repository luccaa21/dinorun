# Lembrar que:
# - em Computação Gráfica o ponto Y = 0 fica no topo da tela e cresce para baixo, portanto os valores são invertidos
# subir = Y diminui
# descer = Y aumenta

ORDENADAS_CHAO = 300
ABSCISSAS_PERSONAGEM = 50
ALTURA = 50
LARGURA = 30

class Dino:

    # construtor da classe
    def __init__(self, gravidade = 1): # gravidade é um parametro opcional, caso queira testar com valores != 1
        # define a altura do chão
        self.y = ORDENADAS_CHAO
        # define o espaço antes do personagem - ele começa em x, y
        self.x = ABSCISSAS_PERSONAGEM
        # altura e largura definidas
        self.altura = ALTURA
        self.largura = LARGURA
        # define que ele começa no chão
        self.no_chao = True
        self.velocidade_y = 0
        self.gravidade = gravidade

    def pular(self):
        # impede de pular de novo no ar
        if (self.no_chao == True):
            self.no_chao = False
            # implicamos uma velocidade para o pulo
            self.velocidade_y = -15

    def atualizar(self):
        # vamos reduzindo a velocidade com uma "gravidade" (soma porque ela é negativa)
        self.velocidade_y += self.gravidade
        # a cada frame atualizamos a posição - fica um pulo fluido
        # aqui acabamos por estar diminuindo o Y, porque a velocidade é negativa
        self.y += self.velocidade_y
        # precisamos verificar para que não ultrapasse o chão
        if (self.y >= ORDENADAS_CHAO):
            self.y = ORDENADAS_CHAO
            self.velocidade_y = 0
            self.no_chao = True

    # funciona no sistema "canto superior esquerdo e canto inferior direito" do objeto
    # ou seja, x1 = onde começa o objeto, y1 = altura, x2 = largura, y2 = pé do objeto
    def obter_coordenadas(self):
        x1 = self.x
        y1 = self.y - self.altura # calcula a altura do personagem
        x2 = self.x + self.largura # calcula a largura do personagem
        y2 = self.y
        return x1, y1, x2, y2
            
        
