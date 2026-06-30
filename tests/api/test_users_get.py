import logging
import pathlib

from api.api_connection import get_user, get_all_users, post_user, put_user, delete_user

from conftest import user_data

audit_dir = pathlib.Path("logs")
audit_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=audit_dir / "testApi.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    force=True
    )

logger = logging.getLogger(__name__)

logger.info("Ejecutando pruebas a la API")

# Funcion reutilizable para verificar el "status" de la API

def check_status_api(response, expected_status):
    logger.info(
        f"Status recibido: {response.status_code}"
    )

    if response.status_code != expected_status:
        logger.error(f"Se esperaba: {expected_status}, pero se recibio {response.status_code}")
    
    assert response.status_code == expected_status

    logger.info("Obteniendo una respuesta")

# Funcion para testear el llamado de un usuario a la API

def test_get_user():
    logger.info("Iniciando test a endpoint 'get_user'")

    user_id = 1

    response = get_user(user_id)

    check_status_api(response, 200)

    resp = response.json()

    if "data" not in resp:
        logger.error("La clave 'data' no existe")
        
    assert "data" in resp
    assert resp["data"]["id"] == user_id

    logger.info(f"{resp}")
    logger.info('"test_get_user" completed successfully')

# Funcion para testear el llamado de todos los usuarios de la API

def test_get_all_users():
    logger.info("Iniciando test a endpoint 'get_all_users'")

    response = get_all_users()

    check_status_api(response, 200)

    resp = response.json()

    if "data" not in resp:
        logger.error("La clave 'data' no existe")
    
    assert "data" in resp
    assert len(resp["data"]) > 0
    logger.info('"test_get_all_users" completed successfully')

# Funcion para actualizar un usuario de la API

def test_create_user(user_data):
    logger.info("Iniciando test a endpoint 'post_user'")
    
    response = post_user(user_data["name"], user_data["job"])

    check_status_api(response, 201)

    resp = response.json()
    
    assert "id" in resp
    assert "name" in resp
    assert "job" in resp

    assert resp["name"] == user_data["name"]
    assert resp["job"] == user_data["job"]

    logger.info(f"{resp}")

def test_update_user(user_data):
    logger.info("Iniciando test a endpoint 'put_user'")

    response = put_user(user_data["name"], user_data["job"], 1)

    check_status_api(response, 200)

    resp = response.json()

    assert "name" in resp
    assert "job" in resp
    assert "updatedAt" in resp

    assert resp["name"] == user_data["name"]
    assert resp["job"] == user_data["job"]

    logger.info(f"{resp}")

def test_delete_user():
    logger.info("Iniciando test a endpoint 'delete_user'")  

    response_get = get_user(2)
    check_status_api(response_get, 200)

    resp = response_get.json()

    user_id = resp["data"]["id"]

    logger.info(f"Usuario encontrado: {user_id}")

    logger.info(f"Eliminadon al user: {user_id}")
    
    response_delete = delete_user(user_id)

    check_status_api(response_delete, 204)

    


