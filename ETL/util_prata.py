import pandas as pd
from pandas import DataFrame


def filtrar_colunas(data_frame: DataFrame, colunas: list[str], manter: bool = True) -> DataFrame:
    """ Filtra colunas de um DataFrame. """
    try:
        if manter:
            return data_frame[colunas]
        else:
            return data_frame.drop(columns=colunas)
    except Exception as erro:
        raise erro



def tipar_colunas(data_frame: DataFrame, tipos: dict[str, str]) -> DataFrame:
    """ Converte os tipos de dados de colunas de um DataFrame. """
    try:
        return data_frame.astype(tipos)
    except Exception as erro:
        raise erro


def renomear_colunas(data_frame: DataFrame, nomes: dict[str, str]) -> DataFrame:
    """ Renomeia colunas de um DataFrame. """
    try:
        return data_frame.rename(columns=nomes)
    except Exception as erro:
        raise erro


if __name__ == '__main__':
    dataf = pd.read_csv(
        r"G:\Meu Drive\01_Faculdade\03_Projeto tecnologico\Biblioteca de dados Enade\microdados_Enade_2005_LGPD\2.DADOS\microdados2005_arq1.txt",
        sep=";",
        encoding="latin1"
    )
    #novos_nomes = {"NU_ANO":"ano"}
    #dataf_renomeado = renomear_colunas(dataf, novos_nomes)

    tipagem = {"NU_ANO": "str", "CO_CATEGAD": "str"}
    dataf_tipado = tipar_colunas(dataf, tipagem)

    print(dataf_tipado.info())