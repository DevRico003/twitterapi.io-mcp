"""Environment-loading regressions for the MCP server."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import load_project_environment


class LoadProjectEnvironmentTest(unittest.TestCase):
    """Verify deployment values take precedence over local defaults."""

    def test_keeps_existing_environment_value(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, ".env").write_text("TWITTER_API_KEY=file-key\n")

            with patch.dict(os.environ, {"TWITTER_API_KEY": "runtime-key"}, clear=True):
                load_project_environment(Path(directory))

                self.assertEqual(os.environ["TWITTER_API_KEY"], "runtime-key")

    def test_loads_missing_environment_value(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, ".env").write_text("TWITTER_API_KEY=file-key\n")

            with patch.dict(os.environ, {}, clear=True):
                load_project_environment(Path(directory))

                self.assertEqual(os.environ["TWITTER_API_KEY"], "file-key")


if __name__ == "__main__":
    unittest.main()
