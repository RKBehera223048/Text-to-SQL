import streamlit as st
import pandas as pd
from datetime import datetime


def render_message_container(role: str, content: str, sql_query: str = None, result_df: pd.DataFrame = None):
    if role == "user":
        with st.chat_message("user"):
            st.markdown(content)
    else:
        with st.chat_message("assistant"):
            if sql_query:
                st.markdown("**Generated SQL Query:**")
                st.code(sql_query, language="sql")
            
            if result_df is not None and not result_df.empty:
                st.markdown("**Query Results:**")
                st.dataframe(result_df, use_container_width=True)
                
                st.markdown(f"*{len(result_df)} row(s) returned*")
            elif result_df is not None and result_df.empty:
                st.info("Query executed successfully but returned no results.")
            
            if content and not sql_query:
                st.markdown(content)


def render_session_item(session_id: str, title: str, query_count: int, is_current: bool):
    """Render a chat session item in Gemini style"""
    return {
        'title': title,
        'query_count': query_count,
        'is_current': is_current
    }

def render_gemini_session_card(session_id: str, title: str, timestamp: str, is_current: bool):
    """Render a session card in Google Gemini style"""
    bg_color = "rgba(59, 130, 246, 0.1)" if is_current else "transparent"
    border = "1px solid rgba(59, 130, 246, 0.3)" if is_current else "1px solid transparent"
    
    # Truncate title if too long
    display_title = title if len(title) <= 35 else title[:32] + "..."
    
    # Format timestamp to relative time
    time_str = format_relative_time(timestamp)
    
    return f"""
    <div class="gemini-session-card" style="
        background: {bg_color};
        border: {border};
        border-radius: 0.5rem;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        cursor: pointer;
        transition: all 0.2s ease;
    ">
        <div style="display: flex; align-items: center; gap: 0.75rem;">
            <div style="font-size: 1.125rem;">💬</div>
            <div style="flex: 1; min-width: 0;">
                <div style="color: #e5e5e5; font-size: 0.875rem; font-weight: 400; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                    {display_title}
                </div>
                <div style="color: #a0a0a0; font-size: 0.75rem; margin-top: 0.125rem;">
                    {time_str}
                </div>
            </div>
        </div>
    </div>
    """

def format_relative_time(iso_timestamp: str) -> str:
    """Format timestamp to relative time like '2 hours ago'"""
    try:
        from datetime import datetime
        dt = datetime.fromisoformat(iso_timestamp)
        now = datetime.now()
        diff = now - dt
        
        if diff.days > 0:
            if diff.days == 1:
                return "Yesterday"
            elif diff.days < 7:
                return f"{diff.days} days ago"
            else:
                return dt.strftime("%b %d")
        
        hours = diff.seconds // 3600
        if hours > 0:
            return f"{hours}h ago"
        
        minutes = diff.seconds // 60
        if minutes > 0:
            return f"{minutes}m ago"
        
        return "Just now"
    except:
        return "Recent"


def render_gpu_status_card(gpu_info: dict):
    if gpu_info.get("available", False):
        st.success("🚀 GPU Acceleration Active")
        with st.expander("GPU Details"):
            st.write(f"**Device:** {gpu_info.get('device_name', 'Unknown')}")
            st.write(f"**Memory Allocated:** {gpu_info.get('memory_allocated', 'N/A')}")
            st.write(f"**Memory Reserved:** {gpu_info.get('memory_reserved', 'N/A')}")
    else:
        st.warning("⚠️ Running on CPU (slower)")


def render_loading_animation():
    return st.empty()


def format_timestamp(iso_timestamp: str) -> str:
    try:
        dt = datetime.fromisoformat(iso_timestamp)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return iso_timestamp


def render_sidebar_header():
    st.sidebar.markdown("""
        <div style="padding: 0.75rem 0 1.5rem 0;">
            <h1 style="margin: 0; font-size: 1.5rem; font-weight: 400; color: #e5e5e5;">Text to SQL</h1>
        </div>
    """, unsafe_allow_html=True)


def render_welcome_screen():
    st.markdown("""
        <div style="text-align: center; padding: 4rem 2rem;">
            <h1 style="font-size: 2.5rem; font-weight: 300; margin-bottom: 1rem; color: #1a1a1a;">
                Text to SQL
            </h1>
            <p style="font-size: 1.125rem; color: #666; margin-bottom: 2rem; font-weight: 300;">
                Transform your questions into SQL queries with AI
            </p>
            <p style="font-size: 0.875rem; color: #999;">
                Ask a question about the database in plain English
            </p>
        </div>
    """, unsafe_allow_html=True)


def render_error_message(error_text: str):
    st.error(f"❌ {error_text}")


def render_info_message(info_text: str):
    st.info(f"ℹ️ {info_text}")
