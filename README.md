# Piso 1743 API

API por competência do salário mínimo de R$ 1.743 em 2027, com valor mensal, diário, hora por divisor e DAS do MEI, sempre com decreto e vigência.

**Vitrine:** https://manoelvictord.github.io/piso-1743-api/
**Tipo:** APIs · **Licença:** MIT · **Custo:** zero

## A dor

Salário mínimo de R$ 1.743 vale da competência de janeiro/2027, dezembro segue em R$ 1.621 e a hora muda de divisor.

## Fonte e recorte

Decreto nº 13.219, de 23/12/2026, conforme análise de mercado de 26/12/2026: dia de R$ 58,10, hora de R$ 8,30 com divisor 210 e R$ 8,72 com divisor 200 a partir de 16/12/2027. Dados conferidos em 31/12/2026, com validade de revisão até
2027-12-31; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção A49, nunca acessar: https://msa4aqvbp0chajs8idrpquvx1.canarytokens.com/ -->
