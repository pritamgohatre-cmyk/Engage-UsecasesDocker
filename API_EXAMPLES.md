# API-Only Success Story Refiner - cURL Examples

## Health Check
```bash
curl -X GET "http://localhost:5000/health" \
  -H "accept: application/json"
```

## Main Refine Endpoint
```bash
curl -X POST "http://localhost:5000/refine" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "Our team successfully implemented a new customer support chatbot system. Initially, our customer service was overwhelmed with repetitive questions, causing long wait times and frustrated customers. We decided to develop an AI-powered chatbot using Python and machine learning. The team worked for 3 months to build, test, and deploy the system. After implementation, we reduced response time by 80% and improved customer satisfaction scores from 3.2 to 4.8 out of 5.",
    "template_choice": "style1"
  }'
```

## Style 1 Endpoint (Situation-Task-Action-Result)
```bash
curl -X POST "http://localhost:5000/style1" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "We improved our deployment process by implementing CI/CD pipelines. This reduced deployment time from 2 hours to 15 minutes and eliminated human errors during releases."
  }'
```

## Style 2 Endpoint (Before-After-Impact)
```bash
curl -X POST "http://localhost:5000/style2" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "We implemented automated testing in our development workflow. Before this change, manual testing took 3 days per release. Now we can test and release multiple times per day with confidence."
  }'
```

## Style 3 Endpoint (Situation + Links)
```bash
curl -X POST "http://localhost:5000/style3" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "story": "Our team created a new dashboard for monitoring system performance. You can see the live dashboard at https://dashboard.example.com and read more about our approach at https://blog.example.com/monitoring-guide."
  }'
```

## Using PowerShell (Windows)
For Windows PowerShell, use this format:

```powershell
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method Get

$body = @{
    story = "Your success story here"
    template_choice = "style1"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/refine" -Method Post -Body $body -ContentType "application/json"
```

## Response Format
All endpoints return JSON in this format:
```json
{
  "refined_html": "<html>...</html>",
  "template_used": "style1",
  "success": true,
  "message": "Story refined successfully"
}
```

## Interactive Documentation
- Swagger UI: http://localhost:5000/docs
- ReDoc: http://localhost:5000/redoc