from flask import Flask, jsonify
from flask_socketio import SocketIO
from modules.loads import get_open_loads, assign_load, get_lane_payments
from modules.carriers import get_carriers_status
from modules.brokers import get_brokers_status
from modules.documents import get_docs_status, mark_document_complete, all_docs_complete, log_action
from modules.notifications import notify_assignment, notify_delivery_complete

app = Flask(__name__)
socketio = SocketIO(app)

# ------------------- API Routes -------------------

# Status of carriers and brokers
@app.route('/api/status')
def api_status():
    return jsonify({
        "carriers": get_carriers_status(),
        "brokers": get_brokers_status()
    })

# Open loads
@app.route('/api/loads')
def api_loads():
    return jsonify(get_open_loads())

# Assign load to carrier
@app.route('/api/assign/<int:load_id>/<int:carrier_id>')
def api_assign(load_id, carrier_id):
    load = assign_load(load_id, carrier_id)
    if load:
        notify_assignment(load, carrier_email="carrier@example.com", broker_email="broker@example.com")
        socketio.emit('update_data')
        log_action("assign_load", load_id, carrier_id)
        return jsonify({"success": True, "load": load})
    return jsonify({"success": False})

# Lane payments for map display
@app.route('/api/lane_payments')
def api_lane_payments():
    return jsonify(get_lane_payments())

# Document workflow endpoints
@app.route('/api/docs/<int:load_id>/<int:carrier_id>')
def api_docs_status(load_id, carrier_id):
    return jsonify(get_docs_status(load_id, carrier_id))

@app.route('/api/docs/<int:load_id>/<int:carrier_id>/<doc_name>/complete')
def api_docs_complete(load_id, carrier_id, doc_name):
    success = mark_document_complete(load_id, carrier_id, doc_name)
    if all_docs_complete(load_id, carrier_id):
        socketio.emit('docs_complete', {'load_id': load_id, 'carrier_id': carrier_id})
    return jsonify({"success": success, "all_complete": all_docs_complete(load_id, carrier_id)})

# Confirm delivery endpoint
@app.route('/api/confirm_delivery/<int:load_id>/<int:carrier_id>')
def api_confirm_delivery(load_id, carrier_id):
    log_action("delivery_confirmed", load_id, carrier_id)
    notify_delivery_complete({"id":load_id,"origin":"N/A","destination":"N/A"}, "carrier@example.com", "broker@example.com")
    socketio.emit('delivery_complete', {'load_id': load_id, 'carrier_id': carrier_id})
    return jsonify({"success": True})

# ------------------- Run Server -------------------
if __name__ == '__main__':
    socketio.run(app, debug=True)