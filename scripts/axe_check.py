"""Acessibilidade real com axe-core vendorizado (A84).

Abre a vitrine em desktop, tablet e mobile, injeta o axe-core
vendorizado e reprova violacao critical ou serious. Screenshot de
cada viewport vai para reports/axe para conferencia.
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
AXE = (RAIZ / "scripts/vendor/axe.min.js").read_text(encoding="utf-8")
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 768, 1024),
             ("mobile", 390, 844)]


def main() -> int:
    saida = RAIZ / "reports/axe"
    saida.mkdir(parents=True, exist_ok=True)
    falhas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in VIEWPORTS:
            pagina = navegador.new_page(
                viewport={"width": largura, "height": altura},
                bypass_csp=True)
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(400)
            pagina.add_script_tag(content=AXE)
            violacoes = pagina.evaluate(
                """async () => {
                  const r = await window.axe.run(document,
                    {resultTypes: ["violations"]});
                  return r.violations
                    .filter(v => ["critical", "serious"].includes(v.impact))
                    .map(v => v.id + " (" + v.impact + ")");
                }""")
            if violacoes:
                falhas.append(f"{nome}: axe {violacoes}")
            pagina.screenshot(path=str(saida / f"axe-{nome}.png"))
            pagina.close()
        navegador.close()
    if falhas:
        print("AXE REPROVADO:\n" + "\n".join(falhas))
        return 1
    print("axe OK: 3 viewports sem critical/serious")
    return 0


if __name__ == "__main__":
    sys.exit(main())
