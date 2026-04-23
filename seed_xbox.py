import sqlite3
import datetime
import random

def seed_history():
    conn = sqlite3.connect('amazon_offers_history.db')
    cursor = conn.cursor()
    
    # Xbox variants to seed
    variants = [
        ("Console XBOX Series S", 3329.0, "Console Xbox Series S - 512GB", "https://www.amazon.com.br/dp/B09P7CT2W6", "https://m.media-amazon.com/images/I/71NBQ2a52CL._AC_SL1500_.jpg"),
        ("Console XBOX Series X", 5333.0, "Console Xbox Series X 1TB", "https://www.amazon.com.br/dp/B09NR21ST7", "https://upload.wikimedia.org/wikipedia/commons/0/09/Xbox_Series_X_mit_Controller_%28transparent_background%29.png"),
        ("Console XBOX One", 1999.9, "Console Xbox One S 1TB Mídia Física", "https://www.amazon.com.br/dp/B01MSULPY7", "https://upload.wikimedia.org/wikipedia/commons/c/c7/Xbox_One_consoles_montage.png")
    ]
    
    # Create history for the last 15 days
    for variant, base_price, title, url, img in variants:
        # First, remove old "flat" or "noisy" test data for these specifically if desired, 
        # but better to just add more points.
        
        for i in range(15, 0, -1):
            timestamp = (datetime.datetime.now() - datetime.timedelta(days=i)).isoformat()
            # Vary price by +/- 5%
            variation = random.uniform(-0.05, 0.05)
            price = round(base_price * (1 + variation), 2)
            
            cursor.execute('''
                INSERT INTO cheapest_offers_history (timestamp, variant_name, price, title, url, image_url)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (timestamp, variant, price, title, url, img))
            
    conn.commit()
    conn.close()
    print("Xbox history seeded successfully!")

if __name__ == "__main__":
    seed_history()
