from backend.api.gpu_api import fetch_gpu_data
from backend.models.gpu import insert_gpu_data, get_gpu_data
import json

class GpuService:
    def __init__(self):
        self.seen = set() # Tracks any duplicates throughout the entire run
    
    def _sanitize(self, text):
        if not isinstance(text, str):
            return text
        special_characters = '"#$%^&*()-+?_=,!<>/'
        return ''.join(c for c in text if c not in special_characters)
    
    """
    - Transforms one raw GPU dict into a clean dict
    - Returns None if a record is unusable
    """
    def _transform(self, gpu_data):
        brand = self._sanitize(gpu_data.get('brand'))
        model = self._sanitize(gpu_data.get('model'))
        chipset = self._sanitize(gpu_data.get('chipset'))
        
        vram = gpu_data['vram']['total'] / 1_000_000_000 if gpu_data.get('vram') else None
        core_clock = gpu_data['core_clock']['cycles'] / 1_000_000_000 if gpu_data.get('core_clock') else None
        boost_clock = gpu_data['boost_clock']['cycles'] / 1_000_000_000 if gpu_data.get('boost_clock') else None
        
        color = self._sanitize(gpu_data.get('color'))
        length = self._sanitize(gpu_data.get('length'))
        
        currency = gpu_data['price'][0] if gpu_data.get('price') else None
        price = gpu_data['price'][1] if gpu_data.get('price') else None
        
        return{
            "brand": brand,
            "model": model,
            "chipset": chipset,
            "vram": vram,
            "core_clock": core_clock,
            "boost_clock": boost_clock,
            "color": color,
            "length": length,
            "currency": currency,
            "price": price
        }
    
    def _is_duplicate(self, gpu):
        fingerprint = (gpu['brand'], gpu['model'], gpu['chipset'], gpu['vram'], gpu['core_clock'], gpu['boost_clock'])

        if fingerprint in self.seen:
            print(f"Duplicate found, skipping: {gpu['brand']} {gpu['model']}")
            return True
        
        self.seen.add(fingerprint)
        return False
    
    # Insert GPU data into database
    def _insert(self, gpu):
        insert_gpu_data(
            gpu['brand'], gpu['model'], gpu['chipset'], gpu['vram'], gpu['core_clock'],
            gpu['boost_clock'], gpu['color'], gpu['length'], gpu['currency'], gpu['price']
        )
        print(f"Inserted GPU {gpu['brand']} {gpu['model']}")
    
    # Fetch GPU data from database
    def fetch_data(self):
        data = get_gpu_data()
        result = []

        for row in data:
            result.append({
                "brand":       row[1],
                "model":       row[2],
                "chipset":     row[3],
                "vram":        row[4],
                "core_clock":  row[5],
                "boost_clock": row[6],
                "color":       row[7],
                "length":      row[8],
                "currency":    row[9],
                "price":       row[10],
            })
        
        return result
    
    # Entry point - runs the entire pipeline
    def run(self):
        response = fetch_gpu_data()
        data = json.loads(response)
        
        for gpu_data in data['video-card']:
            try:
                gpu = self._transform(gpu_data)
                
                if gpu is None:
                    continue
                    
                if self._is_duplicate(gpu):
                    continue
                
                self._insert(gpu)
            
            except Exception as e:
                print(f"Failed to process GPU Data: {e}")
                continue