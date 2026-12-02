import random

class RandomData:
    #Dados
    POVOADOS = [
    "Lagoa Nova",
    "Sao Bento",
    "Barreiro",
    "Lagoa do Mato",
    "Umbuzeiro",
    "Baixa Grande",
    "Riacho Seco",
    "Morrinhos",
    "Boa Vista",
    "Lagoa das Pedras"
    ]
    @staticmethod
    def buscar_povoado():
        return random.choice(RandomData.POVOADOS)

    PONTOS_REFERENCIA = [
    "Proximo a praca",
    "Ao lado da igreja",
    "Em frente a escola",
    "Proximo ao mercado",
    "Atras do posto de saude",
    "Proximo ao campo",
    "Ao lado da farmacia",
    "Em frente a quadra",
    "Proximo a entrada",
    "Ao lado do colegio"
    ]
    #Buscas
    @staticmethod
    def buscar_ponto_ref():
        return random.choice(RandomData.PONTOS_REFERENCIA)

    SITUACOES = [
    'PENDENTE',
    'ATIVO',
    'INATIVO',
    'CANCELADO',
    'BLOQUEADO',
    'EM ANALISE',
    'APROVADO',
    'REPROVADO',
    'FINALIZADO'
    ]
    @staticmethod
    def buscar_situacao():
        return random.choice(RandomData.SITUACOES) + '-' + str(random.randint(1, 100))

    
    CONVENIOS = [
    'UNIMED',
    'AMIL',
    'BRADESCO SAUDE',
    'SULAMERICA',
    'NOTREDAME',
    'HAPVIDA',
    'PARTICULAR',
    'SERVIDOR PUBLICO',
    'PLANO EMPRESARIAL'
    ]
    @staticmethod
    def buscar_convenio():
        return random.choice(RandomData.CONVENIOS) + '-' + str(random.randint(1, 100))
    
    BOLETOS = [
    'PENDENTE',
    'PAGO',
    'VENCIDO',
    'CANCELADO',
    'EM ABERTO',
    'EM PROCESSAMENTO',
    'BAIXADO',
    'PROTESTADO',
    'PARCIALMENTE PAGO'
    ]
    @staticmethod
    def buscar_boleto():
        return random.choice(RandomData.BOLETOS) + '-' + str(random.randint(1, 100))

    FIDELIDADE = [
    'BRONZE',
    'PRATA',
    'OURO',
    'DIAMANTE',
    'PREMIUM',
    'CLIENTE VIP',
    'CLIENTE FREQUENTE',
    'CLIENTE ESPECIAL'
    ]
    @staticmethod
    def buscar_fidelidade():
        return random.choice(RandomData.FIDELIDADE) + '-' + str(random.randint(1, 100))
    
    SEGMENTOS = [
        'VAREJO',
        'ATACADO',
        'INDUSTRIA',
        'COMERCIO',
        'SERVICOS',
        'ALIMENTICIO',
        'AUTOMOTIVO',
        'AGROPECUARIO',
        'TECNOLOGIA',
        'CONSTRUCAO CIVIL'
    ]
    @staticmethod
    def buscar_segmento():
        return random.choice(RandomData.SEGMENTOS) + '-' + str(random.randint(1, 100))
    
    CLASSES = [
        'A',
        'B',
        'C',
        'D',
        'E',
        'PREFERENCIAL',
        'VIP',
        'ESPECIAL',
        'PADRAO',
        'PREMIUM'
    ]
    @staticmethod
    def buscar_classe():
        return random.choice(RandomData.CLASSES) + '-' + str(random.randint(1, 100))