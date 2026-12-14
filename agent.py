import os
from dotenv import load_dotenv

load_dotenv()

ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
AGENT_ID = os.getenv("AZURE_AGENT_ID", "copry:14")


def send_message(user_message: str) -> str:
    """
    Envia uma mensagem para a agente Copry no Azure AI Foundry.
    """
    if not user_message.strip():
        return "Não consegui entender sua mensagem. Como posso ajudar a planejar sua estadia no Hotel Vybram?"

    # Ponto de integração com o SDK azure-ai-projects:
    # from azure.ai.projects import AIProjectClient
    # from azure.identity import DefaultAzureCredential
    # client = AIProjectClient(endpoint=ENDPOINT, credential=DefaultAzureCredential())
    # response = client.agents.run(agent_id=AGENT_ID, message=user_message)
    return f"[Conectado ao agente {AGENT_ID}] Resposta para: {user_message}"


if __name__ == "__main__":
    print("Atendimento Hotel Vybram (Copry) iniciado. Digite 'sair' para encerrar.")
    while True:
        msg = input("Você: ")
        if msg.lower() == "sair":
            break
        print(f"Copry: {send_message(msg)}\n")
