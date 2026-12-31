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
