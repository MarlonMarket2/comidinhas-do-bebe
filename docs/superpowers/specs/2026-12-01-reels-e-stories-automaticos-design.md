# Design Doc: Reels e Stories Automáticos (@comidinhasdobebe.dicas)

**Data:** 2026-12-01  
**Status:** Proposto (Aguardando aprovação)  
**Autor:** Antigravity & Marlon  

---

## 1. Intenção e Objetivo (O "Porquê")
Atualmente, o perfil `@comidinhasdobebe.dicas` publica apenas carrosséis estáticos. Em contas novas, o algoritmo do Instagram limita o alcance de carrosséis aos poucos seguidores existentes (2–3 contas). Para romper essa bolha e atrair mães novas organicamente (Topo de Funil) além de gerar confiança em quem visita o perfil (Meio/Fundo de Funil), precisamos automatizar dois formatos complementares:
1. **Reels curtos (Abordagem A — 100% automático):** Vídeos verticais (9:16, ~10s) gerados via `ffmpeg` a partir dos slides de carrosséis aprovados, com trilha instrumental calma embutida, publicados pela Graph API (`media_type="REELS"`).
2. **Stories de Prova Social:** Imagens 9:16 geradas com a identidade visual do perfil enquadrando os depoimentos reais de mães (fornecidos no material do produtor), publicadas via API (`scripts/publicar_story.py`).

---

## 2. Metas, Não-Metas e Anti-Metas

### Metas (Goals)
- **`scripts/gerar_reel.py`:** Converter os 5 slides (`1080x1350`) de qualquer post em um vídeo vertical `reel.mp4` (`1080x1920`, H.264 + AAC, ~10 segundos, transições suaves) usando `ffmpeg` local e fundo na cor creme oficial (`#FBF6EE`).
- **Áudio livre de direitos:** Suportar trilha instrumental calma em `assets/audio-reel.mp3` (ou gerar faixa ambiente suave/silenciosa via `ffmpeg` se não houver arquivo) para que o vídeo seja aceito pela API de Reels sem depender de música comercial.
- **Publicação de Reels na API:** Adicionar `publicar_reel(user_id, url_video, legenda)` em `scripts/instagram.py` (`media_type="REELS"`) e suportar `"tipo": "reel"` em `scripts/publicar.py`.
- **Stories de Depoimentos (`templates/story_depoimento.html` + `scripts/render_stories.py`):** Gerar imagens `1080x1920` prontas para publicação em Stories a partir de prints de depoimentos locais (em `fontes/depoimentos/`), com selo superior e CTA para o link da bio.
- **Publicação de Stories:** Reaproveitar `scripts/publicar_story.py` já existente no projeto.

### Não-Metas (Non-Goals)
- Não buscará músicas comerciais da biblioteca do Instagram (a API oficial da Meta não permite selecionar áudios comerciais).
- Não gravará nem editará vídeos filmados em câmera (foco em animação limpa dos próprios slides do projeto).
- Não subirá prints de depoimentos brutos sem proteção/enquadramento da identidade visual do canal.

### Anti-Metas (Anti-Goals)
- Não quebrar o fluxo atual de publicação de carrosséis em `scripts/publicar.py` e `.github/workflows/publicar.yml`.
- Não exceder os limites de tamanho/duração da Graph API do Instagram para Reels (`H.264`, `AAC`, `<= 60s`, URL pública acessível).

---

## 3. Restrições (Constraints)
- `ffmpeg` local (v8.1.1 já instalado em `/opt/homebrew/bin/ffmpeg`) gera o `.mp4` antes do `git push`, pois o GitHub Actions apenas publica o arquivo já hospedado via `midia_base_url`.
- Os depoimentos originais ficam em `fontes/` (fora do Git por serem material do produtor), enquanto apenas as artes finais geradas em `saida/stories/` são enviadas ao GitHub para publicação pela API.
- Manter a regra de segurança de conteúdo e não citar o nome do produtor nas artes.

---

## 4. Abordagem Escolhida (Abordagem A — 100% Automática)
- **Decisão do usuário:** Abordagem A (publicação automática pelo GitHub Actions, sem necessidade de subir vídeo manualmente no celular).
- **Trade-off aceito:** A trilha será um áudio instrumental livre de direitos embutido no `.mp4` (em vez de áudios virais comerciais), priorizando consistência e zero trabalho manual diário.

---

## 5. Arquitetura da Solução

### Componentes:
1. **`scripts/instagram.py`:**
   - Nova função `publicar_reel(user_id: str, url_video: str, legenda: str) -> str` usando `media_type="REELS"` e `video_url=url_video`.
2. **`scripts/gerar_reel.py`:**
   - CLI: `.venv/bin/python scripts/gerar_reel.py saida/<semana>/<post>`
   - Lê `01.jpg`..`05.jpg`, aplica escala/centralização para `1080x1920` com fundo `#FBF6EE`, cria transições suaves (`fade`/`xfade`), embute áudio se disponível e salva `reel.mp4` na mesma pasta do post.
3. **`scripts/publicar.py`:**
   - Quando `post["tipo"] == "reel"`, procura `reel.mp4` na pasta de saída do post, valida a URL pública (`video/mp4`) e chama `ig.publicar_reel(...)`.
4. **`templates/story_depoimento.html` + `scripts/render_stories.py`:**
   - Renderiza imagens `1080x1920` via Chrome Headless (mesmo motor de `scripts/render.py`) a partir de uma pasta de imagens de depoimentos, salvando em `saida/stories/`.

---

## 6. O que fica a cargo do construtor
- Ajuste fino da duração por slide (~2,2s cada, total ~10s) e parâmetros de encoding (`-pix_fmt yuv420p -movflags +faststart`) para compatibilidade máxima com a API da Meta.
- Criação de testes unitários para validação de argumentos, detecção de `reel.mp4` em `publicar.py` e chamada mockada de `publicar_reel`.
