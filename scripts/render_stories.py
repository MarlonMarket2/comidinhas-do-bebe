"""Renderiza prints de depoimentos como Stories 9:16 (1080x1920) com a identidade do perfil.

Uso:
    .venv/bin/python scripts/render_stories.py                      # lê de fontes/depoimentos/
    .venv/bin/python scripts/render_stories.py caminho/das/imagens  # lê de outra pasta
Saída: saida/stories/<nome>.jpg
"""
import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = json.loads((RAIZ / "config.json").read_text())
EXTENSOES = {".jpg", ".jpeg", ".png", ".webp"}


def listar_imagens(origem: Path) -> list[Path]:
    if not origem.exists():
        return []
    return sorted(p for p in origem.iterdir() if p.is_file() and p.suffix.lower() in EXTENSOES)


def renderizar_stories(origem: Path, destino: Path | None = None) -> list[Path]:
    imagens = listar_imagens(origem)
    if not imagens:
        raise SystemExit(f"Nenhuma imagem encontrada em {origem}")

    out = destino or (RAIZ / "saida" / "stories")
    out.mkdir(parents=True, exist_ok=True)

    env = Environment(loader=FileSystemLoader(RAIZ / "templates"), autoescape=True)
    tmpl = env.get_template("story_depoimento.html")

    gerados = []
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CONFIG["chrome"])
        pg = nav.new_page(viewport={"width": 1080, "height": 1920})
        for img in imagens:
            html = tmpl.render(
                img_uri=img.resolve().as_uri(),
                perfil=CONFIG["perfil"],
                cores=CONFIG["cores"],
            )
            tmp = out / "_story_tmp.html"
            tmp.write_text(html, encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_selector("body[data-pronto='1']", timeout=20000)
            alvo = out / f"{img.stem}.jpg"
            pg.screenshot(path=str(alvo), type="jpeg", quality=92)
            tmp.unlink(missing_ok=True)
            gerados.append(alvo)
            print(f"✓ {alvo.name}")
        nav.close()

    return gerados


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Renderiza depoimentos como Stories 1080x1920")
    ap.add_argument("origem", nargs="?", default="fontes/depoimentos", help="Pasta com prints dos depoimentos")
    args = ap.parse_args()

    pasta = Path(args.origem)
    if not pasta.is_absolute():
        pasta = RAIZ / pasta

    renderizar_stories(pasta)
