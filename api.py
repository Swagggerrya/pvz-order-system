from flask import Blueprint, jsonify, request
from src.models.data import DataStore

api_bp = Blueprint('api', __name__, url_prefix='/api')

# Инициализация хранилища данных
data_store = DataStore()

@api_bp.route('/data', methods=['GET'])
def get_all_data():
    """Получить все данные"""
    return jsonify(data_store.get_all_data())

@api_bp.route('/data', methods=['POST'])
def update_all_data():
    """Обновить все данные"""
    data = request.json
    if data_store.update_data(data):
        return jsonify({"success": True, "message": "Data updated successfully"})
    return jsonify({"success": False, "message": "Failed to update data"}), 500

@api_bp.route('/data/<field>', methods=['GET'])
def get_field(field):
    """Получить конкретное поле данных"""
    value = data_store.get_field(field)
    return jsonify({field: value})

@api_bp.route('/data/<field>', methods=['POST'])
def update_field(field):
    """Обновить конкретное поле данных"""
    data = request.json
    value = data.get('value')
    if data_store.update_field(field, value):
        return jsonify({"success": True, "message": f"Field {field} updated successfully"})
    return jsonify({"success": False, "message": f"Failed to update field {field}"}), 500

# IP List endpoints
@api_bp.route('/ip', methods=['GET'])
def get_ip_list():
    """Получить список ИП"""
    return jsonify(data_store.get_ip_list())

@api_bp.route('/ip', methods=['POST'])
def add_ip():
    """Добавить ИП"""
    ip_data = request.json
    result = data_store.add_ip(ip_data)
    return jsonify(result)

@api_bp.route('/ip/<int:ip_id>', methods=['PUT'])
def update_ip(ip_id):
    """Обновить ИП"""
    ip_data = request.json
    if data_store.update_ip(ip_id, ip_data):
        return jsonify({"success": True, "message": "IP updated successfully"})
    return jsonify({"success": False, "message": "IP not found"}), 404

@api_bp.route('/ip/<int:ip_id>', methods=['DELETE'])
def delete_ip(ip_id):
    """Удалить ИП"""
    if data_store.delete_ip(ip_id):
        return jsonify({"success": True, "message": "IP deleted successfully"})
    return jsonify({"success": False, "message": "IP not found"}), 404

# PVZ List endpoints
@api_bp.route('/pvz', methods=['GET'])
def get_pvz_list():
    """Получить список ПВЗ"""
    return jsonify(data_store.get_pvz_list())

@api_bp.route('/pvz', methods=['POST'])
def add_pvz():
    """Добавить ПВЗ"""
    pvz_data = request.json
    result = data_store.add_pvz(pvz_data)
    return jsonify(result)

@api_bp.route('/pvz/<int:pvz_id>', methods=['PUT'])
def update_pvz(pvz_id):
    """Обновить ПВЗ"""
    pvz_data = request.json
    if data_store.update_pvz(pvz_id, pvz_data):
        return jsonify({"success": True, "message": "PVZ updated successfully"})
    return jsonify({"success": False, "message": "PVZ not found"}), 404

@api_bp.route('/pvz/<int:pvz_id>', methods=['DELETE'])
def delete_pvz(pvz_id):
    """Удалить ПВЗ"""
    if data_store.delete_pvz(pvz_id):
        return jsonify({"success": True, "message": "PVZ deleted successfully"})
    return jsonify({"success": False, "message": "PVZ not found"}), 404

# Stores Database endpoints
@api_bp.route('/stores', methods=['GET'])
def get_stores():
    """Получить базу магазинов"""
    return jsonify(data_store.get_stores_database())

@api_bp.route('/stores', methods=['POST'])
def add_store():
    """Добавить магазин"""
    store_data = request.json
    result = data_store.add_store(store_data)
    return jsonify(result)

@api_bp.route('/stores/<int:store_id>', methods=['PUT'])
def update_store(store_id):
    """Обновить магазин"""
    store_data = request.json
    if data_store.update_store(store_id, store_data):
        return jsonify({"success": True, "message": "Store updated successfully"})
    return jsonify({"success": False, "message": "Store not found"}), 404

@api_bp.route('/stores/<int:store_id>', methods=['DELETE'])
def delete_store(store_id):
    """Удалить магазин"""
    if data_store.delete_store(store_id):
        return jsonify({"success": True, "message": "Store deleted successfully"})
    return jsonify({"success": False, "message": "Store not found"}), 404

# Models Database endpoints
@api_bp.route('/models', methods=['GET'])
def get_models():
    """Получить базу моделей"""
    return jsonify(data_store.get_models_database())

@api_bp.route('/models', methods=['POST'])
def add_model():
    """Добавить модель"""
    model_data = request.json
    result = data_store.add_model(model_data)
    return jsonify(result)

@api_bp.route('/models/<int:model_id>', methods=['PUT'])
def update_model(model_id):
    """Обновить модель"""
    model_data = request.json
    if data_store.update_model(model_id, model_data):
        return jsonify({"success": True, "message": "Model updated successfully"})
    return jsonify({"success": False, "message": "Model not found"}), 404

@api_bp.route('/models/<int:model_id>', methods=['DELETE'])
def delete_model(model_id):
    """Удалить модель"""
    if data_store.delete_model(model_id):
        return jsonify({"success": True, "message": "Model deleted successfully"})
    return jsonify({"success": False, "message": "Model not found"}), 404

# Orders endpoints
@api_bp.route('/orders', methods=['GET'])
def get_all_orders():
    """Получить все заказы"""
    return jsonify(data_store.get_orders())

@api_bp.route('/orders/<pvz_id>', methods=['GET'])
def get_pvz_orders(pvz_id):
    """Получить заказы для конкретного ПВЗ"""
    return jsonify(data_store.get_pvz_orders(pvz_id))

@api_bp.route('/orders/<pvz_id>', methods=['POST'])
def add_order(pvz_id):
    """Добавить заказ"""
    order_data = request.json
    result = data_store.add_order(pvz_id, order_data)
    return jsonify(result)

@api_bp.route('/orders/<pvz_id>/<int:order_id>', methods=['PUT'])
def update_order(pvz_id, order_id):
    """Обновить заказ"""
    order_data = request.json
    if data_store.update_order(pvz_id, order_id, order_data):
        return jsonify({"success": True, "message": "Order updated successfully"})
    return jsonify({"success": False, "message": "Order not found"}), 404

@api_bp.route('/orders/<pvz_id>/<int:order_id>', methods=['DELETE'])
def delete_order(pvz_id, order_id):
    """Удалить заказ"""
    if data_store.delete_order(pvz_id, order_id):
        return jsonify({"success": True, "message": "Order deleted successfully"})
    return jsonify({"success": False, "message": "Order not found"}), 404

# Order History endpoints
@api_bp.route('/history', methods=['GET'])
def get_history():
    """Получить историю заказов"""
    return jsonify(data_store.get_order_history())

@api_bp.route('/history', methods=['POST'])
def add_to_history():
    """Добавить заказ в историю"""
    order_data = request.json
    result = data_store.add_to_history(order_data)
    return jsonify(result)

# Tools Data endpoints
@api_bp.route('/tools', methods=['GET'])
def get_tools():
    """Получить данные инструментов"""
    return jsonify(data_store.get_tools_data())

@api_bp.route('/tools', methods=['POST'])
def update_tools():
    """Обновить данные инструментов"""
    tools_data = request.json
    if data_store.update_tools_data(tools_data):
        return jsonify({"success": True, "message": "Tools data updated successfully"})
    return jsonify({"success": False, "message": "Failed to update tools data"}), 500

