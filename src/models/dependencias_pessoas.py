from ..conexao import Conexao
from src.utilitarios import para_ascii
from faker import Faker
from ..random_data import RandomData

faker = Faker("pt_BR")

class ModelDependenciasPessoas:
    def __init__(self,conexao):
        self.conexao:Conexao = conexao

    #ESTADOS
    def select_estados(self):
        
        sql = "SELECT * FROM ESTADOS WHERE EST_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_estados(self):  
        sql = "INSERT INTO ESTADOS(EST_CODIGO,EST_SIGLA,EST_IBGE,EST_NOME) VALUES (1,'MY',0,'DUMMY');"
        self.conexao.executar_query_consulta(sql)

    # CIDADES
    def select_cidades(self):
        sql = "SELECT * FROM CIDADES WHERE CID_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_cidades(self):
        sql = "INSERT INTO CIDADES(CID_CODIGO, EST_CODIGO, CID_NOME) VALUES (1, 1, 'DUMMY');"
        self.conexao.executar_query_consulta(sql)

    #EMPRESA
    def select_empresa(self):
        sql = "SELECT * FROM EMPRESAS WHERE EMP_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_empresa(self):
        sql = "INSERT INTO EMPRESAS(EMP_CODIGO,EMP_RAZAO_SOCIAL,EMP_FANTASIA,EMP_CNPJ,CID_CODIGO,EMP_CRT) VALUES (1,'DUMMY','DUMMY','46.638.393/0001-64',1,'S');"
        self.conexao.executar_query_consulta(sql)


    # ROTAS
    def select_rotas(self):
        sql = "SELECT * FROM ROTAS WHERE ROT_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_rotas(self,isDummy):
        if isDummy:
            sql = "INSERT INTO ROTAS(ROT_CODIGO, ROT_DESCRICAO, ROT_ATIVO) VALUES (1, 'DUMMY', 'S');"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO ROTAS(ROT_DESCRICAO, ROT_ATIVO) VALUES (?, ?);"
            valores = (para_ascii(faker.city())[:30],'S')
            self.conexao.executar_query_consulta(sql,valores)

    # SITUACOES
    def select_situacoes(self):
        sql = "SELECT * FROM SITUACOES WHERE SIT_CODIGO = 1;" 
        return self.conexao.executar_query_consulta(sql)
    def insert_situacoes(self,isDummy):
        if isDummy:
            sql = "INSERT INTO SITUACOES(SIT_CODIGO, SIT_DESCRICAO, SIT_PERMITE_VENDA) VALUES (1, 'DUMMY', 'S');"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO SITUACOES(SIT_DESCRICAO, SIT_PERMITE_VENDA) VALUES (?, ?);"
            valores = (RandomData.buscar_situacao(),'S')
            self.conexao.executar_query_consulta(sql,valores)

    # CONVENIOS
    def select_convenios(self):
        sql = "SELECT * FROM CONVENIOS WHERE CNV_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_convenios(self,isDummy):
        if isDummy:
            sql = "INSERT INTO CONVENIOS(CNV_CODIGO, CNV_DESCRICAO) VALUES (1, 'DUMMY');"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO CONVENIOS (CNV_DESCRICAO) VALUES (?);"
            valores = (RandomData.buscar_convenio(),)
            self.conexao.executar_query_consulta(sql,valores)

    # BOLETOS
    def select_boletos(self):
        sql = "SELECT * FROM BOLETOS WHERE BOL_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_boletos(self,isDummy):
        if isDummy:
            sql = "INSERT INTO BOLETOS(BOL_CODIGO, BOL_DESCRICAO) VALUES (1, 'DUMMY');"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO BOLETOS(BOL_DESCRICAO) VALUES (?);"
            valores = (RandomData.buscar_boleto(),)
            self.conexao.executar_query_consulta(sql,valores)

    # FIDELIDADE
    def select_fidelidade(self):
        sql = "SELECT * FROM FIDELIDADE WHERE FID_CODIGO = 1;"
        return self.conexao.executar_query_consulta(sql)
    def insert_fidelidade(self,isDummy):
        if isDummy:
            sql = "INSERT INTO FIDELIDADE(FID_CODIGO,FID_NOME_PROGRAMA) VALUES (1,'DUMMY')"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO FIDELIDADE(FID_NOME_PROGRAMA) VALUES (?);"
            valores = (RandomData.buscar_fidelidade(),)
            self.conexao.executar_query_consulta(sql,valores)

    # SEGMENTO
    def select_segmentos(self):
            sql = "SELECT * FROM SEGMENTOS WHERE SEG_CODIGO = 1;"
            return self.conexao.executar_query_consulta(sql)
    def insert_segmentos(self,isDummy):
        if isDummy:
            sql = "INSERT INTO SEGMENTOS(SEG_CODIGO,SEG_DESCRICAO) VALUES (1,'DUMMY')"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO SEGMENTOS(SEG_DESCRICAO) VALUES (?);"
            valores = (RandomData.buscar_segmento(),)
            self.conexao.executar_query_consulta(sql,valores) 

    # CLASSES
    def select_classes(self):
            sql = "SELECT * FROM CLASSES WHERE CLA_CODIGO = 1;"
            return self.conexao.executar_query_consulta(sql)
    def insert_classes(self,isDummy):
        if isDummy:
            sql = "INSERT INTO CLASSES(CLA_CODIGO,CLA_DESCRICAO) VALUES (1,'DUMMY')"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO CLASSES(CLA_DESCRICAO) VALUES (?);"
            valores = (RandomData.buscar_classe(),)
            self.conexao.executar_query_consulta(sql,valores)

    # VENDEDOR
    def select_funcionarios(self):
            sql = "SELECT * FROM FUNCIONARIOS WHERE FUN_CODIGO = 1;"
            return self.conexao.executar_query_consulta(sql)
    def insert_funcionarios(self,isDummy):
        if isDummy:
            sql = "INSERT INTO FUNCIONARIOS(FUN_CODIGO,FUN_NOME) VALUES (1,'DUMMY')"
            self.conexao.executar_query_consulta(sql)
        else:
            sql = "INSERT INTO FUNCIONARIOS(FUN_NOME) VALUES (?);"
            valores = (para_ascii(faker.name())[:60],)
            self.conexao.executar_query_consulta(sql,valores)

    