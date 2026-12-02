from src.utilitarios import input_validado
from src.config import ConfigIni
from src.conexao import Conexao
from src.controle import Controle
from src.views.view_pessoas import View_pessoas
from src.views.view_config import View_config
from src.views.view_dependencias import View_dependencias

# ------------------------------------------------------------------- PROGRAMA -------------------------------------------------------------------
class Main():
    conexao:Conexao  = None
    controle:Controle  = None
    view_pessoas: View_pessoas = None
    view_config: View_config = None

    # INICIALIZAÇÃO DA APLICAÇÃO
    def initialize(self):
        #Inicializando componentes
        self.conexao = Conexao()
        self.controle = Controle(self.conexao)
        self.view_dependencias = View_dependencias(self.controle)
        self.view_pessoas = View_pessoas(self.controle)
        self.view_config = View_config(self.controle,self.conexao)
        

    #ENTRADA DA APLICAÇÃO
    def run_main(self):
        try:
            print(" ------------ Bem vindo ------------ ")
            self.initialize()
            self.view_config.open_config()
            self.view_dependencias.open_dependencias()
            self.view_pessoas.open_pessoas()
            
        finally:
            if self.controle is not None:
                self.controle.fechar_conexao()



# ------------------------------------------------------------------- CHAMDA -------------------------------------------------------------------
programa = Main()
#Entrada da aplicação
programa.run_main()







    

