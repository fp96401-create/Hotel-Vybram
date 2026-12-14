# Copry — Assistente Virtual de Reservas do Hotel Vybram

## Visão Geral do Projeto

A **Copry** (`copry:14`) é uma assistente virtual de reservas e atendimento ao hóspede desenvolvida para o **Hotel Vybram**, utilizando o modelo `gpt-4.1-mini` no Azure AI Foundry com integração via MCP (*Model Context Protocol*). Projetada com o padrão de concierge consultivo, a agente conduz o cliente de ponta a ponta — desde a qualificação inicial do pedido e apresentação detalhada de suítes, alimentação, benefícios, valores e regras, até a coleta de dados cadastrais e envio de confirmação com orientações de chegada. O sistema conta com travas rígidas de escopo e segurança (*guardrails*) para impedir desvios de assunto, alucinações ou vazamento de dados, baseando-se exclusivamente na base de conhecimento oficial do hotel (FAQs, políticas, cardápios e guia local) e nas ferramentas conectadas.

---

## Estrutura do Projeto

- `/src`: Contém a definição YAML do agente (`agent_config.yaml`) e o código Python (`agent.py`) responsável por conectar e executar interações com o endpoint do Azure AI Foundry.
- `/docs`: Reúne a base de conhecimento oficial do hotel (`FAQ Compilation`, `Hotel policies`, `Local Area Guide`, `Restaurant menus`) e os documentos de arquitetura, ciclo de vida e planos de teste.
- `/tests`: Contém os casos de teste de referência e os scripts Python (`test_copry.py`) para validação de fluxos normais, casos de borda (*edge cases*) e segurança.

---

## Como Configurar e Instalar

### Pré-requisitos
- Python 3.10 ou superior
- Conta ativa no **Microsoft Azure AI Foundry** com o projeto configurado e acesso ao servidor MCP (`copry-toolbox`)

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/copry-hotel-vybram.git](https://github.com/seu-usuario/copry-hotel-vybram.git)
   cd copry-hotel-vybram
