import streamlit as st
import os
import sys
from pathlib import Path

from modules.db_handler import DatabaseHandler
from modules.llm_handler import LLMHandler
from modules.query_history import QueryHistory
from modules.ui_components import (
    render_message_container,
    render_session_item,
    render_gemini_session_card,
    format_relative_time,
    render_gpu_status_card,
    render_welcome_screen,
    render_error_message,
    render_info_message,
    render_sidebar_header
)


st.set_page_config(
    page_title="Text to SQL",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_css():
    css_path = Path("assets/style.css")
    if css_path.exists():
        with open(css_path, encoding='utf-8') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)


load_css()


@st.cache_resource
def initialize_database():
    return DatabaseHandler()


@st.cache_resource
def initialize_llm():
    return LLMHandler()


def initialize_session_state():
    if 'query_history' not in st.session_state:
        st.session_state.query_history = QueryHistory()
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'db_handler' not in st.session_state:
        st.session_state.db_handler = initialize_database()
    
    if 'llm_handler' not in st.session_state:
        st.session_state.llm_handler = initialize_llm()
    
    if 'model_loaded' not in st.session_state:
        st.session_state.model_loaded = False
    
    if 'current_session_id' not in st.session_state:
        st.session_state.current_session_id = None


def render_sidebar():
    with st.sidebar:
        render_sidebar_header()
        
        # Gemini-style New Chat button
        st.markdown("""
            <style>
            .new-chat-btn {
                background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
                border: none;
                border-radius: 0.75rem;
                padding: 0.875rem 1.25rem;
                width: 100%;
                color: white;
                font-weight: 500;
                font-size: 0.9375rem;
                cursor: pointer;
                transition: all 0.3s ease;
                box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
                margin-bottom: 1.5rem;
            }
            .new-chat-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
            }
            </style>
        """, unsafe_allow_html=True)
        
        if st.button("✨ New Chat", use_container_width=True, key="new_chat_btn"):
            session_id = st.session_state.query_history.create_new_session()
            st.session_state.current_session_id = session_id
            st.session_state.messages = []
            st.rerun()
        
        # Recent sessions section
        sessions = st.session_state.query_history.get_all_sessions()
        
        if sessions:
            st.markdown("""
                <div style="margin-bottom: 1rem;">
                    <h3 style="font-size: 0.75rem; font-weight: 600; text-transform: uppercase; 
                               letter-spacing: 0.05em; color: #a0a0a0; margin: 0;">Recent</h3>
                </div>
            """, unsafe_allow_html=True)
            
            # Display sessions with Gemini-style cards
            for session in sessions[:15]:
                session_id = session['session_id']
                title = session['title']
                timestamp = session.get('created_at', '')
                is_current = session_id == st.session_state.current_session_id
                
                # Create container for each session
                col1, col2 = st.columns([5, 1])
                
                with col1:
                    # Truncate title for button display
                    display_title = title if len(title) <= 35 else title[:32] + "..."
                    time_str = format_relative_time(timestamp)
                    
                    # Button label with icon and info
                    button_label = f"💬 {display_title}"
                    if time_str:
                        button_label = f"💬 {display_title}\n{time_str}"
                    
                    # Use button as the clickable element
                    button_type = "primary" if is_current else "secondary"
                    if st.button(button_label, key=f"session_{session_id}", 
                               use_container_width=True, help=title, 
                               type=button_type if is_current else "secondary"):
                        st.session_state.current_session_id = session_id
                        st.session_state.query_history.set_current_session(session_id)
                        load_session_messages(session_id)
                        st.rerun()
                
                with col2:
                    # Delete button with icon
                    if st.button("🗑️", key=f"delete_{session_id}", help="Delete chat"):
                        st.session_state.query_history.delete_session(session_id)
                        if st.session_state.current_session_id == session_id:
                            st.session_state.current_session_id = None
                            st.session_state.messages = []
                        st.rerun()
        
        # Settings at bottom
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        
        with st.expander("⚙️ Settings", expanded=False):
            gpu_info = st.session_state.llm_handler.get_gpu_status()
            render_gpu_status_card(gpu_info)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("📊 View Database Schema"):
                schema = st.session_state.db_handler.get_schema_info()
                st.code(schema, language="text")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            model_path = st.text_input(
                "Model Path",
                value="models/qwen2.5-coder-7b-instruct-q4_k_m.gguf",
                help="Path to the GGUF model file"
            )
            
            if st.button("🔄 Load Model"):
                with st.spinner("Loading model..."):
                    st.session_state.llm_handler.model_path = model_path
                    success = st.session_state.llm_handler.load_model()
                    if success:
                        st.session_state.model_loaded = True
                        st.success("Model loaded successfully!")
                    else:
                        st.error("Failed to load model. Please check the path.")


def load_session_messages(session_id):
    session = st.session_state.query_history.get_session(session_id)
    if session:
        st.session_state.messages = []
        for query in session['queries']:
            st.session_state.messages.append({
                "role": "user",
                "content": query['user_query']
            })
            st.session_state.messages.append({
                "role": "assistant",
                "sql_query": query['sql_query'],
                "result_preview": query['result_preview'],
                "success": query['success']
            })


def main():
    initialize_session_state()
    
    render_sidebar()
    
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h1 style="font-size: 2rem; font-weight: 300; margin: 0; color: #1a1a1a;">
                Text to SQL
            </h1>
            <p style="font-size: 0.875rem; color: #999; margin-top: 0.5rem; font-weight: 300;">
                AI-powered natural language to SQL converter
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.model_loaded:
        st.warning("⚠️ Model not loaded. Please load the model from the sidebar settings to start querying.")
        
        with st.expander("📖 How to get started", expanded=True):
            st.markdown("""
                **Step 1: Download the Model**
                
                You need to download the Qwen2.5-Coder 7B Q4_K_M model:
                
                ```bash
                # Install Hugging Face CLI
                pip install huggingface-hub
                
                # Download the model
                huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models
                ```
                
                **Step 2: Load the Model**
                
                Go to Settings in the sidebar and click "Load Model" button.
                
                **Step 3: Start Querying**
                
                Ask questions in plain English about the database!
            """)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        with st.expander("💾 Sample Database Info"):
            schema = st.session_state.db_handler.get_schema_info()
            st.code(schema, language="text")
    
    if len(st.session_state.messages) == 0 and st.session_state.model_loaded:
        render_welcome_screen()
        
        st.markdown("**Example Questions:**")
        example_questions = [
            "Show me all customers from the USA",
            "What are the top 5 most expensive products?",
            "Calculate total revenue from completed orders",
            "List all orders with their customer names and total amounts"
        ]
        
        cols = st.columns(2)
        for idx, question in enumerate(example_questions):
            with cols[idx % 2]:
                if st.button(question, key=f"example_{idx}", use_container_width=True):
                    process_query(question)
    
    for message in st.session_state.messages:
        if message["role"] == "user":
            render_message_container("user", message["content"])
        else:
            result_df = None
            if message.get("success") and message.get("result_preview"):
                import pandas as pd
                try:
                    result_df = pd.read_json(message["result_preview"])
                except:
                    result_df = None
            
            render_message_container(
                "assistant",
                "",
                sql_query=message.get("sql_query"),
                result_df=result_df
            )
    
    if prompt := st.chat_input("Ask a question about the database...", disabled=not st.session_state.model_loaded):
        process_query(prompt)


def process_query(user_query: str):
    if st.session_state.current_session_id is None:
        st.session_state.current_session_id = st.session_state.query_history.create_new_session(
            title=user_query[:50] + "..." if len(user_query) > 50 else user_query
        )
    
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    with st.chat_message("user"):
        st.markdown(user_query)
    
    with st.chat_message("assistant"):
        with st.spinner("Generating SQL query..."):
            schema_info = st.session_state.db_handler.get_schema_info()
            sql_query = st.session_state.llm_handler.generate_sql(user_query, schema_info)
        
        st.markdown("**Generated SQL Query:**")
        st.code(sql_query, language="sql")
        
        with st.spinner("Executing query..."):
            success, result_df, error = st.session_state.db_handler.execute_query(sql_query)
        
        if success and result_df is not None:
            if not result_df.empty:
                st.markdown("**Query Results:**")
                st.dataframe(result_df, use_container_width=True)
                st.markdown(f"*{len(result_df)} row(s) returned*")
                
                result_preview = result_df.to_json()
            else:
                st.info("Query executed successfully but returned no results.")
                result_preview = ""
            
            st.session_state.query_history.add_query(
                user_query=user_query,
                sql_query=sql_query,
                result_preview=result_preview,
                success=True
            )
            
            st.session_state.messages.append({
                "role": "assistant",
                "sql_query": sql_query,
                "result_preview": result_preview,
                "success": True
            })
        else:
            render_error_message(error or "Query execution failed")
            
            st.session_state.query_history.add_query(
                user_query=user_query,
                sql_query=sql_query,
                result_preview=error or "Query execution failed",
                success=False
            )
            
            st.session_state.messages.append({
                "role": "assistant",
                "sql_query": sql_query,
                "result_preview": error,
                "success": False
            })


if __name__ == "__main__":
    main()
