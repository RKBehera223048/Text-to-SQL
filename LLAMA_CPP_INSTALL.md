# llama-cpp-python Installation Guide

## ❌ Problem
The compilation of llama-cpp-python failed due to missing Visual Studio Build Tools (C++ compiler).

```
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
```

## 🎯 Quick Solutions (Choose One)

### ✅ Option 1: CPU Version (RECOMMENDED FOR NOW)

Install the CPU version to get your app running immediately. It's slower but requires no compilation:

```powershell
pip install llama-cpp-python
```

**Pros:**
- ✅ Works immediately
- ✅ No compilation needed
- ✅ No Visual Studio required
- ✅ App fully functional

**Cons:**
- ⚠️ Slower query generation (5-10 seconds vs 1-3 seconds)
- ⚠️ No GPU acceleration

---

### 🚀 Option 2: Pre-built CUDA Wheel (Best for GPU)

Download a pre-compiled wheel with CUDA support:

**For Python 3.12 + CUDA 12.1:**

1.  Visit: https://github.com/jllllll/llama-cpp-python-cuBLAS-wheels/releases
2. Find release for Python 3.12 (cp312) and CUDA 12.1
3. Download the `.whl` file (e.g., `llama_cpp_python-0.x.x-cp312-cp312-win_amd64.whl`)
4. Install:

```powershell
pip install path\to\downloaded\llama_cpp_python-0.x.x-cp312-cp312-win_amd64.whl
```

**Alternative sources:**
- https://huggingface.co/dougeeai/llama-cpp-python-wheels
- https://github.com/abetlen/llama-cpp-python/releases

---

### 🔧 Option 3: Install Visual Studio Build Tools

If you want to compile from source with CUDA:

**Step 1: Install Visual Studio Build Tools**

1. Download: https://visualstudio.microsoft.com/downloads/
2. Scroll to "Build Tools for Visual Studio 2022" 
3. Click Download
4. Run installer
5. Select "Desktop development with C++"  
6. Click Install (~7GB disk space, ~30 min)

**Step 2: Install CUDA Toolkit**

1. Download: https://developer.nvidia.com/cuda-downloads
2. Select Windows > x86_64 > 11/10 > exe(local)
3. Install CUDA Toolkit 12.1 or 12.2

**Step 3: Install CMake**

```powershell
winget install Kitware.CMake
```

Or download from: https://cmake.org/download/

**Step 4: Restart PowerShell**

Close and reopen PowerShell to refresh environment variables

**Step 5: Install with CUDA**

```powershell
$env:CMAKE_ARGS="-DLLAMA_CUBLAS=on"
$env:FORCE_CMAKE="1"
pip install llama-cpp-python --no-cache-dir --force-reinstall --verbose
```

---

## 🎯 RECOMMENDED IMMEDIATE ACTION

**Install CPU version NOW to test your app:**

```powershell
# In your activated venv (should already be activated):
pip install llama-cpp-python
```

This gets your app running immediately. You can always upgrade to GPU later.

---

## 📥 Next Steps After Installation

### 1. Download the AI Model

```powershell
# Create models directory
New-Item -ItemType Directory -Path "models" -Force

# Download Qwen2.5-Coder (~4GB)
huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models
```

### 2. Run Your Application

```powershell
streamlit run app.py
```

### 3. Test It Out

1. Open browser at http://localhost:8501
2. Sidebar > Settings > Click "🔄 Load Model"
3. Wait for model to load
4. Ask a question: "Show me all customers from the USA"

---

## 🔄 Upgrading to GPU Later

Once you have Visual Studio Build Tools installed, you can upgrade:

```powershell
pip uninstall llama-cpp-python
$env:CMAKE_ARGS="-DLLAMA_CUBLAS=on"
pip install llama-cpp-python --no-cache-dir --force-reinstall
```

Or download a pre-built wheel as described in Option 2.

---

## ℹ️ Performance Comparison

| Version | Query Generation Time | Setup Difficulty |
|---------|----------------------|------------------|
| CPU     | 5-10 seconds        | Easy ✅          |
| GPU (CUDA) | 1-3 seconds      | Medium-Hard ⚠️  |

The app will work perfectly fine with CPU - just a bit slower on query generation.

---

## 🆘 If You Get Stuck

**Simplest path to get running:**
1. Install CPU version: `pip install llama-cpp-python`
2. Download model (see above)
3. Run app: `streamlit run app.py`
4. Start querying!

You can always add GPU support later after setting up Visual Studio Build Tools.
