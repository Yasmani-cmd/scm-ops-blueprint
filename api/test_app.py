import os
from pathlib import Path
import tempfile
import unittest

from api.app import load_config
from db.migrate import run_migrations


class TestScmOpsBlueprint(unittest.TestCase):
    def test_config_contract_fails_when_missing_secret(self):
        old_env = os.environ.copy()
        try:
            os.environ.pop("API_SECRET_KEY", None)
            os.environ["APP_ENV"] = "dev"
            os.environ["APP_PORT"] = "8001"
            os.environ["DB_PATH"] = "./data/test.db"
            with self.assertRaises(RuntimeError):
                load_config()
        finally:
            os.environ.clear()
            os.environ.update(old_env)

    def test_config_contract_succeeds_with_required_vars(self):
        old_env = os.environ.copy()
        try:
            os.environ["APP_ENV"] = "stage"
            os.environ["APP_PORT"] = "8002"
            os.environ["DB_PATH"] = "./data/stage.db"
            os.environ["API_SECRET_KEY"] = "secret-test-123"
            cfg = load_config()
            self.assertEqual(cfg["app_env"], "stage")
            self.assertEqual(cfg["app_port"], 8002)
        finally:
            os.environ.clear()
            os.environ.update(old_env)

    def test_migrations_are_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_file = str(Path(tmp) / "test.db")
            first = run_migrations(db_file)
            second = run_migrations(db_file)
            self.assertEqual(first, ["V1__init.sql", "V2__add_status.sql", "V3__add_notes.sql"])
            self.assertEqual(second, [])


    def test_feature_flag_default_is_true(self):
        old_env = os.environ.copy()
        try:
            os.environ["APP_ENV"] = "prod"
            os.environ["APP_PORT"] = "8003"
            os.environ["DB_PATH"] = "./data/prod.db"
            os.environ["API_SECRET_KEY"] = "secret-prod-999"
            os.environ.pop("FEATURE_AUDIT_LOG", None)
            cfg = load_config()
            self.assertTrue(cfg["feature_audit_log"])
            self.assertTrue(len(cfg["version"]) >= 5)
        finally:
            os.environ.clear()
            os.environ.update(old_env)


if __name__ == "__main__":
    unittest.main()
