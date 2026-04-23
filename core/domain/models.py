from dataclasses import dataclass

@dataclass
class Product:
    title: str
    url: str
    price_text: str
    category: str
    image_url: str = ""
    reference_hash: str = "" # Hash único para rastreio entre CSV e Resultados

@dataclass
class PriceVariant:
    base_model: str
    price_value: float
    original_title: str
    url: str
    image_url: str = ""
    reference_hash: str = "" # Refere-se ao item específico monitorado no CSV
