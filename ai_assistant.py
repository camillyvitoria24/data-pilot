import os
import json
import requests


def ask_data_pilot(question, metrics, monthly_data):

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        return "Configure sua chave OPENROUTER_API_KEY no arquivo .env."

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Indicadores calculados pelo Python
    dados = {
        "faturamento": metrics["revenue"],
        "pedidos": metrics["orders"],
        "ticket_medio": metrics["average_ticket"],
        "clientes": metrics["unique_customers"],
        "cancelamentos": metrics["cancellation_rate"],
        "receita_por_cliente": metrics["revenue_per_customer"]
    }

    # Ferramentas disponíveis para a IA
    tools = [
        {
            "type": "function",
            "function": {
                "name": "consultar_metricas",
                "description": "Consulta indicadores de vendas calculados pelo Python.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "metrica": {
                            "type": "string",
                            "enum": list(dados.keys())
                        }
                    },
                    "required": ["metrica"]
                }
            }
        }
    ]

    messages = [
        {
            "role": "system",
            "content": (
                "Você é o Data Pilot, um assistente de análise de dados. "
                "Responda sempre em português. "
                "Utilize as ferramentas disponíveis para consultar os indicadores. "
                "Não invente valores nem apresente dados que não foram fornecidos "
                "pelo Python. Explique os resultados de maneira clara e objetiva."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # Primeira chamada: a IA analisa a pergunta
    response = requests.post(
        url,
        headers=headers,
        json={
            "model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto"
        },
        timeout=60
    )

    response.raise_for_status()

    message = response.json()["choices"][0]["message"]

    # Se a IA não solicitar ferramentas, retorna a resposta
    if not message.get("tool_calls"):
        return message.get("content", "Não consegui gerar uma resposta.")

    # Adiciona a resposta da IA ao histórico
    messages.append(message)

    # Segunda etapa: execução das ferramentas pelo Python
    for tool_call in message["tool_calls"]:

        if tool_call["function"]["name"] != "consultar_metricas":
            continue

        argumentos = json.loads(
            tool_call["function"]["arguments"]
        )

        metrica = argumentos["metrica"]

        if metrica not in dados:
            resultado = {
                "erro": "Métrica não encontrada."
            }
        else:
            resultado = {
                "metrica": metrica,
                "valor": dados[metrica]
            }

        # Retorna o resultado da ferramenta para a IA
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call["id"],
            "content": json.dumps(
                resultado,
                ensure_ascii=False,
                default=str
            )
        })

    # Terceira etapa: a IA interpreta o resultado
    final_response = requests.post(
        url,
        headers=headers,
        json={
            "model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
            "messages": messages
        },
        timeout=60
    )

    final_response.raise_for_status()

    resposta = final_response.json()["choices"][0]["message"]

    return resposta.get(
        "content",
        "Não consegui interpretar os resultados."
    )