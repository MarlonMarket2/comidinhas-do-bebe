# Reels e Stories Automáticos Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implementar geração e publicação automática de Reels (`scripts/gerar_reel.py`, `scripts/instagram.py`, `scripts/publicar.py`) e renderização de Stories de prova social (`templates/story_depoimento.html`, `scripts/render_stories.py`).

---

## Proposed Changes

### 1. `scripts/instagram.py` & `scripts/publicar.py` + `tests/test_publicar_reel.py`
- Adicionar `publicar_reel(user_id, url_video, legenda)` em `scripts/instagram.py` usando `media_type="REELS"` e `video_url`.
- Atualizar `checar_url` em `scripts/publicar.py` para aceitar `"video"` no `Content-Type` além de `"image"`.
- Suportar `"tipo": "reel"` em `scripts/publicar.py` procurando `reel.mp4` em `saida/<semana>/<post>/reel.mp4` e chamando `ig.publicar_reel(...)`.

### 2. `scripts/gerar_reel.py` + `tests/test_gerar_reel.py`
- Criar script que lê `01.jpg`..`05.jpg` de uma pasta de saída de carrossel e monta um vídeo vertical `1080x1920` (`reel.mp4`, ~10s, H.264 + AAC, `yuv420p`, `+faststart`, fundo `#FBF6EE`) com `ffmpeg`.
- Suportar trilha opcional `assets/audio-reel.mp3` (ou áudio silencioso AAC gerado via `anullsrc` caso não exista arquivo de áudio).

### 3. `templates/story_depoimento.html` & `scripts/render_stories.py`
- Criar template HTML/CSS `1080x1920` com a identidade do `@comidinhasdobebe.dicas` para enquadrar prints de depoimentos.
- Criar `scripts/render_stories.py` usando o mesmo fluxo de Chrome Headless de `scripts/render.py` para gerar os JPGs em `saida/stories/`.

---

## Tasks

### Task 1: Suporte a Reels na API e no Publicador
**Files:**
- `tests/test_publicar_reel.py`
- `scripts/instagram.py`
- `scripts/publicar.py`

- [ ] **Step 1:** Escrever testes unitários em `tests/test_publicar_reel.py` para `publicar_reel`, `checar_url` com vídeo e fluxo de publicação `"tipo": "reel"` em `publicar.py`.
- [ ] **Step 2:** Rodar `.venv/bin/python -m unittest tests/test_publicar_reel.py` e confirmar falha (RED).
- [ ] **Step 3:** Implementar `publicar_reel` em `scripts/instagram.py` e suporte a `"tipo": "reel"` + validação de `video/` em `scripts/publicar.py`.
- [ ] **Step 4:** Rodar `.venv/bin/python -m unittest discover tests -v` e confirmar aprovação (GREEN).
- [ ] **Step 5:** Commit: `feat(reels): adiciona suporte a publicacao de reels na API e publicar.py`.

---

### Task 2: Gerador de Vídeo Reel via `ffmpeg`
**Files:**
- `tests/test_gerar_reel.py`
- `scripts/gerar_reel.py`

- [ ] **Step 1:** Escrever testes em `tests/test_gerar_reel.py` validando a construção do comando `ffmpeg` e geração real de `reel.mp4` a partir de imagens de teste.
- [ ] **Step 2:** Rodar `.venv/bin/python -m unittest tests/test_gerar_reel.py` e confirmar falha (RED).
- [ ] **Step 3:** Implementar `scripts/gerar_reel.py` gerando `1080x1920` com fundo `#FBF6EE`, transições `xfade` e trilha AAC.
- [ ] **Step 4:** Rodar `.venv/bin/python -m unittest discover tests -v` e gerar um `reel.mp4` real de teste com um post existente (`saida/2026-11-23/02-panqueca-de-banana`).
- [ ] **Step 5:** Commit: `feat(reels): implementa gerador de video vertical via ffmpeg`.

---

### Task 3: Template e Renderizador de Stories de Depoimentos
**Files:**
- `templates/story_depoimento.html`
- `scripts/render_stories.py`

- [ ] **Step 1:** Criar `templates/story_depoimento.html` (1080×1920, paleta do projeto, selo de prova social e CTA para link da bio).
- [ ] **Step 2:** Criar `scripts/render_stories.py` lendo imagens de uma pasta de origem (padrão `fontes/depoimentos`) e renderizando em `saida/stories/*.jpg` via Chrome Headless.
- [ ] **Step 3:** Testar renderização com uma imagem de exemplo e verificar dimensões `1080x1920`.
- [ ] **Step 4:** Commit: `feat(stories): adiciona template e renderizador de stories de depoimentos`.

---

## Verification Plan
```bash
.venv/bin/python -m unittest discover tests -v
.venv/bin/python scripts/gerar_reel.py saida/2026-11-23/02-panqueca-de-banana
ffprobe -v error -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 saida/2026-11-23/02-panqueca-de-banana/reel.mp4
```
