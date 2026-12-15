import pytest
@pytest.mark.django_db
def test_publicar_y_leer(client):
    respuesta = client.post(
        "/api/recados/",
        {"autor": "Ana", "texto": "Hola", "avatar": "eevee"},
        content_type="application/json",
    )
    assert respuesta.status_code == 201
    lista = client.get("/api/recados/").json()
    assert lista[0]["autor"] == "Ana"
    assert lista[0]["avatar"] == "eevee"

@pytest.mark.django_db
def test_recado_vacio_no_se_publica(client):
    respuesta = client.post(
        "/api/recados/",
        {"autor": "Ana", "texto": " "},
        content_type="application/json",
    )
    assert respuesta.status_code == 400

@pytest.mark.django_db
def test_like_suma_uno(client):
    nuevo = client.post(
        "/api/recados/",
        {"autor": "Luis", "texto": "¿Hay tarea?"},
        content_type="application/json",
    ).json()
    respuesta = client.post(f"/api/recados/{nuevo['id']}/like/")
    assert respuesta.json()["likes"] == 1