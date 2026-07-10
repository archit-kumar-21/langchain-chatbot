from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature = 0.2
)

prompt = ChatPromptTemplate.from_template(
    """
    You are an expert recruiter specializing in {domain}.

    Analyze the following resume and provide:
    1. A short summary.
    2. Key skills.
    3. Strengths.
    4. Weaknesses or missing skills.
    5. Suitability for a {domain} role.

    Resume:
    {resume}
    """
)

chain = prompt | llm

resume = input('Place Resume Content here : ')
domain = input('write the domain of resume : ')

response=chain.invoke({
    'resume':resume ,
    'domain':domain
})
print("\nAnalyzing . . . \n",response.content)