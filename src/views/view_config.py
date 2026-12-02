from src.config import ConfigIni
from src.controle import Controle
from src.conexao import Conexao

class  View_config:
    def __init__(self,controle: Controle,conexao: Conexao):
        self.controle = controle
        self.conexao = conexao 

    # FLUXO CONFIGURAÇÃO
    def open_config(self):
        #Configurar conexao
        if not ConfigIni.verificar_ini():
            estado_config_inicial = False
            while not estado_config_inicial:
                fb_dll = (input("Caminho da dll fbclient x64:\n")).strip()
                db_path = (input("caminho do banco: \n")).strip()
                db_user = (input("User: \n")).strip()
                db_pass = (input("Passworld: \n")).strip()

                estado_config_inicial,error = self.conexao.testar_conexao(fb_dll,db_path,db_user,db_pass)
                if not estado_config_inicial:
                    print(f"Falha ao acessar o banco, verifique as credênciais utilizadas! Error:\n {error}")
                else:
                    ConfigIni.gerar_ini(fb_dll,db_path,db_user,db_pass)

        #Iniciar conexao
        estado_conexao = False
        while not estado_conexao:
            estado_conexao,error = self.conexao.iniciar_conexao()
            if not estado_conexao:
                print(f"Ocorreu uma falha ao tentar se conectar com o banco. \n Error: {error} \n Oque deseja fazer?")
                print("[1] - Tentar novamente")
                print("[2] - Configurar conexao novamente")
                estado_input = False;
                while not estado_input:
                    opcao = input("\n")
                    if opcao not in ["1","2"]:
                        print("Opção inválida, selecione uma das opções informadas")
                    else:
                        estado_input = True;
                if opcao == "1":
                    continue
                elif opcao == "2":
                    ConfigIni.deletar_ini()
                    return self.open_config()