from backend.api.cpu_api import fetch_cpu_data
from backend.models.cpu import insert_cpu_data, get_cpu_data, get_cpu_by_brand, format_cpu_row, search_cpu
import json

class CpuService:
    def __init__(self):
        self.seen = set() # Tracks duplicates across entire run
        
    """
    Remove any special characters in string fields
    """
    def _sanitize(self, text):
        if not isinstance(text, str):
            return text
        special_characters = '"#$%^&*()-+?_=,!<>/'
        return ''.join(c for c in text if c not in special_characters)


    """
    - Transforms one raw CPU dict into a clean dict
    - Returns None if a record is unusable
    """
    def _transform(self, cpu_data):
        brand = self._sanitize(cpu_data.get('brand'))
        model = self._sanitize(cpu_data.get('model'))
        
        cores = cpu_data.get('cores') or 0
        tdp = cpu_data.get('tdp') or 0
        
        """
            - Convert both base_clock and boost_clock from huge integers to decimals, but in GHz format
            - Example: 2700000000 = 2.7GHz
            - Added conditional checks for CPUs that have no base or boost clock
        """
        base_clock  = round(cpu_data['base_clock']['cycles'] / 1_000_000_000, 1) if cpu_data.get('base_clock') else None
        boost_clock = round(cpu_data['boost_clock']['cycles'] / 1_000_000_000, 1) if cpu_data.get('boost_clock') else None

        integrated_graphics = cpu_data.get('integrated_graphics') or "None"
        multithreading = cpu_data.get('multithreading') or False

        """
            - Fetch both the currency and the actual price of the CPU
            - Conditional check for CPUs that have no price
        """
        currency = cpu_data['price'][0] if cpu_data.get('price') else None
        price = cpu_data['price'][1] if cpu_data.get('price') else None

        return {
            "brand": brand,
            "model": model,
            "cores": cores,
            "tdp": tdp,
            "base_clock": base_clock,
            "boost_clock": boost_clock,
            "integrated_graphics": integrated_graphics,
            "multithreading": multithreading,
            "currency": currency,
            "price": price
        }

    
    # Check if this CPU is already processed in the run
    def _is_duplicate(self, cpu):
        fingerprint = (cpu['brand'], cpu['model'], cpu['cores'], cpu['base_clock'], cpu['boost_clock'])
        
        if fingerprint in self.seen:
            print(f"Duplicate skipped: {cpu['brand']} {cpu['model']}")
            return True
        self.seen.add(fingerprint)
        return False

    
    # Insert all unique data into the database
    def _insert(self, cpu):
        insert_cpu_data(
            cpu['brand'], cpu['model'], cpu['cores'], cpu['tdp'],
            cpu['base_clock'], cpu['boost_clock'], cpu['integrated_graphics'],
            cpu['multithreading'], cpu['currency'], cpu['price']
        )
        print(f"Inserted: {cpu['brand']} {cpu['model']}")
        
    # Fetch cpu data
    def fetch_all_data(self):
        data = get_cpu_data()
        result = []

        for row in data:
            result.append(format_cpu_row(row))    
        
        return result
    
    # Fetch data by brand
    def fetch_by_brand(self, brand):
        data = get_cpu_by_brand(brand)
        result = []

        for row in data:
            result.append(format_cpu_row(row))
        
        return result
    
    # Search CPU data
    def search_cpu_data(self, query):
        data = search_cpu(query)
        result = []

        for row in data:
            result.append(format_cpu_row(row))

        return result
                
    # Entry point - runs the entire pipeline
    def run(self):
        response = fetch_cpu_data()
        data = json.loads(response)

        for cpu_data in data['cpu']:
            try:
                cpu = self._transform(cpu_data)

                if cpu is None:
                    continue
                
                if self._is_duplicate(cpu):
                    continue

                self._insert(cpu)
            
            except Exception as e:
                print(f"Failed to process CPU: {e}")
                continue