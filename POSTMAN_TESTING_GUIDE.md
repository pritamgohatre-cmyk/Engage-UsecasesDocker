# 🚀 Testing Success Story Refiner API with Postman

## ✅ Status Check
Your API-only Success Story Refiner is **running successfully** on Docker at:
- **Base URL**: `http://localhost:5000`
- **Container**: `success-story-api`
- **Status**: Healthy and responsive

## 📋 Quick Setup for Postman

### 1. Import the Collection
1. Open Postman
2. Click **Import** button
3. Select **Files** tab
4. Choose: `postman_collection_api_only.json`
5. Click **Import**

### 2. Set Environment Variable
The collection uses a variable `{{base_url}}` which is set to `http://localhost:5000`

### 3. Test Order (Recommended)
Run the requests in this order:

1. **Health Check** - Verify API is running
2. **Main Refine API - Style 1** - Test primary endpoint
3. **Style 1/2/3 Direct Endpoints** - Test individual style endpoints
4. **Error Tests** - Verify error handling

## 🔥 Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check and configuration |
| POST | `/refine` | Main refinement endpoint (all styles) |
| POST | `/style1` | Situation-Task-Action-Result template |
| POST | `/style2` | Before-After-Impact template |
| POST | `/style3` | Situation + Links template |

## 📝 Request Format

All POST endpoints expect JSON in this format:

```json
{
  "story": "Your success story here (minimum 50 characters)",
  "template_choice": "style1"  // Only for /refine endpoint
}
```

## 📊 Response Format

All successful responses return:

```json
{
  "refined_html": "<html>...</html>",
  "template_used": "style1",
  "success": true,
  "message": "Story refined successfully"
}
```

## 🧪 Sample Test Data

### Short Test Story
```
"We implemented automated testing which reduced bugs by 90% and improved deployment confidence."
```

### Medium Test Story
```
"Our team successfully implemented a new customer support chatbot system. Initially, our customer service was overwhelmed with repetitive questions, causing long wait times and frustrated customers. We decided to develop an AI-powered chatbot using Python and machine learning. The team worked for 3 months to build, test, and deploy the system. After implementation, we reduced response time by 80% and improved customer satisfaction scores from 3.2 to 4.8 out of 5."
```

### Story with Links (for Style 3)
```
"Created a monitoring dashboard that provides real-time insights into system performance. You can view the live dashboard at https://monitoring.company.com and learn more about our strategy at https://blog.company.com/monitoring."
```

## ⚡ Quick PowerShell Tests (Alternative to Postman)

```powershell
# Health Check
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get

# Test Refine Endpoint
$body = @{
    story = "Your success story here"
    template_choice = "style1"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/refine" -Method Post -Body $body -ContentType "application/json"
```

## 🚀 Ready to Test!

Your API is **fully operational** and ready for Postman testing. The collection includes:
- ✅ 10 comprehensive test cases
- ✅ All endpoints covered
- ✅ Error scenarios included
- ✅ Sample data provided
- ✅ Environment variables configured

**Start with the Health Check request to verify everything is working!**