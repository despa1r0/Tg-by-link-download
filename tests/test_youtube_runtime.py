import shutil
import unittest

import yt_dlp
from yt_dlp.utils._jsruntime import DenoJsRuntime


class YouTubeChallengeRuntimeTests(unittest.TestCase):
    """YouTube Shorts expose only thumbnails unless yt-dlp can solve the
    player's JavaScript challenge, which needs both the solver scripts
    (yt-dlp-ejs) and a JavaScript runtime (deno)."""

    def test_challenge_solver_scripts_are_installed(self):
        import yt_dlp_ejs  # noqa: F401

    def test_deno_runtime_is_available_to_yt_dlp(self):
        self.assertIsNotNone(shutil.which("deno"), "deno is not on PATH")
        runtime = DenoJsRuntime()
        self.assertIsNotNone(runtime.info, "yt-dlp cannot use the deno runtime")

    def test_default_options_enable_deno(self):
        with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
            self.assertIn("deno", ydl._js_runtimes)
            self.assertIsNotNone(ydl._js_runtimes["deno"].info)


if __name__ == "__main__":
    unittest.main()
