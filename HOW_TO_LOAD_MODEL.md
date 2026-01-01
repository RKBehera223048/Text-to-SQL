# 🎯 How to Load the Model

## Step-by-Step Instructions

### 1. Open the Sidebar
- Look at the **left side** of your browser
- You should see a sidebar (if not, click the **>** arrow in top-left)

### 2. Expand Settings
- In the sidebar, click on **"⚙️ Settings"** to expand it

### 3. Click Load Model
- You'll see a button labeled **"🔄 Load Model"**
- Click it

### 4. Wait for Download
- **First time only**: Model downloads (~3GB, takes 2-3 minutes)
- You'll see a progress indicator
- **Subsequent runs**: Loads instantly from cache

### 5. Success!
- You'll see a success message
- GPU status will show your NVIDIA GPU

### 6. Start Querying
- Type in the chat input at the bottom
- Example: "Show me all customers from the USA"

---

## ⚠️ Troubleshooting

### If model fails to load:

**Check Internet Connection**
- Model needs to download first time

**Check Disk Space**
- Need ~3GB free space

**Try Again**
- Click "🔄 Load Model" again if it fails

---

## What Model is Being Used?

- **Model**: defog/sqlcoder-7b-2
- **Size**: ~3GB
- **Type**: SQL-specialized language model
- **Performance**: 2-4 seconds per query with GPU

---

## Expected Timeline

1. Click Load Model: **Immediate**
2. Download (first time): **2-3 minutes**
3. Loading into memory: **30-60 seconds**
4. Ready to query: **Total 3-5 minutes first time**

After first load, subsequent loads take only 30-60 seconds!

---

## 🎉 Once Loaded

Try these queries:
- "Show me all customers from the USA"
- "What are the top 5 most expensive products?"
- "Calculate total revenue from completed orders"
- "List all orders with customer names"
