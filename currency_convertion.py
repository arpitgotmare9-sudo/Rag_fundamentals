from langchain_core.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import requests
from langchain_core.messages import HumanMessage

load_dotenv()

script_dir = Path(__file__).resolve().parent
load_dotenv(dotenv_path=script_dir / "env.env")


model=ChatGroq(
    model="openai/gpt-oss-120b"
)

@tool
def get_convertion_inputs(base_currency : str, convert_currency : str) -> float :
    """
  This function fetches the currency conversion factor between a given base currency and a target currency
  """

    url=f"https://v6.exchangerate-api.com/v6/f7c37dc93ea82ce1e5afb5c6/pair/{base_currency}/{convert_currency}"

    response=requests.get(url)

    return response.json()

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) ->float :
    """
  given a currency conversion rate this function calculates the target currency value from a given base currency value
  """
    return base_currency_value * conversion_rate

#print(get_convertion_inputs.invoke({'base_currency':'USD','convert_currency':'INR'}))
#print(convert.invoke({'base_currency_value':10,'conversion_rate':92.5984}))

result=get_convertion_inputs.invoke({'base_currency':'USD','convert_currency':'INR'})
print(result)
llm_bind=model.bind_tools([get_convertion_inputs,convert],parallel_tool_calls=True)

messages=[HumanMessage('What is the conversion factor between INR and USD, and based on that can you convert 10 inr to usd')]

ai_message=llm_bind.invoke(messages)

messages.append(ai_message)

#print(ai_message.tool_calls)
#print(ai_message)

# import json
# for tool_call in ai_message.tool_calls:
#     if tool_call['name']=='get_convertion_inputs':
#         tool_message1=get_convertion_inputs.invoke(tool_call['args'])
        
#         conversion_rate=tool_message1['conversion_rate']

#         messages.append(tool_message1)
#     if tool_call['name']=='convet':

#         tool_call['args']['conversion_rate']=conversion_rate
        
#         tool_message2=convert.invoke(tool_call['args'])
        
#         messages.append(tool_message2)

# print(messages)
