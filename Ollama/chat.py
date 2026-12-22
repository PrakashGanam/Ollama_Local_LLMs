from ollama import chat

stream = chat(
  model='llama3.1',
  messages=[{'role': 'user', 'content': 'Why is the sky blue?'}],
  stream=True,
)

for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)

# print(response['message']['content'])
# or access fields directly from the response object
#print(response.message.content)