import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class QueryHistory:
    def __init__(self, history_file: str = "data/query_history.json"):
        self.history_file = history_file
        self.current_session_id = None
        self.sessions = self._load_history()
    
    def _load_history(self) -> Dict:
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}
    
    def _save_history(self):
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.sessions, f, indent=2, ensure_ascii=False)
    
    def create_new_session(self, title: str = None) -> str:
        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        if title is None:
            title = f"Session {len(self.sessions) + 1}"
        
        self.sessions[session_id] = {
            "title": title,
            "created_at": datetime.now().isoformat(),
            "queries": []
        }
        self.current_session_id = session_id
        self._save_history()
        return session_id
    
    def add_query(self, user_query: str, sql_query: str, result_preview: str, success: bool):
        if self.current_session_id is None:
            self.create_new_session()
        
        query_entry = {
            "timestamp": datetime.now().isoformat(),
            "user_query": user_query,
            "sql_query": sql_query,
            "result_preview": result_preview,
            "success": success
        }
        
        self.sessions[self.current_session_id]["queries"].append(query_entry)
        self._save_history()
    
    def get_session(self, session_id: str) -> Optional[Dict]:
        return self.sessions.get(session_id)
    
    def get_all_sessions(self) -> List[Dict]:
        sessions_list = []
        for session_id, session_data in self.sessions.items():
            sessions_list.append({
                "session_id": session_id,
                **session_data
            })
        return sorted(sessions_list, key=lambda x: x['created_at'], reverse=True)
    
    def set_current_session(self, session_id: str):
        if session_id in self.sessions:
            self.current_session_id = session_id
            return True
        return False
    
    def get_current_session_queries(self) -> List[Dict]:
        if self.current_session_id and self.current_session_id in self.sessions:
            return self.sessions[self.current_session_id]["queries"]
        return []
    
    def update_session_title(self, session_id: str, new_title: str):
        if session_id in self.sessions:
            self.sessions[session_id]["title"] = new_title
            self._save_history()
    
    def delete_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]
            if self.current_session_id == session_id:
                self.current_session_id = None
            self._save_history()
    
    def get_session_summary(self, session_id: str) -> str:
        session = self.get_session(session_id)
        if session:
            query_count = len(session["queries"])
            return f"{session['title']} ({query_count} {'query' if query_count == 1 else 'queries'})"
        return "Unknown session"
