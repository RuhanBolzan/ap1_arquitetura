import pandas as pd
from playwright.sync_api import sync_playwright
from core.domain.ports import ProductRepositoryPort
from core.domain.models import Product
import os
import time
import hashlib
from typing import List

class PlaywrightProductAdapter(ProductRepositoryPort):
    def __init__(self, csv_path: str = "products_to_monitor.csv"):
        self.csv_path = csv_path
        self.base_url = "https://www.amazon.com.br"
        
    def _get_hash(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()[:8]

    def get_all_products(self) -> List[Product]:
        if not os.path.exists(self.csv_path):
            print(f"Erro: Arquivo CSV não encontrado em {self.csv_path}")
            return []

        df = pd.read_csv(self.csv_path)
        products_found = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
            )
            page = context.new_page()

            for index, row in df.iterrows():
                product_id = str(row['id'])
                search_term = row['name']
                category = row['category']
                ref_hash = self._get_hash(f"{product_id}-{search_term}")
                
                print(f"Pesquisando: {search_term}...")
                
                try:
                    # Busca inteligente
                    search_url = f"{self.base_url}/s?k={search_term.replace(' ', '+')}"
                    page.goto(search_url, wait_until="domcontentloaded")
                    
                    # Espera pelos resultados
                    page.wait_for_selector("div.s-result-item", timeout=10000)
                    
                    # Captura para debug se necessário
                    page.screenshot(path=f"debug_{ref_hash}.png")
                    
                    items = page.query_selector_all(".s-result-item:not(.s-widget)")
                    print(f" -> {len(items)} itens encontrados na busca.")
                    
                    best_item = None
                    max_score = 0
                    min_price_for_max_score = float('inf')
                    
                    keywords = [k for k in search_term.lower().split() if len(k) > 2]
                    
                    for item in items[:20]: 
                        title_el = item.query_selector("h2 a")
                        if not title_el: title_el = item.query_selector("h2")
                        if not title_el: continue
                        
                        title_text = title_el.inner_text().lower()
                        
                        # Tenta extrair o preço
                        price_el = item.query_selector(".a-price .a-offscreen")
                        if not price_el: price_el = item.query_selector(".a-price")
                        if not price_el: price_el = item.query_selector(".a-color-price")
                        
                        if price_el:
                            price_raw = price_el.inner_text()
                            price_str = price_raw.replace("R$", "").replace("\u00a0", "").replace(".", "").replace(",", ".").strip()
                            
                            try:
                                price_val = float(price_str)
                                
                                # Filtros de segurança por categoria
                                if "console" in search_term.lower() and price_val < 800: continue
                                if "controle" in search_term.lower() and price_val < 200: continue
                                if "volante" in search_term.lower() and price_val < 1000: continue
                                if "headset" in search_term.lower() and price_val < 100: continue
                                
                                # Cálculo de Score de Relevância
                                matches = [k for k in keywords if k in title_text]
                                score = len(matches)
                                
                                if score >= 2:
                                    # Prioridade: Maior Score, depois Menor Preço
                                    if score > max_score:
                                        max_score = score
                                        min_price_for_max_score = price_val
                                        best_item = item
                                    elif score == max_score and price_val < min_price_for_max_score:
                                        min_price_for_max_score = price_val
                                        best_item = item
                            except:
                                continue
                    
                    if best_item:
                        title_el = best_item.query_selector("h2 a span")
                        if not title_el: title_el = best_item.query_selector("h2 a")
                        
                        url_el = best_item.query_selector("h2 a")
                        img_el = best_item.query_selector("img.s-image")
                        
                        title = title_el.inner_text() if title_el else search_term
                        url = self.base_url + url_el.get_attribute("href") if url_el else ""
                        image_url = img_el.get_attribute("src") if img_el else ""
                        
                        price_text = f"R$ {min_price_for_max_score:.2f}".replace(".", ",")
                        
                        products_found.append(Product(
                            title=title,
                            url=url,
                            price_text=price_text,
                            category=category,
                            image_url=image_url,
                            reference_hash=ref_hash
                        ))
                        print(f" -> Encontrado: {title[:50]}... por {price_text}")
                    else:
                        print(f" -> Nenhum resultado válido para {search_term}")
                        
                except Exception as e:
                    print(f" -> Erro ao pesquisar {search_term}: {e}")
                
                time.sleep(2) # Evitar bot detection agressivo

            browser.close()
            
        return products_found
