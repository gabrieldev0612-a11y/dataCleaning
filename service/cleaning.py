import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    
    # 1. Remover duplicatas
    df = df.drop_duplicates()

    # 2. Remover linhas totalmente vazias
    df = df.dropna(how="all")

    # 3. Padronizar nomes das colunas
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # 4. Remover espaços em branco (FORMA CORRETA)
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # 5. Preencher valores nulos
    df = df.fillna("N/A")

    return df