from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.9
)

print("choose your AI model")
print("Press 1 for Angry mode")
print("Press 1 for funny mode")
print("Press 1 for sad mode")

choice = int(input("tell your respnse : "))

if choice == 1:
    mode = "You are an angry agent . You respond aggresively"
elif choice == 2:
    mode = "You are a funny agent . You respond jokes"
elif choice == 3:
    mode = "you are an sad agent.You respond sadly"

chathistory = [
    SystemMessage(content = "You are a funny AI Agent")
]

print("----------------Welcome-----------------")

while True:
    
    prompt = input("You : ")
    chathistory.append(HumanMessage(content=prompt))
    if prompt == "bye":
        break
    response = model.invoke(chathistory)
    chathistory.append(AIMessage(content=response.content))
    print("Bot :",response.content)

print("\n-------- Chat History --------")

for message in chathistory:
    print(message)