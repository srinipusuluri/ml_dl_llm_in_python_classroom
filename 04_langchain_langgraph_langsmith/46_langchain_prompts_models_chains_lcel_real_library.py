# Lesson 46: LangChain: prompts, models & chains (LCEL) - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install langchain langchain-anthropic   (needs ANTHROPIC_API_KEY)
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic

prompt = ChatPromptTemplate.from_template("Explain {topic} to a {level}.")
model = ChatAnthropic(model="claude-sonnet-5-5")
chain = prompt | model | StrOutputParser()

print(chain.invoke({"topic": "overfitting", "level": "10-year-old"}))
print(chain.batch([{"topic": "KV cache", "level": "student"},
                   {"topic": "RAG", "level": "manager"}]))
for chunk in chain.stream({"topic": "LCEL", "level": "beginner"}):
    print(chunk, end="")
