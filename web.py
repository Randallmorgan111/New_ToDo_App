import os
# from tkinter import font

if not os.path.exists('To_Do_List.txt'): #checks if the path exists
    with open('To_Do_List.txt', 'w') as file:
        pass
import streamlit as st
import Functions
todos = Functions.read_todos()

st.set_page_config(page_title="Randy's To_Do List", layout="wide", page_icon='🤣')

def add_todo():
    local_todo = st.session_state['todo_input']
    todos.append(local_todo + '\n')
    st.session_state['todo_input'] = local_todo
    Functions.write_todos(todos)
    st.session_state['todo_input'] = " "

def edit_todo():
    if st.session_state[todo] is True:
        old_todo = todos.index(todo)
        new_todo = st.session_state['todo_input']
        todos[old_todo] = new_todo
        Functions.write_todos(todos)
    else:
        st.warning('Select an item', icon = "⚠️")

st.title('To Do List')
st.subheader('Create your ToDo list')
st.write('<b>Start Creating<b>', '&copy;', unsafe_allow_html=True)
for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key = todo)
    if checkbox:
        todos.pop(index)
        Functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label = '', placeholder = 'Add a ToDo...',
              on_change= add_todo, key = 'todo_input')
# with st.container(horizontal=True):
#     st.button(label='Edit', on_click = edit_todo)
#     st.button(label='Add', on_click = add_todo)

