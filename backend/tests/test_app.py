"""
Tests for Data Governance API
Run: pytest tests/test_app.py -v
"""
import pytest
import json
from app import app as flask_app


@pytest.fixture
def app():
    flask_app.config.update({"TESTING": True})
    yield flask_app


@pytest.fixture
def client(app):
    return app.test_client()


class TestHealth:
    def test_health_returns_200(self, client):
        res = client.get("/health")
        assert res.status_code == 200

    def test_health_body(self, client):
        res = client.get("/health")
        data = res.get_json()
        assert data["status"] == "healthy"
        assert data["service"] == "data-governance-api"
        assert "timestamp" in data


class TestDatasets:
    def test_get_datasets_returns_200(self, client):
        res = client.get("/api/datasets")
        assert res.status_code == 200

    def test_get_datasets_has_list(self, client):
        res = client.get("/api/datasets")
        data = res.get_json()
        assert "datasets" in data
        assert isinstance(data["datasets"], list)
        assert len(data["datasets"]) > 0

    def test_get_datasets_pagination(self, client):
        res = client.get("/api/datasets?per_page=3&page=1")
        data = res.get_json()
        assert len(data["datasets"]) <= 3

    def test_get_datasets_search(self, client):
        res = client.get("/api/datasets?search=customer")
        data = res.get_json()
        assert all("customer" in d["name"].lower() or "customer" in d.get("description", "").lower()
                   for d in data["datasets"])

    def test_get_single_dataset(self, client):
        res = client.get("/api/datasets/1")
        assert res.status_code == 200
        data = res.get_json()
        assert data["id"] == 1

    def test_get_nonexistent_dataset(self, client):
        res = client.get("/api/datasets/9999")
        assert res.status_code == 404

    def test_create_dataset(self, client):
        payload = {
            "name": "test_dataset",
            "owner": "test-team",
            "type": "table",
            "description": "A test dataset",
        }
        res = client.post("/api/datasets",
                          data=json.dumps(payload),
                          content_type="application/json")
        assert res.status_code == 201
        data = res.get_json()
        assert data["name"] == "test_dataset"

    def test_create_dataset_missing_fields(self, client):
        res = client.post("/api/datasets",
                          data=json.dumps({"name": "incomplete"}),
                          content_type="application/json")
        assert res.status_code == 422


class TestLineage:
    def test_get_lineage_returns_200(self, client):
        res = client.get("/api/lineage")
        assert res.status_code == 200

    def test_lineage_has_nodes_and_edges(self, client):
        res = client.get("/api/lineage")
        data = res.get_json()
        assert "nodes" in data
        assert "edges" in data
        assert len(data["nodes"]) > 0
        assert len(data["edges"]) > 0

    def test_lineage_dataset_filter(self, client):
        res = client.get("/api/lineage?dataset=customer")
        data = res.get_json()
        for edge in data["edges"]:
            assert "customer" in edge["source"] or "customer" in edge["target"]


class TestQualityChecks:
    def test_get_quality_checks_returns_200(self, client):
        res = client.get("/api/quality-checks")
        assert res.status_code == 200

    def test_quality_checks_summary(self, client):
        res = client.get("/api/quality-checks")
        data = res.get_json()
        assert "summary" in data
        assert "total_checks" in data["summary"]
        assert "average_score" in data["summary"]

    def test_quality_checks_filter_by_status(self, client):
        res = client.get("/api/quality-checks?status=passed")
        data = res.get_json()
        assert all(c["status"] == "passed" for c in data["checks"])


class TestStats:
    def test_get_stats_returns_200(self, client):
        res = client.get("/api/stats")
        assert res.status_code == 200

    def test_stats_fields(self, client):
        res = client.get("/api/stats")
        data = res.get_json()
        assert "total_datasets" in data
        assert "avg_quality_score" in data
        assert "lineage_nodes" in data
