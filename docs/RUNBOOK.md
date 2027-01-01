# Runbook: Piso 1743 API

Piso por competencia: R$ 1.743 de janeiro/2027 pelo Decreto 13.219,
de 23/12/2026; dezembro/2026 segue R$ 1.621. Diario R$ 58,10, hora
R$ 8,30 com divisor 210 e R$ 8,72 com divisor 200 a partir de
16/12/2027. DAS do MEI: R$ 92,15 servicos, R$ 88,15 comercio,
R$ 93,15 ambos. Validade de revisao ate 2027-12-31. Sem servidor
proprio: vitrine estatica no Pages e API Python local em loopback.

## Subida (deploy)
1. Rodar a suite: `python -m unittest discover -s tests`,
   `ruff check src tests scripts`, `mypy src`,
   `python scripts/mutation_check.py` e `python scripts/quality.py`.
2. Push na main publica o Pages pelo workflow pages.yml, que monta
   _site com index, assets e .well-known/security.txt e usa
   include-hidden-files para nao perder o security.txt.
3. Confirmar como espectador em
   https://manoelvictord.github.io/piso-1743-api/ calculando
   2027-01 e conferindo mensal, diario, hora e DAS na tela.

## Saude (health-check)
- Uptime horario confere HTTP 200, titulo e CSP e abre issue sem
  duplicar se o Pages cair.
- `python scripts/console_check.py` prova console silencioso;
  `python scripts/axe_check.py` prova axe sem critical/serious;
  `python scripts/visual_regression.py` compara a baseline dos
  viewports desktop, tablet e mobile.
- API local: `python src/api.py` sobe em 127.0.0.1:8765 e
  `GET /piso?competencia=2027-01` devolve 1743 com fundamento;
  competencia invalida devolve 422 declarado, rota errada 404.

## Diagnostico
- Valor divergente: competencia manda, nao a data do pagamento;
  conferir se o pedido e 2026-12 (1621) ou 2027-01 em diante (1743)
  e se a data de referencia cruzou 16/12/2027 para o divisor 200.
- DAS estranho: 5% do mensal mais o extra da atividade (servicos 5,
  comercio 1, ambos 6); servicos em janeiro/2027 fecha 92,15.
- CI vermelho: ler o log do job antes de mexer; regressao visual
  publica atual-*.png em reports/visual para conferencia lado a lado.
- Links: `python3 scripts/check-links.py --retries 3` nomeia o
  destino morto; URL de canario nunca e acessada pelo verificador.

## Rollback
1. Identificar o ultimo commit bom da main.
2. Reverter com commit novo (nunca reset), mantendo historico
   auditavel; o drill em scripts/drill_rollback.py mede o RTO.
3. Pages republica sozinho; confirmar 200, o exemplo de janeiro/2027
   na vitrine e a suite verde no commit revertido.
4. Decreto novo nao e rollback: atualizar nucleo, vitrine, testes
   golden e este runbook na mesma passada com a nova vigencia.

## Escalacao
- Site fora do ar por mais de 1 hora: registrar em
  INCIDENT-RESPONSE.md com horario, causa provada e prova.
- Valor contestado: responder com competencia, divisor e Decreto
  13.219; se a contestacao estiver certa, corrigir na mesma passada.
- Alerta do canario A49: tratar como copia indevida pelo
  SECURITY.md, sem nunca acessar a URL plantada.
