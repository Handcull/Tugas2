import pytest
from fastapi.testclient import TestClient
import sys
import os

# Menambahkan path root proyek agar bisa import 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from module.main import app

client = TestClient(app)

# --- Fixture untuk Menyiapkan User Awal ---
@pytest.fixture(scope="module")
def setup_users():
    """Fixture ini berjalan sekali, membuat satu admin dan satu staff."""
    admin_data = {
        "username": "testadmin", "email": "admin@test.com",
        "password": "AdminPassword1@", "role": "admin"
    }
    staff_data = {
        "username": "teststaff", "email": "staff@test.com",
        "password": "StaffPassword1@", "role": "staff"
    }

    # Buat admin user
    response_admin = client.post("/users/", json=admin_data)
    assert response_admin.status_code == 201
    admin_user = response_admin.json()["data"]

    # Buat staff user
    response_staff = client.post("/users/", json=staff_data)
    assert response_staff.status_code == 201
    staff_user = response_staff.json()["data"]
    
    # Kirim data user yang sudah dibuat ke tes yang membutuhkannya
    yield {"admin": admin_user, "staff": staff_user}
    
    # Cleanup (opsional untuk in-memory, tapi praktik yang baik)
    # Di sini kita bisa menghapus user jika diperlukan setelah semua tes selesai
    client.delete(f"/users/{admin_user['id']}", headers={"X-User-ID": admin_user['id'], "X-User-Role": "admin"})
    client.delete(f"/users/{staff_user['id']}", headers={"X-User-ID": admin_user['id'], "X-User-Role": "admin"})


# --- Tes untuk Endpoint Create ---
def test_create_user_success():
    """Tes membuat user baru (endpoint publik)."""
    response = client.post("/users/", json={
        "username": "newuser", "email": "new@user.com",
        "password": "NewPassword1@", "role": "staff"
    })
    assert response.status_code == 201
    assert response.json()["data"]["username"] == "newuser"

def test_create_user_duplicate_username_fail(setup_users):
    """Tes gagal membuat user dengan username yang sudah ada."""
    response = client.post("/users/", json={
        "username": "testadmin", "email": "another@email.com", # username 'testadmin' sudah ada
        "password": "Password123@", "role": "admin"
    })
    assert response.status_code == 400


# --- Tes untuk Endpoint Read All Users ---
def test_read_all_users_as_admin_success(setup_users):
    """Tes admin berhasil melihat semua user."""
    admin_user = setup_users["admin"]
    headers = {"X-User-ID": admin_user["id"], "X-User-Role": "admin"}
    response = client.get("/users/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()["data"]) > 0

def test_read_all_users_as_staff_forbidden(setup_users):
    """Tes staff gagal melihat semua user."""
    staff_user = setup_users["staff"]
    headers = {"X-User-ID": staff_user["id"], "X-User-Role": "staff"}
    response = client.get("/users/", headers=headers)
    assert response.status_code == 403


# --- Tes untuk Endpoint Read Single User ---
def test_read_own_user_as_staff_success(setup_users):
    """Tes staff berhasil melihat profilnya sendiri."""
    staff_user = setup_users["staff"]
    headers = {"X-User-ID": staff_user["id"], "X-User-Role": "staff"}
    response = client.get(f"/users/{staff_user['id']}", headers=headers)
    assert response.status_code == 200
    assert response.json()["data"]["id"] == staff_user["id"]

def test_read_other_user_as_staff_forbidden(setup_users):
    """Tes staff gagal melihat profil user lain."""
    admin_user = setup_users["admin"]
    staff_user = setup_users["staff"]
    headers = {"X-User-ID": staff_user["id"], "X-User-Role": "staff"}
    response = client.get(f"/users/{admin_user['id']}", headers=headers) # Staff coba lihat admin
    assert response.status_code == 403

def test_read_other_user_as_admin_success(setup_users):
    """Tes admin berhasil melihat profil user lain."""
    admin_user = setup_users["admin"]
    staff_user = setup_users["staff"]
    headers = {"X-User-ID": admin_user["id"], "X-User-Role": "admin"}
    response = client.get(f"/users/{staff_user['id']}", headers=headers) # Admin lihat staff
    assert response.status_code == 200
    assert response.json()["data"]["id"] == staff_user["id"]


# --- Tes untuk Endpoint Delete User ---
def test_delete_user_as_staff_forbidden(setup_users):
    """Tes staff gagal menghapus user."""
    admin_user = setup_users["admin"]
    staff_user = setup_users["staff"]
    headers = {"X-User-ID": staff_user["id"], "X-User-Role": "staff"}
    response = client.delete(f"/users/{admin_user['id']}", headers=headers)
    assert response.status_code == 403

def test_delete_user_as_admin_success(setup_users):
    """Tes admin berhasil menghapus user."""
    # Buat user baru khusus untuk dihapus agar tidak mengganggu tes lain
    user_to_delete_res = client.post("/users/", json={
        "username": "todelete", "email": "delete@me.com", "password": "DeleteMe1@", "role": "staff"
    })
    user_to_delete_id = user_to_delete_res.json()["data"]["id"]
    
    admin_user = setup_users["admin"]
    headers = {"X-User-ID": admin_user["id"], "X-User-Role": "admin"}
    response = client.delete(f"/users/{user_to_delete_id}", headers=headers)
    assert response.status_code == 200

    # Pastikan user tersebut benar-benar hilang
    response_check = client.get(f"/users/{user_to_delete_id}", headers=headers)
    assert response_check.status_code == 404