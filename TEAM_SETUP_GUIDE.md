# 🚀 Team Setup Guide - Success Story Refiner API

## 📋 **Quick Start for Team Members**

### **Prerequisites**
1. Install Docker Desktop: https://docker.com
2. Clone this repository
3. Create `.env` file with your OpenAI API key

### **One-Command Setup**
```bash
# Navigate to project directory and run:
docker-compose -f docker-compose.api.yml up -d --build
```

---

## 🎯 **Essential Commands**

### **🏗️ Start the Application**
```bash
# Method 1: Docker Compose (Recommended)
docker-compose -f docker-compose.api.yml up -d --build

# Method 2: Manual Docker Build & Run
docker build -f Dockerfile.api -t success-story-api .
docker run -d --name success-story-api -p 5000:5000 --env-file .env success-story-api
```

### **🔍 Check Status**
```bash
# View running containers
docker ps

# Check application logs
docker logs success-story-api

# Test API health
curl http://localhost:5000/health
```

### **🛑 Stop the Application**
```bash
# Using Docker Compose
docker-compose -f docker-compose.api.yml down

# Manual stop
docker stop success-story-api
docker rm success-story-api
```

### **🔄 Restart/Update**
```bash
# Quick restart
docker-compose -f docker-compose.api.yml restart

# Update after code changes
docker-compose -f docker-compose.api.yml down
docker-compose -f docker-compose.api.yml up -d --build
```

---

## 📋 **Required Files Checklist**

Ensure these files exist in your project directory:
- ✅ `docker-compose.api.yml`
- ✅ `Dockerfile.api`  
- ✅ `app_api_only.py`
- ✅ `requirements.txt`
- ✅ `.env` (create this with your API key)

### **Create .env File**
```bash
# Create .env file with your OpenAI API key
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
echo "LLM_MODEL=gpt-4o-mini" >> .env
echo "LLM_TEMPERATURE=0.2" >> .env
echo "PORT=5000" >> .env
```

---

## 🌐 **Access Points After Setup**

| Service | URL | Purpose |
|---------|-----|---------|
| API Base | http://localhost:5000 | Main API endpoint |
| Health Check | http://localhost:5000/health | Verify API status |
| Documentation | http://localhost:5000/docs | Interactive API docs |
| Alternative Docs | http://localhost:5000/redoc | Alternative documentation |

---

## 🧪 **Quick API Test**

### **PowerShell Test**
```powershell
# Test health endpoint
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get

# Test story refinement
$body = @{
    story = "We implemented automated testing which reduced bugs by 90% and improved deployment confidence across all environments."
    template_choice = "style1"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/refine" -Method Post -Body $body -ContentType "application/json"
```

### **cURL Test**
```bash
# Test health endpoint
curl http://localhost:5000/health

# Test story refinement
curl -X POST "http://localhost:5000/refine" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "We implemented automated testing which reduced bugs by 90% and improved deployment confidence across all environments.",
    "template_choice": "style1"
  }'
```

---

## 📝 **API Endpoints Available**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check and configuration |
| POST | `/refine` | Main refinement (supports all templates) |
| POST | `/style1` | Situation-Task-Action-Result template |
| POST | `/style2` | Before-After-Impact template |
| POST | `/style3` | Situation + Links template |

### **Request Format**
```json
{
  "story": "Your success story (minimum 50 characters)",
  "template_choice": "style1"
}
```

### **Response Format**
```json
{
  "refined_html": "<html>...</html>",
  "template_used": "style1",
  "success": true,
  "message": "Story refined successfully"
}
```

---

## 🚨 **Troubleshooting**

### **Container Won't Start**
```bash
# Check logs for errors
docker logs success-story-api

# Check if port 5000 is in use
netstat -an | findstr :5000
```

### **API Returns Errors**
```bash
# Verify .env file exists and has API key
cat .env

# Check container environment
docker exec success-story-api printenv OPENAI_API_KEY
```

### **Permission Issues**
```bash
# On Linux/Mac, fix file permissions
chmod +x docker-compose.api.yml
sudo chown -R $USER:$USER .
```

### **Port Already in Use**
```bash
# Change port in docker-compose.api.yml
# Edit the ports section: "8080:5000" instead of "5000:5000"
# Then restart
docker-compose -f docker-compose.api.yml down
docker-compose -f docker-compose.api.yml up -d
```

---

## 📞 **Support & Testing Tools**

### **Postman Testing**
1. Import: `postman_collection_api_only.json`
2. Set base URL: `http://localhost:5000`
3. Test all endpoints

### **Development Mode**
```bash
# Run with live reload (for development)
docker-compose -f docker-compose.api.yml up --build

# View logs in real-time
docker-compose -f docker-compose.api.yml logs -f
```

### **Production Deployment**
```bash
# Ensure proper environment variables
# Run in detached mode
docker-compose -f docker-compose.api.yml up -d --build

# Set up auto-restart
# (already configured in docker-compose.api.yml)
```

---

## 🎯 **Complete Setup Script**

Save this as `setup.sh` (Linux/Mac) or `setup.bat` (Windows):

### **Linux/Mac (setup.sh)**
```bash
#!/bin/bash
echo "Setting up Success Story Refiner API..."

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker Desktop."
    exit 1
fi

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
    echo "LLM_MODEL=gpt-4o-mini" >> .env
    echo "LLM_TEMPERATURE=0.2" >> .env
    echo "PORT=5000" >> .env
    echo "⚠️  Please edit .env file and add your OpenAI API key"
    exit 1
fi

# Build and start
echo "🚀 Building and starting API..."
docker-compose -f docker-compose.api.yml up -d --build

# Wait a few seconds
sleep 10

# Test health
echo "🔍 Testing API health..."
if curl -s http://localhost:5000/health > /dev/null; then
    echo "✅ API is running successfully!"
    echo "🌐 Access points:"
    echo "   - API: http://localhost:5000"
    echo "   - Docs: http://localhost:5000/docs"
    echo "   - Health: http://localhost:5000/health"
else
    echo "❌ API health check failed. Check logs:"
    docker logs success-story-api
fi
```

### **Windows (setup.bat)**
```batch
@echo off
echo Setting up Success Story Refiner API...

REM Check if .env exists
if not exist .env (
    echo Creating .env file...
    echo OPENAI_API_KEY=your_openai_api_key_here > .env
    echo LLM_MODEL=gpt-4o-mini >> .env
    echo LLM_TEMPERATURE=0.2 >> .env
    echo PORT=5000 >> .env
    echo Please edit .env file and add your OpenAI API key
    pause
    exit /b 1
)

REM Build and start
echo Building and starting API...
docker-compose -f docker-compose.api.yml up -d --build

REM Wait
timeout /t 10 /nobreak

REM Test
echo Testing API...
powershell -Command "try { Invoke-RestMethod -Uri 'http://localhost:5000/health' -Method Get; Write-Host 'API is running successfully!' } catch { Write-Host 'API health check failed' }"

echo Access points:
echo - API: http://localhost:5000
echo - Docs: http://localhost:5000/docs
echo - Health: http://localhost:5000/health
pause
```

---

## 📋 **Summary for Team Members**

1. **Install Docker Desktop**
2. **Clone repository**
3. **Create .env file with OpenAI API key**
4. **Run: `docker-compose -f docker-compose.api.yml up -d --build`**
5. **Test: Open http://localhost:5000/docs**
6. **Import Postman collection for testing**

**That's it! The API is ready to use.** 🎉