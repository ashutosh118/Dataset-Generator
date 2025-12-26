import os
from config import *
import config as cf
from langchain_community.chat_models import AzureChatOpenAI
from langchain.prompts import PromptTemplate
# from integrate1 import user_input
from langchain_community.chat_models import ChatOllama

# os.environ["OPENAI_API_TYPE"] = cf.OPENAI_API_TYPE
# os.environ["OPENAI_API_VERSION"] = cf.OPENAI_API_VERSION
# os.environ["OPENAI_API_BASE"] = cf.OPENAI_API_BASE
# os.environ["OPENAI_API_KEY"] = cf.OPENAI_API_KEY


# llm = AzureChatOpenAI(
#     deployment_name=azure_openai_config['deployment_name'],
#     model_name=azure_openai_config['model_name'],
#     openai_api_version=azure_openai_config['openai_api_version'],
#     openai_api_type=azure_openai_config['openai_api_type'],
#     temperature=azure_openai_config['temperature']
# )

llm = ChatOllama(model="phi3", keep_alive=-1, temperature=0)

template="""This is a real data for the topic: {text_data}, analyze this data and strictly use this to generate a dataset out of it by applying these instructions on it: {user_input}.
in these instructions you will find:
Topic: The topic, specifies on which the dataset is based ,
Domain: The data should adhere to this domain,
Dataset Size: you have to generate as many units of data as specified size,
Data Type: You have to generate the dataset in the specified data type,
Data Complexity: This is to determine the complexity of the data you will have to generate,
Data Format: You have to generate the data in the format specified here,
Custom Instructions: You have to allign your data generation with the specified custom instruction,
Style/Tone: the data which you will be generating should adhere to the tone for better understanding,
Contextual Knowledge: If True, you have to give a contextual knowledge, else don't give,
Diversity Requirement: If True, you have to have a diversity in the data you are generating, else not required.
Note: utilize all the data provided to provide maximum large quantity result. Do not generate a synthetic data. refer only from the data provided.
"""

def send_to_llm(text_data,user_input):
    prompt = PromptTemplate(
    input_variable=["text_data","user_input"],
    template=template,)
    chain = prompt | llm
    response0 = chain.invoke({"text_data":text_data,"user_input":user_input})
    response = response0.content
    return response

def read_txt_file(file_path):
    """Reads a text file and returns its content as a string."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    
def main2(user_input):
    
    file_path = "scraped_content.txt"  # Replace with your file path
    text_data = read_txt_file(file_path)
    response = send_to_llm(text_data,user_input)
    return response
