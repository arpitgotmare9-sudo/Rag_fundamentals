from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser

url='https://www.flipkart.com/poco-x6-pro-5g-yellow-256-gb/p/itm46a0b51f57a68'

loader=WebBaseLoader(url)

docs=loader.load()

print(docs[0].page_content)

