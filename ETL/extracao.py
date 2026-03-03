from pathlib import Path
import pandas as pd


def leitura_dados(pasta_raiz: str, arquivo_selecionado: str) -> list[Path]:
    caminho_pasta_raiz: Path = Path(pasta_raiz)
    lista_arquivos: list[Path] = []
    for arquivo in caminho_pasta_raiz.rglob(f"microdados*{arquivo_selecionado}*"):
        lista_arquivos.append(arquivo)
    return lista_arquivos


if __name__=="__main__":
    lista = leitura_dados(
        r"C:\Users\CintraMan\Downloads\Biblioteca de dados Enade",
        "arq1.txt"
    )

    dataf = pd.read_csv(lista[0], sep=";")
    dataf.describe()

    print(f"{dataf.head()}\n"
          f"{20 * "-"}\n"
          f"{dataf.info()}\n"
          f"{20 * "-"}\n"
          f"{dataf.describe()}")