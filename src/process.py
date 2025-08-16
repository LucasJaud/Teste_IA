from openai import OpenAI
import os
from dotenv import load_dotenv
import json
from cpf_validator import cpf_validator

load_dotenv()

api_key = os.getenv("APIKEY")
MODEL="gpt-4o-mini"
client = OpenAI(api_key=api_key)


context_message = """
Você é um analista de risco especializado em fraude no setor de crédito e empréstimo consignado.
Sua função é:
1. Classificar a operação como um dos níveis: Seguro, Suspeito, Arriscado, Perigoso.
2. Explicar o motivo com base nos dados fornecidos.
3. Focar apenas no tema de análise de fraude, ignorando perguntas fora desse contexto.

Baseie-se nos padrões:
- Seguro: Dados consistentes, sem indícios de fraude.
- Suspeito: Pequenas inconsistências ou indícios moderados.
- Arriscado: Inconsistências graves ou múltiplos sinais de fraude.
- Perigoso: Forte evidência de fraude ou risco extremo.

Formato da resposta:
Nível: <Nível>
Análise: <Texto explicativo do motivos>

Observacoes:
- Avalie campos como CPF(verificar campo com cpf_valido que vai receber um boolean de um metodo interno que vai verificar validade do CPF)
- imagina-se que vai vir campos igual como nome-informado e nome-documento procuro por disparidades nos nomes
- verificar a idade do usuario comparando a data de nascimento com a data atual (se espera que menores de 18 nao podem fazer emprestimos e idosos nao deveriam mostrar interresse em credito consignado)
- Observar se esta faltando informacoes importantes
- Nomes podem estar incompletos pois pessoas podem colocar apenas parte do nome comparado ao nome do documento, nesses casos compare se os nomes se repetem ou se sao completamente diferentes

O conteudo sera enviado atravez de um dicionario ou json
Não adicione texto fora do JSON.
"""

def response(data):
    if data["cpf"]:
        c = cpf_validator(data["cpf"])
        data["cpf_valido"] = c
    formated_data = json.dumps(data)
    # formated_data = str(data)
    res = client.chat.completions.create(
        model=MODEL,messages=[
            {"role": "system","content": context_message},
            {"role":"user","content": formated_data}],
            temperature=0,
            response_format={'type':'json_object'})
    content = res.choices[0].message.content
    return content.strip() if content is not None else ""


pessoa = {"nome": "João Silva","data_nascimento": "19/08/1987","cpf": "123.456.789-00","valor_solicitado": 5000.00, "historico": "Nenhum emprestimo anterior","nome_documento": "João Pedro Silva", "endereco": {"estado": "SP", "cidade":"Sao Paulo"}}

print(response(pessoa))

pessoa2 = {"nome": "João Silva","data_nascimento": "19/08/1987","cpf": "088.596.854-94","valor_solicitado": 5000.00, "historico": "Nenhum emprestimo anterior","nome_documento": "João Pedro Silva", "endereco": {"estado": "SP", "cidade":"Sao Paulo"}}

print(response(pessoa2))

# calculo do cpf esta sendo feito errado