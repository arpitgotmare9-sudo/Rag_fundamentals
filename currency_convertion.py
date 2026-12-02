from langchain_core.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import requests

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
def convert(base_currency_value : int , Convertion_rate : float) ->float :
    """
  given a currency conversion rate this function calculates the target currency value from a given base currency value
  """
    return base_currency_value * Convertion_rate

#print(get_convertion_inputs.invoke({'base_currency':'USD','convert_currency':'INR'}))
print(convert.invoke({'base_currency_value':10,'Convertion_rate':92.5984}))

