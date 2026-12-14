import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from scripts import instagram as ig
from scripts import publicar


class TestPublicarReel(unittest.TestCase):
    @patch("scripts.instagram.esperar_container")
    @patch("scripts.instagram.post")
    def test_publicar_reel_chama_api_corretamente(self, mock_post, mock_esperar):
        mock_post.side_effect = [
            {"id": "cid_reel_123"},
            {"id": "mid_reel_456"},
        ]

        mid = ig.publicar_reel("uid_1", "https://exemplo.com/reel.mp4", "Legenda teste")

        self.assertEqual(mid, "mid_reel_456")
        mock_post.assert_any_call(
            "uid_1/media",
            video_url="https://exemplo.com/reel.mp4",
            media_type="REELS",
            caption="Legenda teste",
        )
        mock_esperar.assert_called_once_with("cid_reel_123", limite_s=300)
        mock_post.assert_any_call("uid_1/media_publish", creation_id="cid_reel_123")

    @patch("urllib.request.urlopen")
    def test_checar_url_aceita_video_mp4(self, mock_urlopen):
        resp = MagicMock()
        resp.status = 200
        resp.headers = {"Content-Type": "video/mp4"}
        mock_urlopen.return_value.__enter__.return_value = resp

        self.assertTrue(publicar.checar_url("https://exemplo.com/reel.mp4"))

    @patch("urllib.request.urlopen")
    def test_checar_url_aceita_octet_stream_do_github(self, mock_urlopen):
        resp = MagicMock()
        resp.status = 200
        resp.headers = {"Content-Type": "application/octet-stream"}
        mock_urlopen.return_value.__enter__.return_value = resp

        self.assertTrue(publicar.checar_url("https://raw.githubusercontent.com/u/r/main/reel.mp4"))

    @patch("scripts.publicar.ig")
    @patch("scripts.publicar.checar_url", return_value=True)
    def test_publicar_post_tipo_reel(self, mock_checar, mock_ig):
        mock_ig.eu.return_value = {"user_id": "uid_1", "username": "comidinhasdobebe.dicas"}
        mock_ig.get.return_value = {"data": []}
        mock_ig.publicar_reel.return_value = "mid_999"
        mock_ig.permalink.return_value = "https://www.instagram.com/reel/XYZ/"

        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            post_dir = raiz / "conteudo" / "2026-12-07"
            post_dir.mkdir(parents=True)
            saida_dir = raiz / "saida" / "2026-12-07" / "01-teste"
            saida_dir.mkdir(parents=True)
            (saida_dir / "reel.mp4").write_bytes(b"fake mp4")

            arq = post_dir / "01-teste.json"
            arq.write_text(json.dumps({
                "data": "2026-12-01",
                "hora": "08:00",
                "tipo": "reel",
                "pilar": "receita",
                "status": "aprovado",
                "legenda": "Receita rápida",
                "hashtags": ["#bebe"],
            }))

            with patch.object(publicar, "RAIZ", raiz), \
                 patch.object(publicar, "CONFIG", {**publicar.CONFIG, "midia_base_url": "https://cdn.exemplo.com"}), \
                 patch("sys.argv", ["publicar.py", "--agora", "01-teste"]):
                publicar.main()

            salvo = json.loads(arq.read_text())
            self.assertEqual(salvo["status"], "publicado")
            self.assertEqual(salvo["ig_media_id"], "mid_999")
            mock_ig.publicar_reel.assert_called_once()


if __name__ == "__main__":
    unittest.main()
