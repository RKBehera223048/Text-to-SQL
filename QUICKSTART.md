# Quick Start Guide - Text to SQL Application

## ⚡ Fast Setup (Recommended)

### Option 1: Automated Setup Script

```powershell
# Run the setup script (handles everything automatically)
.\setup.ps1
```

The script will:
- ✅ Create Python 3.12 virtual environment
- ✅ Install all dependencies with CUDA support
- ✅ Create necessary directories
- ✅ Optionally download the AI model

---

## 🚀 Manual Setup

If you prefer manual setup or the script fails:

### 1. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install Dependencies

```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Install llama-cpp-python with CUDA (for GPU acceleration)
$env:CMAKE_ARGS="-DLLAMA_CUBLAS=on"
pip install llama-cpp-python --no-cache-dir --force-reinstall --upgrade

# Install other packages
pip install -r requirements.txt
```

### 3. Download AI Model

```powershell
# Install Hugging Face CLI
pip install huggingface-hub

# Create models directory
New-Item -ItemType Directory -Path "models" -Force

# Download model (~4GB - will take time)
huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models
```

---

## 🎯 Running the Application

```powershell
# Activate venv (if not already activated)
.\venv\Scripts\activate

# Run the app
streamlit run app.py
```

The app will open at: **http://localhost:8501**

---

## 📋 First Time Usage

1. **Load the Model**
   - Open sidebar → Settings
   - Click "🔄 Load Model"
   - Wait for confirmation (should show GPU status)

2. **View Database**
   - Click "📊 View Database Schema" to see tables
   - Sample data includes: customers, products, orders

3. **Start Querying**
   - Type questions in plain English
   - Example: "Show me all customers from the USA"
   - View generated SQL and results

---

## ✨ Example Questions

Try these queries:

- "Show me all customers from the USA"
- "What are the top 5 most expensive products?"
- "Calculate total revenue from completed orders"
- "List all orders with their customer names"
- "How many customers are from each country?"
- "Show products with low stock (less than 50)"

---

## 🔧 Troubleshooting

### GPU Not Detected

```powershell
# Reinstall llama-cpp-python with CUDA
$env:CMAKE_ARGS="-DLLAMA_CUBLAS=on"
pip install llama-cpp-python --no-cache-dir --force-reinstall
```

### Model Not Loading

- Verify model path: `models/qwen2.5-coder-7b-instruct-q4_k_m.gguf`
- Check file size: ~4GB
- Ensure enough RAM/VRAM

### Import Errors

```powershell
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## 📁 Project Structure

```
Text_to_SQL/
├── app.py                   # Main application
├── requirements.txt         # Dependencies
├── setup.ps1               # Automated setup script
├── modules/                # Core modules
│   ├── db_handler.py       # Database operations
│   ├── llm_handler.py      # AI model integration
│   ├── query_history.py    # Session management
│   └── ui_components.py    # UI components
├── assets/
│   └── style.css           # Custom styling
├── data/                   # Auto-generated
│   ├── sample.db           # SQLite database
│   └── query_history.json  # Query history
└── models/                 # Download model here
    └── qwen2.5-coder-7b-instruct-q4_k_m.gguf
```

---

## 🎨 Features

- ✅ **Claude-inspired UI** - Clean, minimalist design
- ✅ **GPU Acceleration** - Fast query generation
- ✅ **Chat History** - Track all your queries
- ✅ **Live Execution** - See results instantly
- ✅ **Session Management** - Save and revisit queries
- ✅ **Smart SQL** - Accurate query generation

---

## 📖 Full Documentation

See [README.md](README.md) for detailed documentation.

---

## 💡 Tips

- Use clear, specific questions for best results
- Check database schema before complex queries
- Sessions are saved automatically
- GPU acceleration significantly improves speed
- Model uses ~4-5GB VRAM when loaded

---

**Ready to start?** Run `.\setup.ps1` and you'll be querying in minutes! 🚀
