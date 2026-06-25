#Bibliotecas
import streamlit as st#biblioteca que cria a parte visual do chat 
from openai import OpenAI#biblioteca que faz o link para usar a API do chatgpt

#Gerando a chave da API
''''
Siga esses passos:
• Acesse o site da OpenAI: https://platform.openai.com
• Faça login ou crie uma conta gratuita
• No menu lateral, clique em API Keys
• Clique em Create new secret key
• Copie a chave gerada e guarde com cuidado, pois ela não
aparece novamente.
'''

#Criando o modelo de IA
modelo = OpenAI(api_key="SUA CHAVE")
''''
NESSE PROJETO NÃO VOU GERAR UMA CHAVE,
POIS ELE SERÁ PÚBLICO. AO CRIAR O SEU,
GERE E NÃO COMPARTILHE, POIS ESSA CHAVE
FICA ASSOCIADA À SUA CONTA DA OPENAI
ONDE VOCÊ COMPRA CRÉDITOS EM DÓLAR.
'''

#Criando o título do site
st.write("### ChatBot com IA")

#Criando a memória do Chat(session_state)
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []
''''
Na condição acima, se a "lista_mensagens" não estiver
na memória, ela será adicionada e guardada na memória
como uma lista.
'''

#exibindo o histórico das mensagens
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

''''
O for acima percorre toda a lista e mostra cada mensagem
no estilo de visual de balão de chat(st.chat_message)
diferenciando role entre user(usuário) e assistant(assistente de IA)
e mostrando o seus conteúdos(content)
'''

#Criando o campo onde o usuário vai escrever a mensagem(chat_input)
mensagem_usuario = st.chat_input("Escreva a sua mensagem aqui")

#Salvando a mensagem do usuário no histórico de mensagens
if mensagem_usuario:
    #user -> ser humano
    #assistant -> IA
    st.chat_message("user").write("mensagem_usuario")
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)#a mensagem é adicionada a lista_mensagens

#Mandando a resposta do usuário para a IA e criando a resposta dela
resposta_modelo = modelo.chat.completions.create(
    messages = st.session_state["lista_mensagens"],
    model = "gpt-4o"
)
resposta_ia = resposta_modelo.choices[0].message.content

#Exibindo a resposta da IA na tela e adicionando ela ao histórico de mensagens
st.chat_message("assistant").write(resposta_ia)
mensagem_ia = {"role": "assistant", "content": resposta_ia}
st.session_state["lista_mensagens"].append(mensagem_ia)

''''
Para rodar o arquivo, e com uma api-key, abra um
terminal no local do arquivo, certifique-se de estar
na pasta onde o arquivo se encontra.
Digite o seguinte comando no terminal:
streamlit run main.py
Caso ele não abra automaticamente, clique na URL que
aparecer abaixo, ou copie e cole ela em um navegador.
'''
