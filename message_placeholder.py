from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate.from_messages([
    ("system", "you are a helpful customer support agent"),
    MessagesPlaceholder(variable_name='chat_history'),
    ("human", "{query}")
])

# Then use it like:
prompt = chat_template.invoke({'chat_history': [], 'query': 'your question here'})
print(prompt)