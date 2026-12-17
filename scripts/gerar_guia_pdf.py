"""Gera o PDF do Guia Gratuito adaptado ao público de Portugal (sem moeda fixa em R$ e com termos locais).

Uso:
    .venv/bin/python scripts/gerar_guia_pdf.py
Saída:
    fontes/Guia_Gratuito_Introducao_Alimentar_Bebes.pdf
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = json.loads((RAIZ / "config.json").read_text())

HTML = f"""<!DOCTYPE html>
<html lang="pt">
<head>
<meta charset="utf-8">
<style>
  @page {{ size: A4; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: {CONFIG["cores"]["creme"]};
    color: {CONFIG["cores"]["texto"]};
    line-height: 1.45;
  }}
  .pagina {{
    width: 210mm;
    min-height: 297mm;
    padding: 0 18mm 18mm;
    page-break-after: always;
    position: relative;
    background: {CONFIG["cores"]["creme"]};
  }}
  .pagina:last-child {{ page-break-after: auto; }}
  .capa-topo {{
    background: {CONFIG["cores"]["terracota"]};
    color: #fff;
    margin: 0 -18mm 20px;
    padding: 28px 18mm 26px;
    text-align: center;
  }}
  .pill {{
    display: inline-block;
    background: {CONFIG["cores"]["amarelo"]};
    color: {CONFIG["cores"]["texto"]};
    font-size: 10px;
    font-weight: 800;
    padding: 4px 12px;
    border-radius: 999px;
    letter-spacing: 0.8px;
    margin-bottom: 10px;
  }}
  .capa-topo h1 {{ font-size: 26px; font-weight: 900; margin-bottom: 8px; }}
  .capa-topo p {{ font-size: 13px; opacity: .95; max-width: 480px; margin: 0 auto; }}
  .intro {{
    background: {CONFIG["cores"]["areia"]};
    border-radius: 12px;
    padding: 16px 20px;
    font-size: 12.5px;
    margin-bottom: 22px;
  }}
  h2.sec {{
    font-size: 17px;
    font-weight: 800;
    color: {CONFIG["cores"]["terracota"]};
    border-left: 4px solid {CONFIG["cores"]["terracota"]};
    padding-left: 10px;
    margin: 18px 0 12px;
  }}
  h2.sec.verde {{ color: {CONFIG["cores"]["verde"]}; border-left-color: {CONFIG["cores"]["verde"]}; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    background: #fff;
    border-radius: 10px;
    overflow: hidden;
    font-size: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,.04);
  }}
  th {{
    background: {CONFIG["cores"]["verde"]};
    color: #fff;
    text-align: left;
    padding: 10px 14px;
    font-size: 12px;
  }}
  td {{
    padding: 10px 14px;
    border-bottom: 1px solid {CONFIG["cores"]["areia"]};
    vertical-align: top;
  }}
  td:first-child {{ font-weight: 700; width: 32%; }}
  .card {{
    background: #fff;
    border: 1px solid {CONFIG["cores"]["areia"]};
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 14px;
  }}
  .tag {{
    font-size: 9.5px;
    font-weight: 800;
    color: {CONFIG["cores"]["verde"]};
    letter-spacing: 0.6px;
    margin-bottom: 4px;
  }}
  .card h3 {{ font-size: 14.5px; font-weight: 800; margin-bottom: 8px; }}
  .card p {{ font-size: 11.5px; margin-bottom: 6px; }}
  .dica-pratica {{
    background: #edf5ef;
    border-radius: 8px;
    padding: 7px 12px;
    font-size: 11px;
    margin-top: 6px;
  }}
  .lista-check {{
    padding-left: 18px;
    font-size: 12px;
    margin-bottom: 22px;
  }}
  .lista-check li {{ margin-bottom: 8px; }}
  .oferta {{
    background: #f6e7d4;
    border: 2px solid {CONFIG["cores"]["amarelo"]};
    border-radius: 14px;
    padding: 22px 24px;
    text-align: center;
    margin-top: 18px;
  }}
  .oferta h3 {{ font-size: 17px; font-weight: 900; margin-bottom: 10px; }}
  .oferta p {{ font-size: 12px; margin-bottom: 16px; }}
  .btn {{
    display: inline-block;
    background: {CONFIG["cores"]["verde"]};
    color: #fff;
    text-decoration: none;
    font-weight: 800;
    font-size: 13px;
    padding: 13px 28px;
    border-radius: 8px;
    margin-bottom: 12px;
  }}
  .link-sec {{
    display: block;
    color: {CONFIG["cores"]["terracota"]};
    font-size: 11.5px;
    font-weight: 700;
    margin-bottom: 8px;
  }}
  .nota {{ font-size: 10px; color: #7a6a60; }}
  .rodape-pag {{
    position: absolute;
    bottom: 10mm;
    left: 18mm;
    right: 18mm;
    text-align: center;
    font-size: 10px;
    color: #8a7a70;
  }}
  .pt-top {{ padding-top: 16mm; }}
</style>
</head>
<body>

<div class="pagina">
  <div class="capa-topo">
    <div class="pill">GUIA GRATUITO • A PARTIR DE 6 MESES</div>
    <h1>Primeiras Mordidas Sem Estresse</h1>
    <p>Receitas rápidas, cortes seguros e o passo a passo para montar pratinhos nutritivos no dia a dia do seu bebé.</p>
  </div>

  <div class="intro">
    <strong>Olá, mamãe!</strong> Começar a introdução alimentar não precisa ser complicado nem gerar insegurança na hora das refeições. Reunimos neste guia gratuito 5 preparações práticas sem açúcar e sem sal, além das regras essenciais de textura e congelamento para facilitar a sua rotina.
  </div>

  <h2 class="sec">1. Como Montar um Pratinho Equilibrado</h2>
  <p style="font-size:12px;margin-bottom:12px;">Para garantir todos os nutrientes que o bebé precisa a partir dos 6 meses, combine sempre um alimento de cada grupo abaixo no almoço e no jantar:</p>

  <table>
    <thead><tr><th>Grupo Alimentar</th><th>Exemplos Práticos para Variar</th></tr></thead>
    <tbody>
      <tr><td>Hidratos de Carbono / Raízes</td><td>Arroz bem cozido, batata-doce, batata, inhame ou massa infantil.</td></tr>
      <tr><td>Leguminosas</td><td>Feijão (manteiga, preto ou fradinho), lentilha, grão-de-bico ou ervilha bem cozidos e amassados.</td></tr>
      <tr><td>Proteínas</td><td>Frango desfiado húmido, carne picada ou desfiada, peixe sem espinhas ou ovo bem cozido.</td></tr>
      <tr><td>Legumes e Verduras</td><td>Abóbora, cenoura, courgette (abobrinha), brócolos, couve-flor e espinafres cozidos ao vapor.</td></tr>
    </tbody>
  </table>

  <div class="rodape-pag">Guia Prático de Introdução Alimentar • Página 1</div>
</div>

<div class="pagina pt-top">
  <h2 class="sec verde" style="margin-top:0;">2. 5 Receitas Rápidas e Nutritivas</h2>

  <div class="card">
    <div class="tag">PEQUENO-ALMOÇO OU LANCHE • +6 MESES • SEM AÇÚCAR</div>
    <h3>1. Panquequinha Macia de Banana e Aveia</h3>
    <p><strong>Ingredientes:</strong> 1 banana madura amassada, 1 ovo inteiro e 2 colheres (sopa) de aveia em flocos finos.</p>
    <p><strong>Preparo:</strong> Misture todos os ingredientes com um garfo até formar uma massa homogénea. Unte ligeiramente uma frigideira antiaderente com azeite ou óleo de coco, coloque pequenas porções em lume brando e doure dos dois lados.</p>
    <div class="dica-pratica"><strong>Dica prática:</strong> Corte em tiras da largura de um dedo para facilitar a pega do bebé.</div>
  </div>

  <div class="card">
    <div class="tag">ALMOÇO COMPLETO • +6 MESES • RICO EM FERRO</div>
    <h3>2. Puré Rústico de Batata-Doce com Frango e Brócolos</h3>
    <p><strong>Ingredientes:</strong> 1 batata-doce média, 50 g de peito de frango cozido e bem desfiado, 2 floretes de brócolos e 1 fio de azeite virgem extra.</p>
    <p><strong>Preparo:</strong> Cozinhe a batata-doce e os brócolos ao vapor até ficarem bem macios. Amasse a batata-doce apenas com o garfo (evite a varinha mágica/liquidificador para estimular a mastigação), pique os floretes de brócolos e sirva ao lado do frango regado com o caldo da cozedura.</p>
    <div class="dica-pratica"><strong>Dica prática:</strong> Sirva os alimentos separados no prato para o bebé reconhecer cada cor e sabor.</div>
  </div>

  <div class="card">
    <div class="tag">LANCHE RECONFORTANTE • +6 MESES • ALÍVIO PARA GENGIVA</div>
    <h3>3. Puré de Maçã com Infusão de Camomila</h3>
    <p><strong>Ingredientes:</strong> 1 maçã doce sem sementes e 1 colher (sopa) de flores secas de camomila.</p>
    <p><strong>Preparo:</strong> Cozinhe a maçã picada em pouca água até amolecer. Desligue o lume, adicione a camomila e abafe por 5 minutos. Retire a maçã, descarte a casca e amasse com o garfo.</p>
    <div class="dica-pratica"><strong>Dica prática:</strong> Pode servir morninho nos dias frios ou fresco quando os dentinhos estão a nascer.</div>
  </div>

  <div class="card">
    <div class="tag">JANTAR NUTRITIVO • +9 MESES • ASSADO NA AIRFRYER</div>
    <h3>4. Bolinho Assado de Arroz com Cenoura</h3>
    <p><strong>Ingredientes:</strong> 1/2 chávena de arroz já cozido, 1 ovo, 1/2 cenoura ralada fina, 2 colheres (sopa) de farinha de aveia e salsa picada.</p>
    <p><strong>Preparo:</strong> Amasse ligeiramente o arroz, incorpore os restantes ingredientes, molde pequenos bolinhos e leve à Airfryer ou forno pré-aquecido a 180 °C por cerca de 12 a 15 minutos até dourar.</p>
    <div class="dica-pratica"><strong>Dica prática:</strong> Pode ser congelado já assado por até 30 dias e aquecido na hora de servir.</div>
  </div>

  <div class="rodape-pag">Guia Prático de Introdução Alimentar • Página 2</div>
</div>

<div class="pagina pt-top">
  <div class="card">
    <div class="tag">LANCHE RÁPIDO • +9 MESES • SEM LEITE E SEM TRIGO</div>
    <h3>5. Bolachinha de Laranja e Coco</h3>
    <p><strong>Ingredientes:</strong> Sumo de 1 laranja doce, 3 colheres (sopa) de farelo de aveia, 2 colheres (sopa) de coco ralado sem açúcar e 2 colheres (sopa) de uvas-passas bem picadinhas.</p>
    <p><strong>Preparo:</strong> Misture todos os ingredientes até dar liga, molde discos finos num tabuleiro forrado com papel vegetal e leve ao forno a 180 °C por cerca de 10 minutos.</p>
    <div class="dica-pratica"><strong>Dica prática:</strong> Ótima alternativa saudável para levar na bolsa em passeios.</div>
  </div>

  <h2 class="sec">3. Checklist de Congelamento Seguro</h2>
  <ul class="lista-check">
    <li><strong>Porções individuais:</strong> Armazene em frascos de vidro pequenos ou formas de gelo de silicone para descongelar apenas o que o bebé vai consumir na refeição.</li>
    <li><strong>Etiqueta obrigatória:</strong> Anote sempre o nome do preparo e a data (validade média de 30 dias no congelador).</li>
    <li><strong>Descongelamento correto:</strong> Transfira do congelador para o frigorífico na noite anterior ou aqueça diretamente ao vapor/tacho em lume brando. Nunca recongele um alimento já descongelado.</li>
  </ul>

  <div class="oferta">
    <h3>Quer ter acesso a 337 Receitas Testadas + 5 Bónus Exclusivos?</h3>
    <p>Não fique mais sem ideias na hora de preparar as refeições do seu bebé. No pacote completo <strong>Crescendo Saudável</strong>, recebe receitas divididas por idade (a partir de 6 meses), guia de cortes seguros, guia de alergénios e cardápios prontos.</p>
    <a class="btn" href="{CONFIG["link_checkout"]}">QUERO GARANTIR O PACOTE COMPLETO COM DESCONTO</a>
    <a class="link-sec" href="{CONFIG["link_vendas"]}">Prefere ver todos os detalhes e bónus antes? Clique aqui para conhecer</a>
    <div class="nota">Acesso imediato no telemóvel ou computador • Oferta promocional por tempo limitado</div>
  </div>

  <div class="rodape-pag">Guia Prático de Introdução Alimentar • Página 3</div>
</div>

</body>
</html>
"""

def main():
    destino = RAIZ / "fontes" / "Guia_Gratuito_Introducao_Alimentar_Bebes.pdf"
    tmp = RAIZ / "fontes" / "_guia_tmp.html"
    tmp.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CONFIG["chrome"])
        pg = nav.new_page()
        pg.goto(tmp.as_uri())
        pg.pdf(path=str(destino), format="A4", print_background=True)
        nav.close()
    tmp.unlink(missing_ok=True)
    print(f"✓ PDF atualizado gerado em: {destino}")

if __name__ == "__main__":
    main()
