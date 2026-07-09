from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)
prompt = ChatPromptTemplate.from_template(
    '''
    You are a helpful AI assistant.
    user ={question}
    Answer the user question clearly and naturally.
'''
)


chain = prompt | llm 


question = input("You: ")


response = chain.invoke({
        "question": question
    })

print("\nBot:", response.content)



