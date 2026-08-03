from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_task_lifecycle():
    # create task
    resp = client.post('/task', json={'goal': 'test goal', 'url': 'https://example.com'})
    assert resp.status_code == 200
    data = resp.json()
    assert 'id' in data
    task_id = data['id']
    assert data['status'] == 'pending'

    # get task
    resp2 = client.get(f'/task/{task_id}')
    assert resp2.status_code == 200
    d2 = resp2.json()
    assert d2['id'] == task_id

    # post extract
    extract_payload = {'task_id': task_id, 'url': 'https://example.com', 'text_snippet': 'hello'}
    resp3 = client.post('/extract', json=extract_payload)
    assert resp3.status_code == 200
    assert resp3.json().get('status') == 'ok'

    # verify task status updated
    resp4 = client.get(f'/task/{task_id}')
    assert resp4.status_code == 200
    assert resp4.json().get('status') == 'completed'
