import pandas as pd
from pathlib import Path


def load_and_clean(raw):

    # Criar cópia dos dados originais
    df = raw.copy()

    # Converter datas
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    # Converter valores para números
    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    # Padronizar status
    df["status"] = (
        df["status"]
        .astype(str)
        .str.lower()
        .str.strip()
    )

    df["status"] = df["status"].replace({
        "completed": "concluido",
        "cancelled": "cancelado",
        "canceled": "cancelado",
        "pending": "pendente"
    })

    # Remover pedidos duplicados
    df = df.drop_duplicates(
        subset=["order_id"]
    )

    # Remover registros sem data ou valor
    df = df.dropna(
        subset=["date", "amount"]
    )

    # Preencher informações ausentes
    df["category"] = df["category"].fillna(
        "Sem categoria"
    )

    df["customer_id"] = df["customer_id"].fillna(
        "Não informado"
    )

    # Criar coluna de receita
    df["revenue"] = df["amount"].where(
        df["status"] == "concluido",
        0
    )

    # Garantir que a pasta data exista
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    # Salvar arquivo tratado
    clean_path = data_dir / "sales_clean.csv"

    df.to_csv(
        clean_path,
        sep=";",
        decimal=",",
        index=False
    )

    # Ler novamente o arquivo tratado
    df = pd.read_csv(
        clean_path,
        sep=";",
        decimal=",",
        parse_dates=["date"]
    )

    return df


def calculate_metrics(df):

    # Considerar apenas pedidos concluídos
    completed = df[df["status"] == "concluido"]

    # Calcular indicadores
    revenue = completed["revenue"].sum()

    orders = completed["order_id"].nunique()

    customers = completed["customer_id"].nunique()

    total_orders = df["order_id"].nunique()

    cancelled = df[
        df["status"] == "cancelado"
    ]["order_id"].nunique()

    return {
        "revenue": float(revenue),

        "orders": int(orders),

        "average_ticket": (
            float(revenue / orders) if orders else 0
        ),

        "unique_customers": int(customers),

        "cancellation_rate": (
            float(cancelled / total_orders)
            if total_orders else 0
        ),

        "revenue_per_customer": (
            float(revenue / customers)
            if customers else 0
        )
    }