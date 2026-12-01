import tempfile
import unittest
from pathlib import Path

from app import create_app
import seed


class SeedLoginTest(unittest.TestCase):
    def test_advertised_demo_credentials_can_log_in(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "food_bank.db"
            seed.seed(db_path)
            client = create_app(db_path).test_client()

            for username, password, role in (
                ("staff", "demo123", "staff"),
                ("admin", "admin123", "admin"),
            ):
                with self.subTest(username=username):
                    response = client.post(
                        "/api/login",
                        json={"username": username, "password": password},
                    )
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.get_json()["role"], role)


if __name__ == "__main__":
    unittest.main()
