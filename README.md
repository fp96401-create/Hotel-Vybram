# Copry — Assistente Virtual de Reservas do Hotel Vybram

## Visão Geral do Projeto

A **Copry** (`copry:14`) é uma assistente virtual de reservas e atendimento ao hóspede desenvolvida para o **Hotel Vybram**, utilizando o modelo `gpt-4.1-mini` no Azure AI Foundry com integração via MCP (*Model Context Protocol*). Projetada com o padrão de concierge consultivo, a agente conduz o cliente de ponta a ponta — desde a qualificação inicial do pedido e apresentação detalhada de suítes, alimentação, benefícios, valores e regras, até a coleta de dados cadastrais e envio de confirmação com orientações de chegada. O sistema conta com travas rígidas de escopo e segurança (*guardrails*) para impedir desvios de assunto, alucinações ou vazamento de dados, baseando-se exclusivamente na base de conhecimento oficial do hotel (FAQs, políticas, cardápios e guia local) e nas ferramentas conectadas.

---

## Estrutura do Projeto

- `/src`: Contém a definição YAML do agente (`agent_config.yaml`) e o código Python (`agent.py`) responsável por conectar e executar interações com o endpoint do Azure AI Foundry.
- `/docs`: Reúne a base de conhecimento oficial do hotel (`knowledge_base/`) e os documentos de arquitetura, ciclo de vida e planos de teste (`planning/`).
- `/tests`: Contém os casos de teste de referência e os scripts Python (`test_copry.py`) para validação de fluxos normais, casos de borda (*edge cases*) e segurança.

---

## Como Configurar e Instalar

### Pré-requisitos
- Python 3.10 ou superior
- Conta ativa no **Microsoft Azure AI Foundry** com acesso ao projeto e ao servidor MCP (`copry-toolbox`)

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/copry-hotel-vybram.git
   cd copry-hotel-vybram
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv venv
   # No Linux/macOS:
   source venv/bin/activate
   # No Windows:
   venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente:**
   Copie o arquivo `.env.example` para `.env` e preencha suas credenciais:
   ```env
   AZURE_AI_PROJECT_ENDPOINT=https://testagent7.services.ai.azure.com/api/projects/test-proj
   AZURE_AGENT_ID=copry:14
   AZURE_API_KEY=sua_chave_de_api_aqui
   ```

---

## Exemplo de Uso

### Executando o agente via terminal
```bash
python src/agent.py
```

### Exemplo de conversa (Fluxo de Reserva)

**Cliente:**
> Olá! Gostaria de saber se vocês têm quarto disponível para 2 adultos de 15 a 18 de novembro e se aceitam pets.

**Copry:**
> Olá! Será um prazer ajudar você a planejar sua estadia no **Hotel Vybram**.
> Antes de verificar a disponibilidade e montar sua proposta completa, poderia confirmar se haverá crianças acompanhando ou se você tem preferência por alguma categoria de suíte?
>
> Sobre pets: sim, aceitamos animais de estimação com até 18 kg (40 lbs), mediante taxa de limpeza. Assim que confirmar os detalhes acima, envio a proposta completa com acomodação, alimentação, benefícios, valores e regras!

### Executando os testes
```bash
pytest tests/test_copry.py
```

---

## Diretrizes de Contribuição

1. Faça um *fork* do projeto e crie uma branch para sua alteração (`git checkout -b feature/melhoria-prompt`).
2. Ao atualizar informações do hotel (tarifas, horários, cardápios ou políticas), atualize sempre os arquivos em `/docs/knowledge_base/`.
3. Adicione ou atualize os cenários correspondentes em `/tests/test_copry.py` cobrindo casos normais, de borda e de segurança.
4. Abra um *Pull Request* descrevendo claramente as mudanças e os resultados dos testes.

---

## Licença

Este projeto está licenciado sob a **Licença MIT** — consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
