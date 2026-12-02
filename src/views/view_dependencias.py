from src.utilitarios import input_validado
from src.controle import Controle

class View_dependencias:
    # Contructor
    def __init__(self,controle: Controle):
        self.controle = controle

    # ***** Preset: *****  
    #Verificar geração das dependências
    def receber_gerar_dependencias(self):
        gerar = input("Gerar dependências pessoas? (S/N):\n").strip().upper()
        if gerar not in ["S","N"]:
            raise Exception("Valor inválido, digite S ou N")
        elif gerar == "S":
            return True
        elif gerar == "N":
            return False

    #Verificar quantidade de registros em dependências
    def receber_quantidade_registros_dependencias(self):
        try:
            quantidade_dependencias =  int(input("Quantos registros cada dependencia deve ter?\n"))
        except: 
            raise Exception("Digite um valor válido!")
        if quantidade_dependencias < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        
        return quantidade_dependencias

     
    #FLUXO PESSOAS
    def open_dependencias(self):        
        # ***** Execucao: ******

        print("###### CONFIGURANDO A GERAÇÃO DEPENDÊNCIAS PESSOAS #####");

        info_geracao =  input_validado(self.receber_gerar_dependencias,'')
        if not info_geracao:
            return
        
        info_quantidade = input_validado(self.receber_quantidade_registros_dependencias,'')
    
        print('Gerando registros.....');
        #Execucao:
        try:
            self.controle.gerar_dependencias_pessoas(info_quantidade)
            print('Registros gerados com sucesso!')
        except Exception as E:
            print(f"Falha na criação dos registros. Error:\n {E}")