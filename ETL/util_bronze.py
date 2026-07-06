from pathlib import Path
import pandas as pd
from pandas.core.interchange.dataframe_protocol import DataFrame


def leitura_dados(pasta_raiz: str, modelo: str, print_flag=False) -> list[Path]:
    """Recebe o caminho da pasta raiz e retorna uma lista com os caminhos de todos os arquivos"""
    try:
        caminho_pasta_raiz: Path = Path(pasta_raiz) / modelo
        lista_arquivos: list[Path] = []
        for arquivo in caminho_pasta_raiz.rglob(f"microdados*.txt"):
            lista_arquivos.append(arquivo)
        print("\nLeitura_dados\n", lista_arquivos, "\n") if print_flag else None
        return lista_arquivos
    except Exception as erro:
        raise erro

def gerador_hash(list_caminho: list[Path], print_flag=False) -> list[tuple[str, int, Path]]:
    """Gera um hash para cada arquivo e retorna no formato de dicionário nome:hash"""
    try:
        list_hash = []
        for arquivo in list_caminho:
            conteudo = arquivo.read_bytes()
            hash_arq: int = hash(conteudo)
            nome_arq: str = arquivo.name
            infos_arq: tuple[str, int, Path] = (nome_arq, hash_arq, arquivo)
            list_hash.append(infos_arq)
        print("\ngerador_hash\n", list_hash, "\n") if print_flag else None
        return list_hash
    except Exception as erro:
        raise erro

def existe_duplicatas(hash_list: list[tuple[str, int, Path]], print_flag=False) -> list[tuple[str, Path] | bool]:
    try:
        hash_map = {}
        for nome, arquivo_hash, caminho in hash_list:
            if arquivo_hash not in hash_map:
                hash_map[arquivo_hash] = []
            hash_map[arquivo_hash].append((nome, caminho))
        list_duplicados: list[tuple[str, Path]] = []
        for arquivos in hash_map.values():
            if len(arquivos) > 1:
                list_duplicados.extend(arquivos[1:]) # arquivos[1:] ignora o original e pega apenas as cópias
        if len(list_duplicados) > 0:
            print("\nexiste_duplicatas\n", list_duplicados, "\n") if print_flag else None
            return list_duplicados
        else:
            return False
    except Exception as erro:
        raise erro

def convercao_para_dataf(list_caminhos: list[Path], print_flag=False) -> dict[str, DataFrame]:
    try:
        dic_dataf = {}
        for caminho in list_caminhos:
            dic_dataf[caminho.name] = (pd.read_csv(caminho, sep=";"))
        print("\nconvercao_para_dataf\n", dic_dataf, "\n") if print_flag else None
        return dic_dataf
    except Exception as erro:
        raise erro



def show_df(dataf: pd.DataFrame):
    dataf.describe()

    print(f"{dataf.head()}\n"
          f"{20 * "-"}\n"
          f"{dataf.info()}\n"
          f"{20 * "-"}\n"
          f"{dataf.describe()}")


if __name__=="__main__":
    lista = leitura_dados(
        r"G:\Meu Drive\01_Faculdade\03_Projeto tecnologico\Biblioteca de dados Enade",
        "Modelo_teste", True
    )

    dataf = pd.read_csv(lista[0], sep=";")

    list = gerador_hash(lista, True)

    existe_duplicatas(list, True)