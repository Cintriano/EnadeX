from util_bronze import leitura_dados, gerador_hash, existe_duplicatas, convercao_para_dataf
import pandas as pd

def pro_bronze():
    lista = leitura_dados(
        r"G:\Meu Drive\01_Faculdade\03_Projeto tecnologico\Biblioteca de dados Enade",
        "Modelo_teste", True
    )

    dataf = pd.read_csv(lista[0], sep=";")

    list_hash = gerador_hash(lista, True)

    #existe_duplicatas(list, True)

    convercao_para_dataf(lista, True)

    # verifica estrutura interna
    # concatenação (apenas no nivel de pasta mais baixo)
    pass

if __name__=="__main__":
    pro_bronze()