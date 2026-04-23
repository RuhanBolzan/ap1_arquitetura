import os
import sys

# Garante que o projeto consegue importar os pacotes da raiz
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from plugins.scrapper_amazon.playwright_adapter import PlaywrightProductAdapter
from core.application.use_cases import FindCheapestVariantsUseCase
from plugins.storage_sqlite.sqlite_adapter import SQLiteStorageAdapter

def main():
    print("Iniciando Scrapper Antigravity (Playwright Engine)...")
    
    # Injeção de Dependências
    # Utilizamos o novo PlaywrightProductAdapter que lê do CSV
    repo_adapter = PlaywrightProductAdapter(csv_path="products_to_monitor.csv")
    storage_adapter = SQLiteStorageAdapter()
    
    use_case = FindCheapestVariantsUseCase(repository=repo_adapter)
    
    # Execução do processo de busca smart
    found_products = use_case.execute()
    
    if not found_products:
        print("X Nenhum produto encontrado na busca smart.")
        return

    # Salvamento no Histórico
    try:
        storage_adapter.save_cheapest_offers(found_products)
        print("Snapshot salvo com sucesso no banco de dados!")
    except Exception as e:
        print(f"Erro ao salvar histórico: {e}")

    print("\n" + "="*50)
    print("RESULTADOS DA BUSCA SMART")
    print("="*50)
    
    for variant, item in found_products.items():
        print(f"Produto: {variant}")
        print(f"Preco Smart: R$ {item.price_value:.2f}")
        print(f"Link: {item.url[:60]}...")
        print(f"Hash: {item.reference_hash}")
        print("-" * 50)

if __name__ == "__main__":
    main()
