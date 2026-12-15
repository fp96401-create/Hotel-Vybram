# ============================================================
# PASSO A PASSO - Chamadas de API ao Foundry (PowerShell)
# Rode UM BLOCO por vez e confira o resultado antes de seguir.
# ============================================================


# ---------- PASSO 1: SEUS DADOS ----------
# Onde achar: portal ai.azure.com > seu projeto > Overview > "Endpoints and keys"
# Dica: o endpoint termina em .openai.azure.com ou .cognitiveservices.azure.com (sem / no final)

$endpoint   = "https://SEU-ENDPOINT.cognitiveservices.azure.com"
$deployment = "gpt-4.1-mini"
$apiVersion = "2025-01-01-preview"

# A chave fica so na memoria desta sessao (nao aparece na tela, nao fica no arquivo):
$chave = Read-Host "Cole a API key" -AsSecureString
$chave = [System.Net.NetworkCredential]::new('', $chave).Password.Trim()

$headers = @{ "api-key" = $chave }


# ---------- PASSO 2: CONFERIR SE OS DADOS FORAM LIDOS ----------
$endpoint
$deployment
$chave.Length        # a chave costuma ter 32 ou mais caracteres; se for 0, repita o PASSO 1


# ---------- PASSO 3: REQUISICAO 1 - listar modelos (GET, status) ----------
$url1 = "$endpoint/openai/models?api-version=$apiVersion"
Invoke-RestMethod -Uri $url1 -Method Get -Headers $headers
# Sucesso: aparece uma lista de modelos.
# Erro 401 = chave errada | erro de nome/DNS = endpoint errado


# ---------- PASSO 4: REQUISICAO 2 - pergunta ao modelo (POST, consulta) ----------
$url2 = "$endpoint/openai/deployments/$deployment/chat/completions?api-version=$apiVersion"
$corpo = @{
    messages = @(
        @{ role = "system"; content = "Voce e o assistente de um hotel." }
        @{ role = "user";   content = "Que horas e o check-out?" }
    )
    max_tokens = 100
} | ConvertTo-Json -Depth 5

$resposta = Invoke-RestMethod -Uri $url2 -Method Post -Headers $headers -ContentType "application/json; charset=utf-8" -Body ([Text.Encoding]::UTF8.GetBytes($corpo))
$resposta.choices[0].message.content      # texto da resposta
# Erro 404 = nome do deployment errado


# ---------- PASSO 5: REQUISICAO 3 - caso de borda (mensagem vazia) ----------
$corpoVazio = @{ messages = @(@{ role = "user"; content = "" }) } | ConvertTo-Json -Depth 5
try {
    Invoke-RestMethod -Uri $url2 -Method Post -Headers $headers -ContentType "application/json" -Body $corpoVazio
} catch {
    "STATUS: " + [int]$_.Exception.Response.StatusCode
    $_.ErrorDetails.Message        # mensagem do erro: anote no guia
}


# ---------- PASSO 6: TESTE DE ERRO - chave errada de proposito (Unauthorized) ----------
try {
    Invoke-RestMethod -Uri $url2 -Method Post -Headers @{ "api-key" = "chave-errada" } -ContentType "application/json" -Body $corpo
} catch {
    "STATUS: " + [int]$_.Exception.Response.StatusCode      # esperado: 401
    $_.ErrorDetails.Message
}


# ---------- PASSO 7: LIMPAR A CHAVE DA MEMORIA AO TERMINAR ----------
Remove-Variable chave, headers
