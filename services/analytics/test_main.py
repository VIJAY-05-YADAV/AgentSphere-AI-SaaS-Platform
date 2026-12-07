from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_chunk_text():
    response = client.post('/documents/chunk', json={'text': 'one two three four five', 'chunk_size': 100, 'overlap': 0})
    assert response.status_code == 200
    assert response.json()['word_count'] == 5
    assert response.json()['count'] >= 1

def test_summary_counts_words():
    response = client.post('/analytics/summary', json={'text': 'AgentSphere agent platform'})
    assert response.status_code == 200
    assert response.json()['word_count'] == 3
    assert response.json()['top_terms'][0][0] == 'agentsphere'

def test_chunk_rejects_invalid_size():
    response = client.post('/documents/chunk', json={'text': 'hello', 'chunk_size': 10})
    assert response.status_code == 422
