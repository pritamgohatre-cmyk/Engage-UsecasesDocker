# 🚀 Success Story Refiner API

A **Docker-containerized API-only** FastAPI application that uses OpenAI's GPT models to refine and format project success stories into professional, well-structured HTML documents. **No UI components** - pure JSON API for easy integration.

## 📋 Features

- **🐳 Docker-Ready**: Fully containerized with Docker Compose support
- **🔌 API-Only**: Pure JSON endpoints - no web interface
- **📖 Auto-Documentation**: Interactive Swagger/OpenAPI docs
- **Three Professional Templates**:
  - **Style 1**: Situation-Task-Action-Result (STAR) format
  - **Style 2**: Before-After-Impact format
  - **Style 3**: Situation + Links format
- **🤖 AI-Powered Content Refinement**: Grammar improvement and professional tone
- **🔗 URL Preservation**: Automatically extracts and preserves all URLs as clickable links
- **🛡️ Content Moderation**: Built-in safety checks using OpenAI's moderation API
- **✅ Input Validation**: Length checks and error handling
- **📱 Easy Integration**: RESTful API perfect for web apps, mobile apps, or automation

## 🔧 Prerequisites

- **Docker Desktop** ([Download here](https://docker.com))
- **OpenAI API Key** ([Get one from OpenAI Platform](https://platform.openai.com/api-keys))
- **Git** (to clone the repository)

## � Quick Start (Recommended)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Engage-Usecases
```

### 2. Create Environment File
Create a `.env` file with your OpenAI API key:
```bash
# Create .env file
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
echo "LLM_MODEL=gpt-4o-mini" >> .env
echo "LLM_TEMPERATURE=0.2" >> .env
echo "PORT=5000" >> .env
```

### 3. Start with Docker Compose
```bash
# Build and start the API (one command!)
docker-compose -f docker-compose.api.yml up -d --build
```

### 4. Verify It's Running
```bash
# Check container status
docker ps

# Test health endpoint
curl http://localhost:5000/health
```

**🎉 That's it! Your API is now running at http://localhost:5000**

---

## 🐳 Docker Commands

### **Essential Commands**
```bash
# Start the API
docker-compose -f docker-compose.api.yml up -d --build

# Check status
docker ps

# View logs
docker logs success-story-api

# Stop the API
docker-compose -f docker-compose.api.yml down

# Restart after changes
docker-compose -f docker-compose.api.yml down
docker-compose -f docker-compose.api.yml up -d --build
```

### **Troubleshooting Commands**
```bash
# View real-time logs
docker logs -f success-story-api

# Access container shell
docker exec -it success-story-api /bin/bash

# Check environment variables
docker exec success-story-api printenv

# Clean up (removes everything)
docker-compose -f docker-compose.api.yml down
docker rmi success-story-api
```

## ⚙️ Configuration

### Environment Variables

All configuration is done through environment variables in the `.env` file:

```env
# Required: Your OpenAI API Key
OPENAI_API_KEY=your-api-key-here
LLM_MODEL=gpt-4o-mini
LLM_TEMPERATURE=0.2

# Optional: Server configuration
PORT=5000
```

### Environment Variables Explained

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `OPENAI_API_KEY` | ✅ Yes | None | Your OpenAI API key for GPT access |
| `LLM_MODEL` | No | `gpt-4o-mini` | OpenAI model to use (e.g., `gpt-4`, `gpt-4o-mini`) |
| `LLM_TEMPERATURE` | No | `0.2` | Model temperature (0.0-2.0, lower = more focused) |
| `PORT` | No | `5000` | Port number for the API server |

---

## 🌐 API Endpoints

### **Base URL**: `http://localhost:5000`

### Core Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| **GET** | `/health` | Health check and configuration | None |
| **POST** | `/refine` | Main refinement endpoint (all templates) | JSON |
| **POST** | `/style1` | Situation-Task-Action-Result template | JSON |
| **POST** | `/style2` | Before-After-Impact template | JSON |
| **POST** | `/style3` | Situation + Links template | JSON |

### Documentation Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| **GET** | `/docs` | Interactive Swagger/OpenAPI documentation |
| **GET** | `/redoc` | Alternative ReDoc documentation |

### **Request Format**

All POST endpoints accept JSON in this format:

```json
{
  "story": "Your success story here (minimum 50 characters)",
  "template_choice": "style1"
}
```

**Note**: For direct style endpoints (`/style1`, `/style2`, `/style3`), the `template_choice` field is optional.

### **Response Format**

All successful responses return:

```json
{
  "refined_html": "<html>...</html>",
  "template_used": "style1",
  "success": true,
  "message": "Story refined successfully"
}
```

### **Error Response Format**

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "story"],
      "msg": "String should have at least 50 characters",
      "input": "short story"
    }
  ]
}
```

## 📖 Usage Examples

### **Using cURL**

```bash
# Health check
curl -X GET "http://localhost:5000/health"

# Refine a story using Style 1
curl -X POST "http://localhost:5000/refine" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "We implemented automated testing which reduced bugs by 90% and improved our deployment confidence significantly across all environments.",
    "template_choice": "style1"
  }'

# Use direct style endpoint
curl -X POST "http://localhost:5000/style2" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "Before: Manual deployments took 4 hours with 30% failure rate. After: Automated CI/CD pipeline deploys in 15 minutes with 99% success rate."
  }'
```

### **Using PowerShell (Windows)**

```powershell
# Health check
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get

# Refine a story
$body = @{
    story = "We migrated 200+ applications to cloud infrastructure, reducing costs by 40% and improving reliability. The 6-month project involved training 50+ developers."
    template_choice = "style1"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/refine" -Method Post -Body $body -ContentType "application/json"
```

### **Using Postman**

1. **Import Collection**: Import `postman_collection_api_only.json`
2. **Set Base URL**: `http://localhost:5000`
3. **Test Endpoints**: Use the pre-configured requests

### **Using Python Requests**

```python
import requests

# Health check
response = requests.get("http://localhost:5000/health")
print(response.json())

# Refine story
story_data = {
    "story": "Our team successfully reduced server response time by 75% through database optimization and caching implementation.",
    "template_choice": "style1"
}

response = requests.post(
    "http://localhost:5000/refine",
    json=story_data
)

result = response.json()
print(f"Template used: {result['template_used']}")
print(f"HTML length: {len(result['refined_html'])}")
```

### Story Requirements

- **Minimum length**: 50 characters
- **Maximum length**: 20,000 characters
- **Content**: Should describe a project success story
- **URLs**: Any URLs in your story will be preserved as clickable links (especially useful for Style 3)

## 🎨 Template Styles

### Style 1: Situation-Task-Action-Result (STAR)
Best for: Detailed project narratives

**Structure**:
- Story Title
- Situation (2 bullet points)
- Task (2 bullet points)
- Action (2 bullet points)
- Result (2 bullet points, includes URLs)

### Style 2: Before-After-Impact
Best for: Transformation stories

**Structure**:
- Story Title
- Before (2 bullet points)
- After (2 bullet points)
- Impact (2 bullet points, includes URLs)

### Style 3: Situation + Links
Best for: Brief summaries with references

**Structure**:
- Story Title
- Situation (2 bullet points)
- Links (optional, only if URLs present)

## 🐛 Troubleshooting

### **Docker Issues**

#### Container Won't Start
```bash
# Check logs for errors
docker logs success-story-api

# Check if port 5000 is in use
netstat -an | findstr :5000

# Use different port if needed (edit docker-compose.api.yml)
# Change "5000:5000" to "8080:5000"
```

#### API Key Issues
```bash
# Verify .env file exists and has correct format
cat .env

# Check if API key is loaded in container
docker exec success-story-api printenv OPENAI_API_KEY
```

#### Permission Issues (Linux/Mac)
```bash
# Fix file permissions
sudo chown -R $USER:$USER .
chmod +x docker-compose.api.yml
```

### **API Issues**

#### Error: String too short
```json
{"detail": [{"type": "string_too_short", "msg": "String should have at least 50 characters"}]}
```
**Solution**: Ensure your story is at least 50 characters long.

#### Error: OPENAI_API_KEY not set
```json
{"detail": "OPENAI_API_KEY is not set"}
```
**Solution**: Check your `.env` file contains a valid OpenAI API key.

#### Error: Port already in use
```
ERROR: for success-story-api  Cannot start service...
```
**Solution**: 
1. Stop existing containers: `docker-compose -f docker-compose.api.yml down`
2. Or change port in `docker-compose.api.yml`: `"8080:5000"`

#### Moderation Check Failed
```json
{"detail": "Story failed safety checks (moderation flagged)"}
```
**Solution**: Review content to ensure it doesn't contain inappropriate material.

### **Quick Diagnostic Commands**

```bash
# Check if Docker is running
docker --version

# Check if container is running
docker ps

# Check container health
docker inspect success-story-api | grep -i health

# Test API connectivity
curl -s http://localhost:5000/health || echo "API not accessible"

# View container resource usage
docker stats success-story-api
```

## 📁 Project Structure

```
Engage-Usecases/
├── 🐳 Docker Configuration
│   ├── docker-compose.api.yml      # API-only Docker Compose config
│   ├── Dockerfile.api              # API-only Dockerfile
│   └── docker-compose.yml          # Original UI version
│
├── 🔌 API Application
│   ├── app_api_only.py             # Main API-only FastAPI application
│   ├── app.py                      # Original UI version
│   └── run_fastapi.py              # Python runner script
│
├── 📋 Configuration
│   ├── requirements.txt            # Python dependencies
│   ├── .env                        # Environment variables (create this)
│   └── .dockerignore               # Docker ignore patterns
│
├── 📖 Documentation
│   ├── README.md                   # This file
│   ├── TEAM_SETUP_GUIDE.md         # Team member setup guide
│   ├── DOCKER_QUICK_REFERENCE.md   # Essential Docker commands
│   ├── DOCKER_COMMANDS.md          # Complete Docker reference
│   ├── API_EXAMPLES.md             # cURL and API examples
│   └── POSTMAN_TESTING_GUIDE.md    # Postman testing guide
│
├── 🧪 Testing
│   ├── postman_collection_api_only.json  # API-only Postman collection
│   ├── postman_collection.json           # Original UI collection
│   ├── test_api.py                       # Python API test script
│   └── test_env.py                       # Environment test script
│
├── 🌐 UI Templates (Legacy - not used in API-only)
│   └── templates/
│       ├── index.html              # Home page
│       ├── result.html             # Results display
│       ├── style1.html             # Style 1 template
│       ├── style2.html             # Style 2 template
│       └── style3.html             # Style 3 template
│
└── 🖼️ Assets
    └── Templates_Images/           # Template preview images
        ├── template_1.png
        ├── template_2.png
        └── template_3.png
```

## 🔑 Key Files for API-Only Setup

| File | Purpose |
|------|---------|
| `docker-compose.api.yml` | Main Docker configuration for API-only |
| `app_api_only.py` | Core API application (no UI components) |
| `Dockerfile.api` | Docker build instructions for API-only |
| `postman_collection_api_only.json` | Complete API testing collection |
| `TEAM_SETUP_GUIDE.md` | Step-by-step setup for team members |

## 🔐 Security & Best Practices

### **Security Notes**
- **🔒 Never commit your `.env` file** to version control
- **🔑 Keep your OpenAI API key secret** and rotate it regularly
- **📊 Monitor API usage** in OpenAI dashboard to avoid unexpected costs
- **🛡️ Content moderation** is enabled to filter inappropriate content
- **🌐 Network security**: API runs on localhost by default

### **Production Deployment Considerations**
- Use environment variables instead of `.env` files in production
- Implement rate limiting for public APIs
- Add authentication/authorization if needed
- Use HTTPS in production environments
- Monitor and log API usage
- Set up proper backup and disaster recovery

### **Cost Management**
This application uses OpenAI's API, which is a paid service:
- **GPT-4o-mini**: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- **GPT-4**: Higher cost but better quality
- Check [OpenAI Pricing](https://openai.com/api/pricing/) for current rates

**💰 Cost-saving tips**:
- Use `gpt-4o-mini` for lower costs
- Set appropriate character limits (already implemented: 50-20,000 chars)
- Monitor usage in OpenAI dashboard
- Implement caching for repeated requests (if needed)

---

## 🧪 Testing & Development

### **Interactive API Documentation**
Once running, access these URLs for interactive testing:
- **Swagger UI**: http://localhost:5000/docs
- **ReDoc**: http://localhost:5000/redoc

### **Automated Testing**
```bash
# Run the included test script
python test_api.py

# Test specific endpoints
curl http://localhost:5000/health
```

### **Development Mode**
For development with auto-reload:
```bash
# Run without Docker (requires Python setup)
uvicorn app_api_only:create_app --factory --host 0.0.0.0 --port 5000 --reload
```

### **Postman Testing**
1. Import `postman_collection_api_only.json`
2. Set environment variable `base_url` to `http://localhost:5000`
3. Run the test collection to verify all endpoints

---

## 📋 API Integration Guide

### **Integrating with Your Application**

#### **JavaScript/Node.js**
```javascript
const axios = require('axios');

async function refineStory(story, template = 'style1') {
    try {
        const response = await axios.post('http://localhost:5000/refine', {
            story: story,
            template_choice: template
        });
        return response.data.refined_html;
    } catch (error) {
        console.error('Error refining story:', error.response.data);
        throw error;
    }
}
```

#### **Python**
```python
import requests

def refine_story(story, template='style1'):
    try:
        response = requests.post('http://localhost:5000/refine', json={
            'story': story,
            'template_choice': template
        })
        response.raise_for_status()
        return response.json()['refined_html']
    except requests.exceptions.RequestException as e:
        print(f"Error refining story: {e}")
        raise
```

#### **PHP**
```php
function refineStory($story, $template = 'style1') {
    $data = json_encode([
        'story' => $story,
        'template_choice' => $template
    ]);
    
    $context = stream_context_create([
        'http' => [
            'method' => 'POST',
            'header' => 'Content-Type: application/json',
            'content' => $data
        ]
    ]);
    
    $result = file_get_contents('http://localhost:5000/refine', false, $context);
    return json_decode($result, true)['refined_html'];
}
```

---

## 📞 Support & Troubleshooting

### **Getting Help**
1. **📖 Check Documentation**: Review this README and other docs
2. **🐛 Check Logs**: `docker logs success-story-api`
3. **🩺 Health Check**: Visit http://localhost:5000/health
4. **📊 Test API**: Use http://localhost:5000/docs for interactive testing

### **Common Issues & Solutions**

| Issue | Solution |
|-------|----------|
| 🔴 Container won't start | Check `docker logs success-story-api` |
| 🔴 Port 5000 in use | Change port in `docker-compose.api.yml` |
| 🔴 API key error | Verify `.env` file contains valid `OPENAI_API_KEY` |
| 🔴 Story too short | Ensure story is at least 50 characters |
| 🔴 Moderation failed | Review story content for inappropriate material |

### **Status Check Commands**
```bash
# Quick health check
curl -s http://localhost:5000/health | jq '.'

# Container status
docker ps --filter "name=success-story-api"

# Real-time logs
docker logs -f success-story-api

# Resource usage
docker stats success-story-api --no-stream
```

---

## 🚀 Quick Start Summary

For first-time users, here's the **complete setup in 4 commands**:

```bash
# 1. Create environment file (replace with your API key)
echo "OPENAI_API_KEY=your_actual_api_key_here" > .env

# 2. Start the API
docker-compose -f docker-compose.api.yml up -d --build

# 3. Test it's working
curl http://localhost:5000/health

# 4. View interactive docs
# Open: http://localhost:5000/docs
```

**🎉 You're ready to start refining success stories!**

---

## 🤝 Contributing

This is an internal tool. For improvements or issues:
1. Test your changes locally with Docker
2. Update documentation as needed
3. Test all API endpoints with Postman collection
4. Ensure all tests pass with `python test_api.py`

## 🙏 Acknowledgments

- **🚀 Built with [FastAPI](https://fastapi.tiangolo.com/)** - Modern Python web framework
- **🤖 Powered by [OpenAI GPT](https://openai.com/)** - Advanced language models
- **🐳 Containerized with [Docker](https://docker.com)** - Easy deployment and scaling
- **📡 HTTP client: [httpx](https://www.python-httpx.org/)** - Async HTTP requests
- **📊 Validation: [Pydantic](https://pydantic.dev/)** - Data validation and settings

---

**🚀 Happy Story Refining!**

*This API transforms your project success stories into professional, well-structured documents that showcase your team's achievements effectively.*

