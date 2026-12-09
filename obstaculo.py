ORDENADAS_CHAO = 300
ABSCISSAS_TAMANHO_TELA = 600
ALTURA = 25
LARGURA = 15
VELOCIDADE_MOVIMENTO = 8 # pixels por frame

class Obstaculo:
    def __init__(self):
        self.x = ABSCISSAS_TAMANHO_TELA
        self.y = ORDENADAS_CHAO
        self.largura = LARGURA
        self.altura = ALTURA
        self.velocidade = VELOCIDADE_MOVIMENTO

    def atualizar(self):
        self.x -= self.velocidade
        

    def obter_coordenadas(self):
        x1 = self.x
        y1 = self.y - self.altura
        x2 = self.x + self.largura
        y2 = self.y
        return x1, y1, x2, y2

    def saiu_da_tela(self):
        x2 = self.x + self.largura
        if (x2 <= 0):
            return True
        else:
            return False