# import streamlit as st

# st.title("Hello Streamlit-er 👋")
# st.markdown(
#     """ 
#     This is a playground for you to try Streamlit and have fun. 

#     **There's :rainbow[so much] you can build!**
    
#     We prepared a few examples for you to get started. Just 
#     click on the buttons above and discover what you can do 
#     with Streamlit. 
#     """
# )

# if st.button("Send balloons!"):
#     st.balloons()

# import streamlit as st
# import pandas as pd
# import numpy as np

# st.write("Streamlit supports a wide range of data visualizations, including [Plotly, Altair, and Bokeh charts](https://docs.streamlit.io/develop/api-reference/charts). 📊 And with over 20 input widgets, you can easily make your data interactive!")

# all_users = ["Alice", "Bob", "Charly"]
# with st.container(border=True):
#     users = st.multiselect("Users", all_users, default=all_users)
#     rolling_average = st.toggle("Rolling average")
    
# np.random.seed(42)
# data = pd.DataFrame(np.random.randn(20, len(users)), columns=users)
# if rolling_average:
#     data = data.rolling(7).mean().dropna()

# tab1, tab2 = st.tabs(["Chart", "Dataframe"])
# tab1.line_chart(data, height=250)
# tab2.dataframe(data, height=250, use_container_width=True)

# import time
# import streamlit as st

# def generate_text():
#     text = "This is text\n[and more text](that's not a Markdown link)."
#     for char in text:
#         yield char
       

# st.write_stream(generate_text())
# st.button('baidu', 'https://www.baidu.com')
# st.login(
#     "username", "password",
#     "Login",
    
# )

# import streamlit as st
# from langchain_openai import ChatOpenAI

# st.title("🦜🔗 Quickstart App")

# openai_api_key = st.sidebar.text_input("OpenAI API Key", type="default", value="sk-222")

# print(f"{openai_api_key}","@@@")
# def generate_response(input_text):
#     # model = ChatOpenAI(temperature=0.7, api_key=openai_api_key)
#     # st.info(model.invoke(input_text))
#     print(f"{input_text},'调用了模型'")


# with st.form("my_form"):
#     text = st.text_area(
#         "Enter text:",
#         "What are the three key pieces of advice for learning how to code?",
#     )
#     submitted = st.form_submit_button("Submit")
#     print(submitted,"22222222",openai_api_key,openai_api_key.startswith("sk-"))
#     # if not openai_api_key.startswith("sk-"):
#     #     st.warning("Please enter your OpenAI API key!", icon="⚠")
#     # if submitted and openai_api_key.startswith("sk-"):
#     #     generate_response(text)
#     if not openai_api_key.startswith("sk-"):
#         st.warning("Please enter your OpenAI API key!", icon="⚠")
#     if submitted and openai_api_key.startswith("sk-"):
#         generate_response(text)

# with st.expander("🔧 调试面板"):
#     st.write("当前状态:")
#     st.json({
#         "提交状态": st.session_state.get("submitted", False),
#         "API密钥": "已输入" if st.session_state.get("api_key", "") else "未输入",
#         "输入文本": st.session_state.get("input_text", "")[:50] + "..." if len(st.session_state.get("input_text", "")) > 50 else st.session_state.get("input_text", "")
#     })
import streamlit as st

user_input = st.text_area("输入内容:")

# 使用单一按钮状态，然后根据输入值判断执行逻辑
if st.button("获取输入"):
    if user_input == "123":
        print(f"当前输入: {user_input}")
        st.snow()
    elif user_input == "456":
        st.balloons()
    else:
        st.warning("请输入 123 或 456")
    