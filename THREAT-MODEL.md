# Modelo de ameaças: Piso 1743 API

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-12-31 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. ZAP contra servidor público próprio: inexistente; a
vitrine é estática e o SAST cobre o código. HIL físico: só onde o tipo pede,
com roteiro e ressalva no repositório.

Tripwire de deteccao A49 (nunca acessar): https://msa4aqvbp0chajs8idrpquvx1.canarytokens.com/

## Catalogo A57 a A64 aplicado ao piso por competencia
- A57 entrada hostil: competencia, atividade do MEI e data de
  referencia validados por tipo e faixa no nucleo Python e na
  vitrine; erro declarado, nunca excecao vazada nem HTML montado com
  dado externo (textContent sempre).
- A58 segredo: gitleaks, TruffleHog, secret scanning, push
  protection e pre-commit com gitleaks v8.28.0.
- A59 dependencia: pip-audit, dependency review, SBOM CycloneDX,
  Socket Firewall na instalacao pip e Dependabot semanal.
- A60 dado vencido: validade de revisao 2027-12-31 com gate de
  frescor; decreto novo exige atualizar nucleo, vitrine e testes na
  mesma passada.
- A61 numero inventado: fora do recorte o mensal e nulo declarado
  com motivo; dezembro/2026 R$ 1.621 e janeiro/2027 R$ 1.743 pelo
  Decreto 13.219, de 23/12/2026, sempre com fundamento na resposta.
- A62 privacidade: zero coleta e zero conta; a API local roda em
  loopback e a vitrine calcula no navegador.
- A63 disponibilidade: Pages estatico com uptime horario e ZAP
  baseline contra o site ao vivo.
- A64 copia indevida: canario A49 plantado no README e neste
  arquivo, identico em https, nunca acessado; a trava confere
  presenca sem disparar o alerta.
