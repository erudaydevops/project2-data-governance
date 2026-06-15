from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import datetime

app = Flask(__name__)
CORS(app)

datasets = [
    {"id": 1, "name": "Customer Transactions", "owner": "Finance Team", "type": "Structured", "status": "Active", "created_at": "2025-01-10", "row_count": 1500000},
    {"id": 2, "name": "Website Clickstream", "owner": "Marketing", "type": "Unstructured", "status": "Active", "created_at": "2025-03-22", "row_count": 8500000},
    {"id": 3, "name": "Employee Directory", "owner": "HR", "type": "Structured", "status": "Archived", "created_at": "2024-11-05", "row_count": 450},
    {"id": 4, "name": "Product Inventory", "owner": "Supply Chain", "type": "Structured", "status": "Active", "created_at": "2025-05-18", "row_count": 12000},
    {"id": 5, "name": "Support Tickets", "owner": "Customer Success", "type": "Semi-Structured", "status": "Active", "created_at": "2025-06-01", "row_count": 45000}
]

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "environment": os.getenv("NODE_ENV", "development"), "timestamp": datetime.datetime.utcnow().isoformat()})

@app.route('/api/datasets', methods=['GET'])
def get_datasets():
    return jsonify({"success": True, "data": datasets})

@app.route('/api/datasets', methods=['POST'])
def add_dataset():
    data = request.json
    new_dataset = {
        "id": len(datasets) + 1,
        "name": data.get("name", "New Dataset"),
        "owner": data.get("owner", "Unknown"),
        "type": data.get("type", "Structured"),
        "status": data.get("status", "Draft"),
        "created_at": datetime.datetime.utcnow().strftime("%Y-%m-%d"),
        "row_count": data.get("row_count", 0)
    }
    datasets.append(new_dataset)
    return jsonify({"success": True, "data": new_dataset}), 201

@app.route('/api/lineage', methods=['GET'])
def get_lineage():
    lineage = [
        {"source": "Website Clickstream", "target": "Data Lake", "transformation": "Raw Ingestion"},
        {"source": "Data Lake", "target": "Customer 360 View", "transformation": "ETL Aggregation"},
        {"source": "Customer Transactions", "target": "Customer 360 View", "transformation": "Data Join"}
    ]
    return jsonify({"success": True, "data": lineage})

@app.route('/api/quality-checks', methods=['GET'])
def get_quality_checks():
    checks = [
        {"dataset": "Customer Transactions", "metric": "Null Values", "status": "Pass", "score": 99.8},
        {"dataset": "Employee Directory", "metric": "Duplicate Rows", "status": "Pass", "score": 100},
        {"dataset": "Product Inventory", "metric": "Freshness", "status": "Warning", "score": 85.0}
    ]
    return jsonify({"success": True, "data": checks})

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
