"""Chargement typé des fichiers Olist.

Le typage est fait dès la lecture (dtype + parse_dates) : aucune conversion
n'est laissée pour plus tard, et les types sont décrits au même endroit.
"""
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
DOSSIER_BRUT = RACINE / "data" / "raw"
DOSSIER_REFERENCE = RACINE / "data" / "reference"
DOSSIER_TRAITE = RACINE / "data" / "processed"
DOSSIER_FIGURES = RACINE / "figures"

# Pour chaque table : fichier, types des colonnes, colonnes de dates.
SCHEMAS = {
    "orders": {
        "fichier": "olist_orders_dataset.csv",
        "types": {
            "order_id": "string",
            "customer_id": "string",
            "order_status": "category",
        },
        "dates": [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
        ],
    },
    "items": {
        "fichier": "olist_order_items_dataset.csv",
        "types": {
            "order_id": "string",
            "order_item_id": "int16",
            "product_id": "string",
            "seller_id": "string",
            "price": "float64",
            "freight_value": "float64",
        },
        "dates": ["shipping_limit_date"],
    },
    "payments": {
        "fichier": "olist_order_payments_dataset.csv",
        "types": {
            "order_id": "string",
            "payment_sequential": "int16",
            "payment_type": "category",
            "payment_installments": "int16",
            "payment_value": "float64",
        },
        "dates": [],
    },
    "reviews": {
        "fichier": "olist_order_reviews_dataset.csv",
        "types": {
            "review_id": "string",
            "order_id": "string",
            "review_score": "int8",
            "review_comment_title": "string",
            "review_comment_message": "string",
        },
        "dates": ["review_creation_date", "review_answer_timestamp"],
    },
    "products": {
        "fichier": "olist_products_dataset.csv",
        "types": {
            "product_id": "string",
            "product_category_name": "string",
            "product_name_lenght": "float64",
            "product_description_lenght": "float64",
            "product_photos_qty": "float64",
            "product_weight_g": "float64",
            "product_length_cm": "float64",
            "product_height_cm": "float64",
            "product_width_cm": "float64",
        },
        "dates": [],
    },
    "customers": {
        "fichier": "olist_customers_dataset.csv",
        "types": {
            "customer_id": "string",
            "customer_unique_id": "string",
            # Code postal lu en texte : c'est un identifiant, pas un nombre.
            "customer_zip_code_prefix": "string",
            "customer_city": "string",
            "customer_state": "category",
        },
        "dates": [],
    },
    "sellers": {
        "fichier": "olist_sellers_dataset.csv",
        "types": {
            "seller_id": "string",
            "seller_zip_code_prefix": "string",
            "seller_city": "string",
            "seller_state": "category",
        },
        "dates": [],
    },
}

NOMS_TABLES = list(SCHEMAS)


def charger_table(nom: str) -> pd.DataFrame:
    """Lit un fichier brut Olist avec ses types et ses dates."""
    schema = SCHEMAS[nom]
    return pd.read_csv(
        DOSSIER_BRUT / schema["fichier"],
        dtype=schema["types"],
        parse_dates=schema["dates"],
        date_format="%Y-%m-%d %H:%M:%S",
    )


def charger_traduction() -> pd.DataFrame:
    """Table (construite pour ce projet) catégorie portugaise -> anglaise."""
    return pd.read_csv(
        DOSSIER_REFERENCE / "product_category_name_translation.csv",
        dtype="string",
    )


def charger_traite(nom: str) -> pd.DataFrame:
    """Lit une table nettoyée produite par le notebook 02 (ou 04)."""
    return pd.read_parquet(DOSSIER_TRAITE / f"{nom}.parquet")
