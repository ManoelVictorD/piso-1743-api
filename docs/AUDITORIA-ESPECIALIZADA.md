# Auditoria especializada: Piso 1743 API

Reauditoria da correcao de 31/12/2026: piso de R$ 1.743 da
competencia de janeiro/2027 pelo Decreto 13.219, de 23/12/2026,
dezembro/2026 em R$ 1.621, diario de R$ 58,10, hora de R$ 8,30 com
divisor 210 e R$ 8,72 com divisor 200 a partir de 16/12/2027, DAS
do MEI de R$ 92,15 em servicos e R$ 88,15 em comercio, validade de
revisao ate 2027-12-31. Auditor que reprova corrige na mesma
passada; canario em http, security.txt ausente e estados sem
skeleton foram corrigidos e reverificados.

| Auditor | Veredito | Evidencia |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Vitrine de API em cartoes retos com sombra dura, azul de decreto e verde de conferencia, selo de tipo e exemplo de chamada GET /piso; identidade propria de documento oficial, sem gemeo de layout |
| AUD-02 Layout visual | PASSA | Screenshot desktop 1440, tablet 768 e mobile 390 olhados em tests/visual/resultado-*.png: resultado com fundamento legivel, sem overflow, sem corte |
| AUD-03 UX/navegacao | PASSA | Percurso de UX exercitado nos 3 viewports: tres campos rotulados, botao unico Calcular e conferir, exemplo inicial ja calculado, erro com role alert e instrucao de recuperacao, fora do recorte declarado sem numero inventado |
| AUD-04 Acessibilidade/performance | PASSA | Axe real vendorizado em scripts/axe_check.py sem critical/serious nos 3 viewports, foco visivel, forced-colors, budget de performance medido |
| AUD-05 Front-end/codigo | PASSA | Console silencioso em scripts/console_check.py, textContent sem innerHTML, design-lint reprova travessao e conteudo fora do padrao |
| AUD-06 Back-end/dados | PASSA | Nucleo Python src/piso_api.py com Decimal e arredondamento half-up, API local em loopback com 404 e 422 declarados, fuzz de entradas e mutacao dirigida |
| AUD-07 Full-stack/contratos | PASSA | Contrato entre nucleo, CLI, API e vitrine conferido em tests/test_contract.py; os mesmos valores golden nos tres caminhos |
| AUD-08 Arsenal/referencias | PASSA | Cadeia referencia, decisao e evidencia em docs/ESPECIALISTAS.md, incluindo a varredura A108 aplicada a borda e roteamento |
| AUD-09 Cetico independente | PASSA | Refutacao tentada: 1743/30, 1743/210, 1743/200 e DAS refeitos a mao (58,10, 8,30, 8,72, 92,15), virada de divisor em 15 e 16/12/2027 conferida e dezembro/2026 separado de janeiro/2027 |
