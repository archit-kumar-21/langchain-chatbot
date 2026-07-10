from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model ='gemini-2.5-flash' ,
    temperature = 0.7
)

prompt = ChatPromptTemplate.from_template(
    """
    You are a professional business communication expert.

    Write a clear, polite, and professional email about the following topic:

    Topic:
    {topic}

    The email should include:
    - An appropriate subject line.
    - A professional greeting.
    - A well-structured body.
    - A polite closing with a suitable sign-off.

    Keep the tone formal and concise.
    """
)

chain = prompt | llm

topic = input('What kind of E-mail you are willing to write : ')

response = chain.invoke({
    'topic': topic
})

print("\nGenerating . . . \n",response.content)