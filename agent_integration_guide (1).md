# Agent Integration Guide - Julio

## 1. Propósito

Este guia documenta como integrar uma aplicação externa a um modelo/agente de IA no Azure (Microsoft Foundry) através de chamadas API REST, incluindo testes de rotina, casos de borda, tratamento de erros e boas práticas de segurança.

- **Endpoint:** Endereço web (URL) do recurso no Azure que recebe as requisições da aplicação (exemplo: `https://SEU-ENDPOINT.cognitiveservices.azure.com`).
- **API Key:** Chave secreta que autentica e autoriza o acesso ao endpoint. Funciona como uma senha e **nunca** deve ser publicada no código, em documentos ou em capturas de tela.
- **Deployment:** Nome do modelo implantado no recurso utilizado nas chamadas (`gpt-4.1-mini`).

---

## 2. Resultados dos Testes de API

Foram executadas 3 requisições funcionais/de borda e 1 teste de erro proposital com chave inválida:

| Teste | Tipo | Descrição | URL (sem chave) | Status HTTP | Tempo (s) | Resultado observado |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **T1** | Rotina | GET lista de modelos | `https://SEU-ENDPOINT/openai/models?api-version=2025-01-01-preview` | **200** | 1,06s | Sucesso: lista de modelos devolvida. |
| **T2** | Rotina | POST pergunta normal ("Que horas é o check-out do hotel?") | `https://SEU-ENDPOINT/openai/deployments/gpt-4.1-mini/chat/completions?api-version=2025-01-01-preview` | **200** | 1,48s | Sucesso: resposta gerada pelo modelo. |
| **T3** | Borda | POST mensagem vazia (`""`) | `https://SEU-ENDPOINT/openai/deployments/gpt-4.1-mini/chat/completions?api-version=2025-01-01-preview` | **200** | 0,73s | O modelo respondeu normalmente ao pedido vazio; recomenda-se validar entradas vazias na aplicação antes de enviar à API. |
| **T4** | Erro | POST com chave errada de propósito | `https://SEU-ENDPOINT/openai/deployments/gpt-4.1-mini/chat/completions?api-version=2025-01-01-preview` | **401** | 0,04s | Erro esperado (*Unauthorized*): o servidor rejeitou a autenticação. |

---

## 3. Exemplo de Código (PowerShell)

Exemplo seguro de chamada `POST` ao modelo (utilizando marcadores genéricos no lugar do endpoint e da chave real):

```powershell
$url = "https://SEU-ENDPOINT/openai/deployments/SEU-DEPLOYMENT/chat/completions?api-version=2025-01-01-preview"

$corpo = @{
    messages = @(
        @{ role = "system"; content = "Você é o assistente de um hotel." }
        @{ role = "user";   content = "Que horas é o check-out?" }
    )
    max_tokens = 100
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Uri $url `
    -Method Post `
    -Headers @{ "api-key" = "SUA_CHAVE" } `
    -ContentType "application/json; charset=utf-8" `
    -Body ([Text.Encoding]::UTF8.GetBytes($corpo))
```

---

## 4. Erros Comuns e Correções

| Erro / Status HTTP | Causa Provável | Como Corrigir |
| :--- | :--- | :--- |
| **404 Not Found** *(encontrado durante os testes)* | Nome do *deployment* ou caminho da URL incorreto (inicialmente foi usado o nome da pasta/agente em vez do nome do modelo). | Verificar o nome exato na seção **Models + endpoints** do portal (`gpt-4.1-mini`) e confirmar o endpoint e a `api-version`. |
| **401 Unauthorized** *(validado no teste T4)* | API key incorreta, expirada, incompleta ou copiada com espaços extras. | Copiar novamente a chave no portal, remover espaços nas pontas e confirmar o cabeçalho `api-key`. |
| **400 Bad Request** | Formato do JSON inválido ou campos obrigatórios ausentes. | Validar a estrutura do corpo (`messages`) e o cabeçalho `Content-Type: application/json`. |
| **429 Too Many Requests** | Limite de requisições por minuto (cota) excedido. | Aguardar alguns segundos e repetir a chamada com espera progressiva (*backoff*). |
| **Timeout / Sem resposta** | Conexão de rede instável, URL inválida ou lentidão temporária do servidor. | Verificar a conexão com a internet, confirmar o prefixo `https://` e tentar novamente. |

---

## 5. Diagrama de Fluxo de Dados

```text
Usuário ──▶ Aplicação ──(chama endpoint com API key)──▶ Modelo / Agente de IA
   ▲                                                             │
   └───────────────────────── Resposta ──────────────────────────┘
```

**Descrição textual:** Os dados saem do usuário, passam pela aplicação (que adiciona a API key no cabeçalho de autenticação), chegam ao endpoint do modelo/agente no Azure e a resposta retorna pelo mesmo caminho até o usuário.

---

## 6. Estratégia de Gestão de Erros

- **Quando repetir a requisição (Timeout, 429, 503):** Aplicar tentativas automáticas (*retry*) com intervalo crescente (ex.: esperar 2s, 4s e 8s, até um máximo de 3 tentativas) antes de falhar, pois costumam ser falhas temporárias de rede ou limite de cota.
- **Quando alertar a equipe (401, 403, 404):** Não repetir automaticamente em ciclo infinito; registrar o erro nos logs (sem nunca gravar a API key) e enviar um alerta imediato à equipe técnica para verificar credenciais, permissões ou configuração do *deployment*.
- **Mensagem a mostrar ao usuário final:** Nunca exibir erros técnicos nem detalhes internos da API. Apresentar uma mensagem clara e amigável, como: *"Não foi possível processar o seu pedido neste momento. Por favor, tente novamente dentro de alguns instantes."*
