# 🚀 Docker Quick Reference - Success Story Refiner API

## 📋 **Essential Commands for Team Members**

### **🏗️ Setup & Start**
```bash
# 1. Create .env file with your OpenAI API key
echo "OPENAI_API_KEY=your_key_here" > .env

# 2. Start the application (builds automatically)
docker-compose -f docker-compose.api.yml up -d --build

# 3. Verify it's running
docker ps
```

### **🔍 Monitor & Test**
```bash
# Check container status
docker ps

# View logs
docker logs success-story-api

# Test API health
curl http://localhost:5000/health

# View real-time logs
docker logs -f success-story-api
```

### **🛑 Stop & Restart**
```bash
# Stop application
docker-compose -f docker-compose.api.yml down

# Restart application
docker-compose -f docker-compose.api.yml restart

# Update after code changes
docker-compose -f docker-compose.api.yml down
docker-compose -f docker-compose.api.yml up -d --build
```

### **🧹 Cleanup**
```bash
# Remove containers and images
docker-compose -f docker-compose.api.yml down
docker rmi success-story-api

# Clean up unused Docker resources
docker system prune
```

---

## 🌐 **Access Points**

| Service | URL |
|---------|-----|
| **API Base** | http://localhost:5000 |
| **Health Check** | http://localhost:5000/health |
| **API Documentation** | http://localhost:5000/docs |
| **Alternative Docs** | http://localhost:5000/redoc |

---

## 📝 **Quick API Test**

### **PowerShell (Windows)**
```powershell
# Health check
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get

# Test story refinement
$body = @{
    story = "We implemented automated testing which reduced bugs by 90% and improved deployment confidence."
    template_choice = "style1"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/refine" -Method Post -Body $body -ContentType "application/json"
```

### **Bash/Terminal (Linux/Mac)**
```bash
# Health check
curl http://localhost:5000/health

# Test story refinement
curl -X POST "http://localhost:5000/refine" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "We implemented automated testing which reduced bugs by 90% and improved deployment confidence.",
    "template_choice": "style1"
  }'
```

---

## 🚨 **Troubleshooting**

| Problem | Solution |
|---------|----------|
| **Port 5000 in use** | Change ports in `docker-compose.api.yml` to `"8080:5000"` |
| **Container won't start** | Check logs: `docker logs success-story-api` |
| **API key error** | Verify `.env` file contains valid `OPENAI_API_KEY` |
| **Permission denied** | Run with `sudo` (Linux/Mac) or as Administrator (Windows) |

---

## 📋 **Required Files**

Ensure these files exist:
- ✅ `docker-compose.api.yml`
- ✅ `Dockerfile.api`
- ✅ `app_api_only.py`
- ✅ `requirements.txt`
- ✅ `.env` (create with your API key)

---

## 🎯 **One-Command Setup**

```bash
# Complete setup for new users
git clone <repository-url> && cd Engage-Usecases && echo "OPENAI_API_KEY=your_key_here" > .env && docker-compose -f docker-compose.api.yml up -d --build
```

**Replace `your_key_here` with your actual OpenAI API key!**

---

## 📞 **Support**

- **View logs**: `docker logs success-story-api`
- **Test health**: http://localhost:5000/health
- **API docs**: http://localhost:5000/docs
- **Postman collection**: Import `postman_collection_api_only.json`