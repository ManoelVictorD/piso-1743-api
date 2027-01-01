# Especialistas e arsenal aplicado: piso-1743-api

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| fastapi/fastapi | API Python com contrato claro por competência e fundamento na resposta | src/api.py e src/piso_api.py |
| apache/apisix (A108) | Gateway e borda tratados com cabeçalhos de segurança e rota fechada | src/api.py com nosniff e 404 declarado |
| go-chi/chi (A108) | Roteamento enxuto e previsível, sem superfície extra | rota única /piso em src/api.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos ESP-01 a ESP-21 (correcao 31/12/2026)
Referencia, decisao e evidencia por departamento; N/A so por
superficie inexistente, nunca por improbabilidade.

| ID | Departamento | Veredito | Evidencia |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | Dor nomeada: competencia manda e a hora muda de divisor; API responde mensal, diario, hora e DAS sempre com decreto e vigencia |
| ESP-02 | Arquitetura de software | PASSA | Nucleo puro src/piso_api.py, API local src/api.py, CLI src/cli.py e vitrine estatica separada |
| ESP-03 | UX/UI/design system | PASSA | Cartoes de documento oficial, estados carregando skeleton, vazio declarado e erro com recuperacao |
| ESP-04 | Front-end | PASSA | Console silencioso, textContent sem innerHTML, design-lint e foco visivel |
| ESP-05 | Back-end/API | PASSA | Rota unica GET /piso em loopback, 404 e 422 declarados, nosniff, sem coleta |
| ESP-06 | Dados/BI | PASSA | Valores com fundamento e validade 2027-12-31; fora do recorte e nulo declarado, nunca zero inventado |
| ESP-07 | Mobile | PASSA | Captura mobile 390 olhada, campos empilhados sem overflow, alvos tocaveis |
| ESP-08 | Desktop | N/A | Sem app desktop empacotado: superficie inexistente; a CLI cobre o uso local |
| ESP-09 | IoT/embarcado | N/A | Sem firmware nem hardware: superficie inexistente |
| ESP-10 | Cloud/DevOps/SRE | PASSA | Pages com security.txt publicado, CI completo, uptime horario com issue, custo zero |
| ESP-11 | Seguranca ofensiva | PASSA | Fuzz do nucleo, ZAP baseline no Pages ao vivo e injecao de falha de rede com retry limitado |
| ESP-12 | Seguranca defensiva/AppSec | PASSA | Canario A49 em https plantado, CodeQL, Semgrep, gitleaks, TruffleHog e Socket Firewall |
| ESP-13 | Privacidade/LGPD | PASSA | Nenhum dado pessoal pedido ou coletado; calculo no navegador ou em loopback |
| ESP-14 | QA/testes todas camadas | PASSA | Cobertura com fail_under, mutacao dirigida, axe, regressao visual 3 viewports, contrato e fuzz |
| ESP-15 | Performance | PASSA | Budget medido em scripts/perf_budget.py, zero dependencia de runtime |
| ESP-16 | Acessibilidade | PASSA | Axe sem critical/serious, rotulos em todos os campos, forced-colors com cores de sistema |
| ESP-17 | Codigo limpo/higiene | PASSA | Ruff e mypy reais no CI, sem monolito |
| ESP-18 | Documentacao/DX | PASSA | Metodologia, testes, runbook, incidente e esta tabela de especialistas |
| ESP-19 | Release/supply chain | PASSA | SBOM CycloneDX, Actions por SHA com actions.lock, pip-audit e dependency review |
| ESP-20 | Observabilidade/registro | PASSA | Uptime, INCIDENT-RESPONSE e runbook especifico, sem telemetria externa |
| ESP-21 | Dados/ML/IA | N/A | Sem modelo de ML nem conjunto de treino: superficie inexistente; a regra e decreto publicado |
