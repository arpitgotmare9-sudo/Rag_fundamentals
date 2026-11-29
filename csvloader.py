from langchain_community.document_loaders import CSVLoader
from langchain_core.output_parsers import StrOutputParser

loader=CSVLoader(
    file_path='D:\Rag\Social_Network_Ads (2).csv'
)

docs=loader.load()

for document in docs:
    print(document.page_content)
