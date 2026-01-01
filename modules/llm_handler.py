import os
from typing import Generator, Optional
from pathlib import Path


class LLMHandler:
    """
    LLM Handler using llama-cpp-python to load local GGUF models.
    """
    def __init__(self, model_path: str = "models/qwen2.5-coder-7b-instruct-q4_k_m.gguf"):
        self.model_path = model_path
        self.model = None
        self.gpu_available = self._check_gpu_availability()
        
    def _check_gpu_availability(self) -> bool:
        """Check if GPU is available for llama-cpp-python"""
        try:
            import torch
            return torch.cuda.is_available()
        except:
            return False
        
    def load_model(self) -> bool:
        """
        Load local GGUF model using llama-cpp-python.
        """
        try:
            from llama_cpp import Llama
            
            # Check if model file exists
            if not os.path.exists(self.model_path):
                print(f"Error: Model file not found at {self.model_path}")
                return False
            
            print(f"Loading local model from {self.model_path}...")
            print(f"GPU available: {self.gpu_available}")
            
            # Load model with GPU support if available
            self.model = Llama(
                model_path=self.model_path,
                n_ctx=4096,  # Context window
                n_gpu_layers=-1 if self.gpu_available else 0,  # Use all GPU layers if available
                n_threads=os.cpu_count() or 4,
                verbose=False
            )
            
            print("Model loaded successfully from local file!")
            return True
            
        except ImportError:
            print("Error: llama-cpp-python not installed.")
            print("Install it with: pip install llama-cpp-python")
            return False
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def is_model_loaded(self) -> bool:
        """Check if model is loaded"""
        return self.model is not None
    
    def get_gpu_status(self) -> dict:
        """Get GPU status information"""
        try:
            import torch
            if torch.cuda.is_available():
                return {
                    "available": True,
                    "device_name": torch.cuda.get_device_name(0),
                    "device_count": torch.cuda.device_count(),
                    "memory_allocated": f"{torch.cuda.memory_allocated(0) / 1024**3:.2f} GB",
                    "memory_reserved": f"{torch.cuda.memory_reserved(0) / 1024**3:.2f} GB"
                }
        except:
            pass
        return {"available": False}
    
    def create_sql_prompt(self, user_query: str, schema_info: str) -> str:
        """Create SQL generation prompt for Qwen2.5-Coder"""
        prompt = f"""<|im_start|>system
You are a SQL expert. Generate only the SQL query without any explanation or formatting.<|im_end|>
<|im_start|>user
Generate a SQL query to answer: {user_query}

Database Schema:
{schema_info}

Generate ONLY the SQL query.<|im_end|>
<|im_start|>assistant
"""
        return prompt
    
    def generate_sql(self, user_query: str, schema_info: str, stream: bool = False) -> str:
        """Generate SQL query from natural language"""
        if not self.is_model_loaded():
            return "Error: Model not loaded. Please load the model first from the sidebar settings."
        
        try:
            prompt = self.create_sql_prompt(user_query, schema_info)
            
            # Generate SQL using llama-cpp-python
            output = self.model(
                prompt,
                max_tokens=256,
                temperature=0.1,
                top_p=0.9,
                stop=["<|im_end|>", "\n\n"],
                echo=False
            )
            
            # Extract generated text
            sql_query = output['choices'][0]['text'].strip()
            
            # Clean up the query
            sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
            
            # Remove any remaining special tokens
            sql_query = sql_query.replace("<|im_end|>", "").strip()
            
            # Extract just the SELECT statement if multiple lines
            if sql_query and not sql_query.upper().startswith('SELECT'):
                lines = sql_query.split('\n')
                for line in lines:
                    if line.strip().upper().startswith('SELECT'):
                        sql_query = line.strip()
                        break
            
            return sql_query if sql_query else "SELECT * FROM customers LIMIT 5"
            
        except Exception as e:
            return f"Error generating SQL: {str(e)}"
    
    def generate_sql_stream(self, user_query: str, schema_info: str) -> Generator[str, None, None]:
        """Generate SQL with streaming (returns full query for now)"""
        result = self.generate_sql(user_query, schema_info, stream=False)
        yield result
