# Resposta a incidentes: Piso 1743 API

API e vitrine do piso por competencia: R$ 1.743 da competencia de
janeiro/2027 pelo Decreto 13.219, de 23/12/2026, dezembro/2026 em
R$ 1.621, diario de R$ 58,10, hora de R$ 8,30 com divisor 210 e
R$ 8,72 com divisor 200 a partir de 16/12/2027, DAS do MEI por
atividade. Sem servidor proprio, sem conta e sem coleta; o incidente
relevante e numero errado no ar, site fora do ar ou copia indevida.

## Deteccao
- Uptime horario do Pages abre issue sem duplicar quando o site cai.
- Alerta do canario A49 indica copia ou acesso indevido ao
  repositorio; nunca acessar a URL do canario para confirmar.
- Leitor contestando valor: conferir competencia, divisor e decreto
  antes de responder; competencia manda, nao a data do pagamento.

## Contencao
1. Numero errado confirmado: corrigir src/piso_api.py e assets/app.js
   na mesma passada, com teste golden do valor certo, e republicar.
2. Site fora do ar: conferir o run do Pages; se o ultimo deploy
   quebrou, reverter com commit novo e confirmar 200 no site.
3. Segredo vazado: revogar a credencial na origem, remover do
   historico conforme o SECURITY.md e rodar gitleaks e TruffleHog.

## Registro e escalacao
Registrar horario, causa provada, correcao e prova no fechamento da
issue. Validade de revisao do recorte: 2027-12-31; decreto novo que
mude o piso exige atualizacao de nucleo, vitrine, testes e runbook
na mesma passada, nunca numero velho apresentado como atual.
