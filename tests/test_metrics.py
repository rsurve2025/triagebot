from fastapi import FastAPI
from fastapi.testclient import TestClient

from monitoring import instrument


def test_metrics():
    app = FastAPI()
    instrument(app)
    c = TestClient(app)
    c.get("/nope")
    assert 'path="unmatched",status="404"' in c.get("/metrics").text
