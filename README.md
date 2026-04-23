# Antigravity Price Tracker 🚀

Monitor de preços inteligente para Amazon Brazil utilizando **Playwright** e **Arquitetura Hexagonal**.

## 🛠️ Pré-requisitos
- Python 3.10+
- Navegador Chromium (instalado via Playwright)

## ⚙️ Instalação e Setup
1. Crie e ative o ambiente virtual:
   ```bash
   py -m venv venv
   .\venv\Scripts\activate
   ```
2. Instale as dependências:
   ```bash
   pip install playwright pandas
   playwright install chromium
   ```

## 🚀 Como Usar

### 1. Configurar Produtos
Edite o arquivo `products_to_monitor.csv` com os itens que deseja rastrear.

### 2. Rodar o Scraper
Execute o coletor inteligente para buscar os menores preços reais na Amazon:
```bash
py run_playwright_scrapper.py
```

### 3. Abrir o Dashboard
Inicie o servidor de visualização para ver gráficos e histórico:
```bash
py presentation/web_dashboard/app.py
```
Acesse: `http://localhost:8080`

## 🏗️ Estrutura do Projeto
- **`core/`**: Regras de negócio e modelos (Arquitetura Limpa).
- **`plugins/`**: Adaptores de infraestrutura (Scraper Playwright, Banco SQLite).
- **`presentation/`**: Interface web de visualização.
- **`products_to_monitor.csv`**: Sua lista de interesse com hashing automático.

## 🔑 Funcionalidades
- **Smart Search**: Filtra automaticamente acessórios e encontra o produto real.
- **Data Hashing**: Cada coleta é vinculada a um ID único para evitar confusão de dados.
- **Histórico Real**: Gráficos baseados em variações reais de mercado.
