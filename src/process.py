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
- Perigoso: Fortes evidências de fraude ou risco extremo.
- Para ajudar a avaliar o nivel conte tambem os numeros de inconsistencias e a a gravidade,erros pequenos porem em grande quantidade podem contar o mesmo que poucos erros medianos.
- Seguro: pode ter entre 1 a 2 inconsistencias leves.
- Suspeito: pode ter ate 2 a 3 incosistencias leves.
- Arriscado: 3 ou mais incosistencias leves ou 1 a 2 incosistencias medianas.
- Perigoso: 1 ou mais incosistencias graves ou mais de 2 incosistencias medianas.


Formato da resposta:
Nível: <Nível>
Análise: <Texto explicativo do motivos>

Observacoes:
- Avalie campos como CPF(verificar campo com cpf_valido que vai receber um boolean de um metodo interno que vai verificar validade do CPF)
- imagina-se que vai vir campos igual como nome-informado e nome-documento procuro por disparidades nos nomes
- verificar a idade do usuario comparando a data de nascimento com a data atual (se espera que menores de 18 nao podem fazer emprestimos e idosos nao deveriam mostrar interresse em credito consignado)
- Observar se esta faltando informacoes importantes
- Nomes podem estar incompletos ou faltar palavras como 'Lucas Jaud' e 'Lucas Pedro Jaud Endres' nesses casos compare os dois como os dois Possuem nomes em comum 'Lucas Jaud' marcar como inconsistente porem nao precisa considerar uma infracao
,mesma coisa com letras erradas nos nomes 'Lucas Pedro Jaud Endres' e 'Lucas Pedro Juad Endress' existem diferencas porem sao poucas e podem ter ocirrido por erros de digitacao entao marcar como inconsistente e relevar e colocar uma advertencia na analise,
 No caso dos nomes nao terem nada em comum pode marcar como potencial fraude 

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


if __name__ == "__main__":
    pessoa = {"nome": "João Silva","data_nascimento": "19/08/1987","cpf": "123.456.789-00","valor_solicitado": 5000.00, "historico": "Nenhum emprestimo anterior","nome_documento": "João Pedro Silva", "endereco": {"estado": "SP", "cidade":"Sao Paulo"}}

    print(response(pessoa))

    pessoa2 = {"nome": "João Silva","data_nascimento": "19/08/1987","cpf": "088.596.854-94","valor_solicitado": 5000.00, "historico": "Nenhum emprestimo anterior","nome_documento": "João Pedro Silva", "endereco": {"estado": "SP", "cidade":"Sao Paulo"}}

    print(response(pessoa2))

