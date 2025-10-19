from datetime import datetime
from typing import Dict, List, Any
import json
import os

class DataStore:
    """Класс для управления данными системы учета заказов ПВЗ"""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'data.json')
        self.db_path = db_path
        self.data = self._load_data()
    
    def _load_data(self) -> Dict[str, Any]:
        """Загрузить данные из файла"""
        if os.path.exists(self.db_path):
            try:
                with open(self.db_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading data: {e}")
                return self._get_default_data()
        return self._get_default_data()
    
    def _get_default_data(self) -> Dict[str, Any]:
        """Получить структуру данных по умолчанию"""
        return {
            "ipList": [],
            "pvzList": [],
            "storesDatabase": [],
            "modelsDatabase": [],
            "orders": {},
            "orderHistory": [],
            "toolsData": []
        }
    
    def _save_data(self) -> bool:
        """Сохранить данные в файл"""
        try:
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            with open(self.db_path, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
    
    def get_all_data(self) -> Dict[str, Any]:
        """Получить все данные"""
        return self.data
    
    def update_data(self, new_data: Dict[str, Any]) -> bool:
        """Обновить все данные"""
        self.data = new_data
        return self._save_data()
    
    def get_field(self, field_name: str) -> Any:
        """Получить конкретное поле данных"""
        return self.data.get(field_name)
    
    def update_field(self, field_name: str, value: Any) -> bool:
        """Обновить конкретное поле данных"""
        self.data[field_name] = value
        return self._save_data()
    
    # IP List methods
    def get_ip_list(self) -> List[Dict]:
        return self.data.get("ipList", [])
    
    def add_ip(self, ip_data: Dict) -> Dict:
        ip_list = self.data.get("ipList", [])
        ip_list.append(ip_data)
        self.data["ipList"] = ip_list
        self._save_data()
        return ip_data
    
    def update_ip(self, ip_id: int, ip_data: Dict) -> bool:
        ip_list = self.data.get("ipList", [])
        for i, ip in enumerate(ip_list):
            if ip.get("id") == ip_id:
                ip_list[i] = {**ip, **ip_data}
                self.data["ipList"] = ip_list
                return self._save_data()
        return False
    
    def delete_ip(self, ip_id: int) -> bool:
        ip_list = self.data.get("ipList", [])
        self.data["ipList"] = [ip for ip in ip_list if ip.get("id") != ip_id]
        return self._save_data()
    
    # PVZ List methods
    def get_pvz_list(self) -> List[Dict]:
        return self.data.get("pvzList", [])
    
    def add_pvz(self, pvz_data: Dict) -> Dict:
        pvz_list = self.data.get("pvzList", [])
        pvz_list.append(pvz_data)
        self.data["pvzList"] = pvz_list
        self._save_data()
        return pvz_data
    
    def update_pvz(self, pvz_id: int, pvz_data: Dict) -> bool:
        pvz_list = self.data.get("pvzList", [])
        for i, pvz in enumerate(pvz_list):
            if pvz.get("id") == pvz_id:
                pvz_list[i] = {**pvz, **pvz_data}
                self.data["pvzList"] = pvz_list
                return self._save_data()
        return False
    
    def delete_pvz(self, pvz_id: int) -> bool:
        pvz_list = self.data.get("pvzList", [])
        self.data["pvzList"] = [pvz for pvz in pvz_list if pvz.get("id") != pvz_id]
        return self._save_data()
    
    # Stores Database methods
    def get_stores_database(self) -> List[Dict]:
        return self.data.get("storesDatabase", [])
    
    def add_store(self, store_data: Dict) -> Dict:
        stores = self.data.get("storesDatabase", [])
        stores.append(store_data)
        self.data["storesDatabase"] = stores
        self._save_data()
        return store_data
    
    def update_store(self, store_id: int, store_data: Dict) -> bool:
        stores = self.data.get("storesDatabase", [])
        for i, store in enumerate(stores):
            if store.get("id") == store_id:
                stores[i] = {**store, **store_data}
                self.data["storesDatabase"] = stores
                return self._save_data()
        return False
    
    def delete_store(self, store_id: int) -> bool:
        stores = self.data.get("storesDatabase", [])
        self.data["storesDatabase"] = [store for store in stores if store.get("id") != store_id]
        return self._save_data()
    
    # Models Database methods
    def get_models_database(self) -> List[Dict]:
        return self.data.get("modelsDatabase", [])
    
    def add_model(self, model_data: Dict) -> Dict:
        models = self.data.get("modelsDatabase", [])
        models.append(model_data)
        self.data["modelsDatabase"] = models
        self._save_data()
        return model_data
    
    def update_model(self, model_id: int, model_data: Dict) -> bool:
        models = self.data.get("modelsDatabase", [])
        for i, model in enumerate(models):
            if model.get("id") == model_id:
                models[i] = {**model, **model_data}
                self.data["modelsDatabase"] = models
                return self._save_data()
        return False
    
    def delete_model(self, model_id: int) -> bool:
        models = self.data.get("modelsDatabase", [])
        self.data["modelsDatabase"] = [model for model in models if model.get("id") != model_id]
        return self._save_data()
    
    # Orders methods
    def get_orders(self) -> Dict[str, List[Dict]]:
        return self.data.get("orders", {})
    
    def get_pvz_orders(self, pvz_id: str) -> List[Dict]:
        orders = self.data.get("orders", {})
        return orders.get(str(pvz_id), [])
    
    def add_order(self, pvz_id: str, order_data: Dict) -> Dict:
        orders = self.data.get("orders", {})
        pvz_id_str = str(pvz_id)
        if pvz_id_str not in orders:
            orders[pvz_id_str] = []
        orders[pvz_id_str].append(order_data)
        self.data["orders"] = orders
        self._save_data()
        return order_data
    
    def update_order(self, pvz_id: str, order_id: int, order_data: Dict) -> bool:
        orders = self.data.get("orders", {})
        pvz_id_str = str(pvz_id)
        if pvz_id_str in orders:
            for i, order in enumerate(orders[pvz_id_str]):
                if order.get("id") == order_id:
                    orders[pvz_id_str][i] = {**order, **order_data}
                    self.data["orders"] = orders
                    return self._save_data()
        return False
    
    def delete_order(self, pvz_id: str, order_id: int) -> bool:
        orders = self.data.get("orders", {})
        pvz_id_str = str(pvz_id)
        if pvz_id_str in orders:
            orders[pvz_id_str] = [order for order in orders[pvz_id_str] if order.get("id") != order_id]
            self.data["orders"] = orders
            return self._save_data()
        return False
    
    # Order History methods
    def get_order_history(self) -> List[Dict]:
        return self.data.get("orderHistory", [])
    
    def add_to_history(self, order_data: Dict) -> Dict:
        history = self.data.get("orderHistory", [])
        history.append(order_data)
        self.data["orderHistory"] = history
        self._save_data()
        return order_data
    
    # Tools Data methods
    def get_tools_data(self) -> List[Dict]:
        return self.data.get("toolsData", [])
    
    def update_tools_data(self, tools_data: List[Dict]) -> bool:
        self.data["toolsData"] = tools_data
        return self._save_data()

