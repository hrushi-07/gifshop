def test_sample():
    assert True

def test_app_index(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome to GIF Shop' in response.data

def test_app_shop(client):
    response = client.get('/shop')
    assert response.status_code == 200
    assert b'Available GIFs' in response.data

def test_api_gifs(client):
    response = client.get('/api/gifs')
    assert response.status_code == 200
    json_data = response.get_json()
    assert isinstance(json_data, list)
    assert len(json_data) > 0
