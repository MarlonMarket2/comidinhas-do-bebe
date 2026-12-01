"""Converte os slides de um carrossel (01.jpg..05.jpg) em um vídeo vertical 9:16 (reel.mp4).

Uso:
    .venv/bin/python scripts/gerar_reel.py saida/2026-11-23/02-panqueca-de-banana
    .venv/bin/python scripts/gerar_reel.py saida/2026-11-23/02-panqueca-de-banana --audio assets/audio-reel.mp3
"""
import argparse
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def coletar_imagens(pasta: Path) -> list[Path]:
    """Retorna os arquivos .jpg ordenados da pasta do post."""
    return sorted(p for p in pasta.iterdir() if p.is_file() and p.suffix.lower() in (".jpg", ".jpeg"))


def montar_comando_ffmpeg(
    imagens: list[Path],
    saida: Path,
    audio: Path | None = None,
    duracao_slide: float = 2.2,
    transicao: float = 0.3,
) -> list[str]:
    """Monta a linha de comando do ffmpeg para gerar reel.mp4 (1080x1920, H.264 + AAC)."""
    if not imagens:
        raise ValueError("Nenhuma imagem informada para gerar o Reel.")

    n = len(imagens)
    duracao_total = n * duracao_slide - max(0, n - 1) * transicao

    cmd = ["ffmpeg", "-y"]
    for img in imagens:
        cmd.extend(["-loop", "1", "-t", f"{duracao_slide:.2f}", "-i", str(img)])

    if audio is not None:
        cmd.extend(["-stream_loop", "-1", "-t", f"{duracao_total:.2f}", "-i", str(audio)])
    else:
        cmd.extend([
            "-f", "lavfi", "-t", f"{duracao_total:.2f}",
            "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        ])

    filtros = []
    for i in range(n):
        filtros.append(
            f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=decrease,"
            f"pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=#FBF6EE,"
            f"setsar=1,fps=30,format=yuv420p[v{i}]"
        )

    if n == 1:
        v_final = "[v0]"
    else:
        atual = "[v0]"
        for k in range(1, n):
            offset = k * (duracao_slide - transicao)
            prox_label = "[vout]" if k == n - 1 else f"[vx{k}]"
            filtros.append(
                f"{atual}[v{k}]xfade=transition=fade:duration={transicao:.2f}:offset={offset:.2f}{prox_label}"
            )
            atual = prox_label
        v_final = "[vout]"

    audio_idx = n
    cmd.extend([
        "-filter_complex", ";".join(filtros),
        "-map", v_final,
        "-map", f"{audio_idx}:a",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "22",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-movflags", "+faststart",
        str(saida),
    ])
    return cmd


def gerar_reel(pasta_post: Path, audio: Path | None = None, duracao_slide: float = 2.2) -> Path:
    """Gera reel.mp4 dentro da pasta de saída do post."""
    pasta = pasta_post.resolve()
    imagens = coletar_imagens(pasta)
    if not imagens:
        raise SystemExit(f"Nenhuma imagem encontrada em {pasta}")

    if audio is None:
        padrao_audio = RAIZ / "assets" / "audio-reel.mp3"
        if padrao_audio.exists():
            audio = padrao_audio

    saida = pasta / "reel.mp4"
    cmd = montar_comando_ffmpeg(imagens, saida, audio=audio, duracao_slide=duracao_slide)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit(f"Erro no ffmpeg:\n{proc.stderr}")
    return saida


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Gera reel.mp4 (9:16) a partir dos slides de um post")
    ap.add_argument("pasta", help="Pasta do post em saida/ (ex.: saida/2026-11-23/02-panqueca-de-banana)")
    ap.add_argument("--audio", default="", help="Caminho opcional de áudio MP3/AAC")
    ap.add_argument("--duracao", type=float, default=2.2, help="Segundos por slide (padrão: 2.2)")
    args = ap.parse_args()

    pasta_alvo = Path(args.pasta)
    if not pasta_alvo.is_absolute():
        pasta_alvo = RAIZ / pasta_alvo

    audio_alvo = Path(args.audio) if args.audio else None
    if audio_alvo and not audio_alvo.is_absolute():
        audio_alvo = RAIZ / audio_alvo

    vid = gerar_reel(pasta_alvo, audio=audio_alvo, duracao_slide=args.duracao)
    print(f"✓ Reel gerado: {vid}")
