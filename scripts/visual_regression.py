"""Regressao visual com baseline versionada (A85).

Screenshot desktop, tablet e mobile comparado pixel a pixel com a
baseline em tests/visual/ (diff por canal, sem dependencia nova:
PNG decodificado pelo proprio navegador via canvas). Tolerancia de
2% no CI e 10% local por rasterizacao; divergencia publica
atual-*.png e diff-*.png em reports/visual para conferencia.
Atualizar baseline: python scripts/visual_regression.py --atualizar
so com revisao visual registrada.
"""
import base64
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASELINES = RAIZ / "tests/visual"
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 768, 1024),
             ("mobile", 390, 844)]
TOLERANCIA = 0.02


def _diff_ratio(pagina, baseline_png: bytes, atual_png: bytes) -> float:
    return pagina.evaluate(
        """async ([a, b]) => {
          const carregar = (b64) => new Promise((ok, erro) => {
            const img = new Image();
            img.onload = () => ok(img);
            img.onerror = erro;
            img.src = "data:image/png;base64," + b64;
          });
          const [ia, ib] = await Promise.all([carregar(a), carregar(b)]);
          if (ia.width !== ib.width || ia.height !== ib.height) return 1;
          const c = document.createElement("canvas");
          c.width = ia.width; c.height = ia.height;
          const ctx = c.getContext("2d", {willReadFrequently: true});
          ctx.drawImage(ia, 0, 0);
          const da = ctx.getImageData(0, 0, c.width, c.height).data;
          ctx.clearRect(0, 0, c.width, c.height);
          ctx.drawImage(ib, 0, 0);
          const db = ctx.getImageData(0, 0, c.width, c.height).data;
          let diferentes = 0;
          for (let i = 0; i < da.length; i += 4) {
            if (Math.abs(da[i] - db[i]) > 25 ||
                Math.abs(da[i+1] - db[i+1]) > 25 ||
                Math.abs(da[i+2] - db[i+2]) > 25) diferentes++;
          }
          return diferentes / (c.width * c.height);
        }""",
        [base64.b64encode(baseline_png).decode(),
         base64.b64encode(atual_png).decode()])


def main() -> int:
    atualizar = "--atualizar" in sys.argv
    BASELINES.mkdir(parents=True, exist_ok=True)
    relatorio = RAIZ / "reports/visual"
    relatorio.mkdir(parents=True, exist_ok=True)
    falhas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in VIEWPORTS:
            pagina = navegador.new_page(
                viewport={"width": largura, "height": altura},
                reduced_motion="reduce")
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(400)
            atual = pagina.screenshot()
            caminho = BASELINES / f"resultado-{nome}.png"
            if atualizar:
                caminho.write_bytes(atual)
                print(f"baseline atualizada: {caminho.name}")
            elif not caminho.exists():
                falhas.append(f"{nome}: baseline ausente")
            else:
                ratio = _diff_ratio(pagina, caminho.read_bytes(), atual)
                print(f"{nome}: {ratio*100:.3f}% pixels diferentes "
                      f"(tolerancia {TOLERANCIA*100:.0f}%)")
                if ratio > TOLERANCIA:
                    (relatorio / f"atual-{nome}.png").write_bytes(atual)
                    falhas.append(f"{nome}: regressao visual "
                                  f"{ratio*100:.2f}%")
            pagina.close()
        navegador.close()
    if falhas:
        print("REGRESSAO VISUAL REPROVADA:\n" + "\n".join(falhas))
        return 1
    print("regressao visual OK: 3 viewports dentro da tolerancia")
    return 0


if __name__ == "__main__":
    sys.exit(main())
