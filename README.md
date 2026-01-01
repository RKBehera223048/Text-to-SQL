# Text to SQL - AI-Powered Query Generator

A high-end, ultra-minimalist AI chat application inspired by Claude's web interface that converts natural language queries to SQL and executes them on a database.

## Features

✨ **Claude-Inspired UI** - Ultra-minimalist design with typography focus  
🚀 **GPU Acceleration** - Runs Qwen2.5-Coder 7B on NVIDIA GPU  
💬 **Chat Interface** - Conversation-style query experience  
📊 **Live Query Execution** - Execute SQL and see results instantly  
🕐 **Query History** - Track all your queries like Claude's conversation history  
🎯 **Smart SQL Generation** - Convert plain English to accurate SQL queries  

## Project Structure

```
Text_to_SQL/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── modules/
│   ├── __init__.py
│   ├── llm_handler.py       # Qwen2.5-Coder integration with GPU
│   ├── db_handler.py        # Database connection & execution
│   ├── query_history.py     # Chat history management
│   └── ui_components.py     # Reusable UI components
├── assets/
│   └── style.css            # Custom CSS for ultra-minimalist design
├── data/
│   ├── sample.db            # SQLite demo database (auto-generated)
│   └── query_history.json   # Query history storage (auto-generated)
└── models/                   # Model directory (create and download model here)
```

## Setup Instructions

### Prerequisites

- Python 3.12
- NVIDIA GPU with CUDA support (for GPU acceleration)
- Git (for cloning)

### Step 1: Create Virtual Environment

Open PowerShell and navigate to the project directory:

```bash
# Navigate to project directory
cd c:\Users\Rasak\Desktop\coding\Text_to_SQL

# Create virtual environment with Python 3.12
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate
```

### Step 2: Install Dependencies

**Important:** For GPU support, you need to install `llama-cpp-python` with CUDA support.

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install llama-cpp-python with CUDA support
$env:CMAKE_ARGS="-DLLAMA_CUBLAS=on"
pip install llama-cpp-python --no-cache-dir --force-reinstall --upgrade

# Install other dependencies
pip install -r requirements.txt
```

**Note:** If you encounter issues with CUDA compilation, ensure you have:
- Visual Studio Build Tools installed
- CUDA Toolkit installed
- CMake installed

### Step 3: Download the Model

Download the Qwen2.5-Coder 7B Q4_K_M model from Hugging Face:

```bash
# Install Hugging Face CLI (if not already installed)
pip install huggingface-hub

# Create models directory
New-Item -ItemType Directory -Path "models" -Force

# Download the model (this will take some time, ~4GB)
huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models
```

The model will be saved to `models/qwen2.5-coder-7b-instruct-q4_k_m.gguf`.

### Step 4: Run the Application

```bash
# Make sure virtual environment is activated
.\venv\Scripts\activate

# Run Streamlit app
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`.

## Usage

### First Time Setup

1. **Load the Model**: 
   - Open the sidebar (should be open by default)
   - Expand "⚙️ Settings"
   - Verify the model path is correct: `models/qwen2.5-coder-7b-instruct-q4_k_m.gguf`
   - Click "🔄 Load Model"
   - Wait for the model to load (this may take a minute)
   - You should see "Model loaded successfully!" and GPU status should show your NVIDIA GPU

2. **View Database Schema**:
   - In Settings, click "📊 View Database Schema" to see available tables
   - The sample database includes: customers, products, orders, and order_items

### Querying the Database

1. **Ask Questions in Plain English**:
   - Type your question in the chat input at the bottom
   - Example: "Show me all customers from the USA"
   - The AI will generate SQL and execute it automatically

2. **Example Questions**:
   - "What are the top 5 most expensive products?"
   - "Calculate total revenue from completed orders"
   - "List all orders with their customer names and total amounts"
   - "How many customers do we have from each country?"

3. **View Results**:
   - The generated SQL query will be displayed
   - Query results appear in a formatted table
   - Number of rows returned is shown

### Session Management

- **New Session**: Click "➕ New Session" to start fresh
- **Switch Sessions**: Click on any session in the history to view past queries
- **Delete Session**: Click 🗑️ next to a session to remove it

## Sample Database Schema

The application automatically creates a sample SQLite database with the following tables:

### customers
- customer_id (PRIMARY KEY)
- customer_name
- email
- country
- signup_date

### products
- product_id (PRIMARY KEY)
- product_name
- category
- price
- stock_quantity

### orders
- order_id (PRIMARY KEY)
- customer_id (FOREIGN KEY)
- order_date
- total_amount
- status

### order_items
- order_item_id (PRIMARY KEY)
- order_id (FOREIGN KEY)
- product_id (FOREIGN KEY)
- quantity
- unit_price

## GPU Acceleration

The application is configured to use your NVIDIA GPU for faster inference:

- Check GPU status in the sidebar under Settings
- If GPU is not detected, the model will run on CPU (slower)
- GPU memory usage is displayed in real-time

## Troubleshooting

### Model Not Loading
- Ensure the model file exists at the specified path
- Check that you have enough RAM/VRAM (model requires ~4-5GB)
- Verify CUDA is properly installed if using GPU

### GPU Not Detected
- Install CUDA Toolkit
- Reinstall `llama-cpp-python` with CUDA support using the CMAKE_ARGS flag
- Check NVIDIA drivers are up to date

### Slow Performance
- Enable GPU acceleration (see Settings)
- Reduce context window if needed
- Close other GPU-intensive applications

### Installation Issues
- Use Python 3.12 specifically
- Ensure Visual Studio Build Tools are installed (for compiling llama-cpp-python)
- Try running PowerShell as Administrator

## Configuration

You can customize the application by modifying:

- **Model Settings**: Edit `modules/llm_handler.py` to adjust `n_ctx`, `temperature`, etc.
- **Database**: Replace `data/sample.db` with your own SQLite database
- **UI Styling**: Modify `assets/style.css` for custom design
- **Query Safety**: Edit `modules/db_handler.py` to adjust allowed SQL operations

## Technologies Used

- **Streamlit** - Web application framework
- **llama-cpp-python** - GGUF model inference with CUDA support
- **Qwen2.5-Coder 7B** - State-of-the-art code generation model
- **SQLAlchemy** - Database abstraction
- **Pandas** - Data manipulation
- **PyTorch** - GPU utilities

## License

This project is for educational and demonstration purposes.

## Credits

- UI Design inspired by Anthropic's Claude
- Model: Qwen2.5-Coder by Alibaba Cloud
- Built with ❤️ using Streamlit
