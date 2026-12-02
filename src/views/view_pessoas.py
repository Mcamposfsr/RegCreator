from src.utilitarios import input_validado
from src.controle import Controle
class View_pessoas:
    # Contructor
    def __init__(self,controle: Controle):
        self.controle = controle

    # ***** Preset: *****  
    #Verifica PF/PJ
    def receber_info_pessoa(self):
        tipo_pessoa = input("Qual o tipo da pessoa dos registros? (PF/PJ):\n").strip().upper()
        if tipo_pessoa not in ["PF","PJ"]:
            raise Exception("Valor inválido, digite PF ou PJ")
        elif tipo_pessoa == "PF":
            return "F"
        elif tipo_pessoa == "PJ":
            return "J"

    #Verificar se é cliente
    def receber_info_cliente(self):
        eh_cliente = input("Pessoas devem ser clientes? (S/N):\n").strip().upper()
        if eh_cliente not in ["S","N"]:
            raise Exception("Valor inválido, digite S ou N")
        elif eh_cliente == "S":
            return True
        elif eh_cliente == "N":
            return False

    #Verificar quantidade de contatos
    def receber_quantidade_contatos(self):
        try:
            quantidade_contatos =  int(input("Quantos contatos cada registro deve ter?\n"))
        except: 
            raise Exception("Digite um valor válido!")
        if quantidade_contatos < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        
        return quantidade_contatos

        
    
    #Receber quantidade de registros
    def receber_numero_registros(self):
        quantidade_registros = int((input("Qual a quantidade de registros você deseja gerar?\n")))
        if quantidade_registros <= 0:
            raise ValueError("Informe uma quantidade maior que zero.")
        return quantidade_registros 

    #Verificar nova execução
    def receber_finalizacao(self):
        finalizacao = input("Deseja continuar? (S/N):\n").strip().upper()
        if finalizacao not in ["S","N"]:
            raise Exception("Valor inválido, digite S ou N")
        #Continuar programa
        elif finalizacao == "S":
            return True
        #Finalizar programa
        elif finalizacao == "N":
            return False
     
    #FLUXO PESSOAS
    def open_pessoas(self):        
        # ***** Execucao: ******
        continuar = True;
        while continuar:
            #UI
            print("###### CONFIGURANDO A GERAÇÃO PESSOAS #####");
        
            #Verificar tipo pessoa
            tipo_pessoa = input_validado(self.receber_info_pessoa,'')
        
            #Verificar se é cliente
            info_cliente = False
            if tipo_pessoa == "F":
                info_cliente = input_validado(self.receber_info_cliente,'') 
        
            #Verificar quantidade de contatos por pessoa
            quantidade_contatos = input_validado(self.receber_quantidade_contatos,'')
                
            #Verificar quantidade registros
            quantidade_registros = input_validado(self.receber_numero_registros,'Informe um valor válido!') 

            print('Gerando registros.....');

            #Execucao:
            try:
        
                self.controle.gerar_pessoas(tipo_pessoa,info_cliente,quantidade_contatos,quantidade_registros)
                print('Registros gerados com sucesso!')
            except Exception as E:
                print(f"Falha na criação dos registros. Error:\n {E}")

            #Verificar repeticao do fluxo
            continuar = input_validado(self.receber_finalizacao,'')