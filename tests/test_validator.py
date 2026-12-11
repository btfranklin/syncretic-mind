from contextlib import ExitStack
import hashlib
import io
import json
from pathlib import Path
import runpy
import tarfile
import tempfile
import unittest
from unittest.mock import patch


COMMAND = Path(__file__).resolve().parents[1] / "tools/syncretic-mind"
install = runpy.run_path(str(COMMAND))["install_validator"]


class ValidatorDownloadTest(unittest.TestCase):
    def test_checksum_before_install(self):
        archive = io.BytesIO()
        executable = b"#!/bin/sh\nexit 0\n"
        with tarfile.open(fileobj=archive, mode="w:gz") as package:
            member = tarfile.TarInfo("release/perfect-doc")
            member.size = len(executable)
            package.addfile(member, io.BytesIO(executable))
        data = archive.getvalue()
        for valid in (False, True):
            with self.subTest(valid=valid), tempfile.TemporaryDirectory() as temp:
                repo = Path(temp)
                (repo / ".git").mkdir()
                digest = hashlib.sha256(data).hexdigest() if valid else "0" * 64
                release = {"assets": [{
                    "name": "perfect-doc-1-x86_64-unknown-linux-gnu.tar.gz",
                    "browser_download_url": "https://example.invalid/archive",
                    "digest": "sha256:" + digest,
                }]}
                responses = iter([io.BytesIO(json.dumps(release).encode()), io.BytesIO(data)])
                binary = repo / ".git/syncretic-tools/perfect-doc"
                def download(url, timeout):
                    return next(responses)

                with ExitStack() as mocks:
                    mocks.enter_context(patch("shutil.which", return_value=None))
                    mocks.enter_context(patch("platform.system", return_value="Linux"))
                    mocks.enter_context(patch("platform.machine", return_value="x86_64"))
                    mocks.enter_context(patch.dict(install.__globals__, urlopen=download))
                    if valid:
                        install(repo)
                        self.assertEqual(binary.read_bytes(), executable)
                    else:
                        with self.assertRaisesRegex(ValueError, "checksum"):
                            install(repo)
                        self.assertFalse(binary.exists())
