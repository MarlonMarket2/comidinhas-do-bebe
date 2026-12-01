import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import gerar_reel


class TestGerarReel(unittest.TestCase):
    def test_montar_comando_ffmpeg_sem_audio_usa_anullsrc(self):
        imgs = [Path(f"0{i}.jpg") for i in range(1, 6)]
        cmd = gerar_reel.montar_comando_ffmpeg(
            imagens=imgs,
            saida=Path("reel.mp4"),
            audio=None,
            duracao_slide=2.2,
            transicao=0.3,
        )
        cmd_str = " ".join(cmd)
        self.assertIn("1080:1920", cmd_str)
        self.assertIn("FBF6EE", cmd_str)
        self.assertIn("anullsrc", cmd_str)
        self.assertIn("libx264", cmd_str)
        self.assertIn("yuv420p", cmd_str)
        self.assertIn("reel.mp4", cmd[-1])

    def test_montar_comando_ffmpeg_com_audio_usa_arquivo(self):
        imgs = [Path(f"0{i}.jpg") for i in range(1, 4)]
        cmd = gerar_reel.montar_comando_ffmpeg(
            imagens=imgs,
            saida=Path("reel.mp4"),
            audio=Path("assets/audio-reel.mp3"),
        )
        cmd_str = " ".join(cmd)
        self.assertIn("assets/audio-reel.mp3", cmd_str)
        self.assertNotIn("anullsrc", cmd_str)

    def test_coletar_imagens_ordena_e_ignora_outros(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "02.jpg").write_bytes(b"2")
            (p / "01.jpg").write_bytes(b"1")
            (p / "reel.mp4").write_bytes(b"v")
            imgs = gerar_reel.coletar_imagens(p)
            self.assertEqual([i.name for i in imgs], ["01.jpg", "02.jpg"])


if __name__ == "__main__":
    unittest.main()
