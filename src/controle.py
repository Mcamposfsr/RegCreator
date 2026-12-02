from src.models.pessoa import ModelPessoas
from src.models.dependencias_pessoas import ModelDependenciasPessoas
from src.conexao import Conexao

class Controle:
    def __init__(self,conexao: Conexao):
        self.conexao = conexao
        self.model_pessoas = ModelPessoas(self.conexao)
        self.model_dependencias_pessoas = ModelDependenciasPessoas(self.conexao)

    # VERIFICA AS DEPENDÊNCIAS E GERA O BÁSICO
    def verificar_dependencias(self):
        # ESTADOS
        if not self.model_dependencias_pessoas.select_estados():
            self.model_dependencias_pessoas.insert_estados()


        # CIDADES
        if not self.model_dependencias_pessoas.select_cidades():
            self.model_dependencias_pessoas.insert_cidades()

        # EMPRESA - PARA BANCOS NOVOS
        if not self.model_dependencias_pessoas.select_empresa():
            self.model_dependencias_pessoas.insert_empresa()

        # ROTAS
        if not self.model_dependencias_pessoas.select_rotas():
            self.model_dependencias_pessoas.insert_rotas(True)

        # SITUACOES
        if not self.model_dependencias_pessoas.select_situacoes():
            self.model_dependencias_pessoas.insert_situacoes(True)

        # CONVENIOS
        if not self.model_dependencias_pessoas.select_convenios():
            self.model_dependencias_pessoas.insert_convenios(True)

        # BOLETOS
        if not self.model_dependencias_pessoas.select_boletos():
            self.model_dependencias_pessoas.insert_boletos(True)

        #FIDELIDADE
        if not self.model_dependencias_pessoas.select_fidelidade():
            self.model_dependencias_pessoas.insert_fidelidade(True)

        #SEGMENTOS
        if not self.model_dependencias_pessoas.select_segmentos():
            self.model_dependencias_pessoas.insert_segmentos(True)

        #CLASSES
        if not self.model_dependencias_pessoas.select_classes():
            self.model_dependencias_pessoas.insert_classes(True)

        #VENDEDOR
        if not self.model_dependencias_pessoas.select_funcionarios():
            self.model_dependencias_pessoas.insert_funcionarios(True)

     # GERA NOVAS DEPENDÊNCIAS PARA PESSOAS, A DEPENDER DA QUANTIDADE INFORMADA
    def gerar_dependencias_pessoas(self,quantidade_registros):
        for i in range(quantidade_registros):
            # ROTAS
            self.model_dependencias_pessoas.insert_rotas(False)

            # SITUACOES
            self.model_dependencias_pessoas.insert_situacoes(False)

            # CONVENIOS
            self.model_dependencias_pessoas.insert_convenios(False)

            # BOLETOS
            self.model_dependencias_pessoas.insert_boletos(False)

            #FIDELIDADE
            self.model_dependencias_pessoas.insert_fidelidade(False)

            #SEGMENTOS
            self.model_dependencias_pessoas.insert_segmentos(False)

            #CLASSES
            self.model_dependencias_pessoas.insert_classes(False)

            #VENDEDOR
            self.model_dependencias_pessoas.insert_funcionarios(False)

        
    def gerar_pessoas(self,tipo_pessoa,eh_cliente,quantidade_contatos,quantidade_registros):

        #Execucao da geração de registros
        def gerar_registros():

            #Verificar dependências
            self.verificar_dependencias()

            for i in range(quantidade_registros):
            #Geração do registro PK
                #Pessoa
                id_pessoa = self.model_pessoas.insert_pes(tipo_pessoa)
                
                #PF/PJ
                if tipo_pessoa == "F": 
                    self.model_pessoas.insert_pf(id_pessoa)
                elif tipo_pessoa == "J": 
                    self.model_pessoas.insert_pj(id_pessoa)

                #Cliente
                if eh_cliente:
                    self.model_pessoas.insert_cliente(id_pessoa)
                    self.model_pessoas.insert_comp_cliente(id_pessoa)

                #Contatos
                for j in range(quantidade_contatos):
                    self.model_pessoas.insert_contatos(id_pessoa)

        self.conexao.em_transacao(gerar_registros)

   
    


    def fechar_conexao(self):
        self.conexao.finalizar_conexao()
