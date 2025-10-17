import os
from dotenv import load_dotenv, find_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import httpx
from typing import Optional

"""
API-only FastAPI app that refines a success story using OpenAI SDK directly.
All UI components removed - only JSON API endpoints.
"""

class StoryRequest(BaseModel):
    story: str = Field(..., min_length=50, max_length=20000, description="The success story to refine")
    template_choice: str = Field(default="style1", description="Template choice: style1, style2, or style3")

class StoryResponse(BaseModel):
    refined_html: str
    template_used: str
    success: bool
    message: Optional[str] = None

class HealthResponse(BaseModel):
    env_key_set: bool
    dotenv_path: str
    model: str
    status: str

def create_app() -> FastAPI:
    # Load .env if present
    dotenv_path = find_dotenv(usecwd=True)
    if dotenv_path:
        load_dotenv(dotenv_path=dotenv_path, override=True)
        os.environ["_DOTENV_PATH"] = dotenv_path
    else:
        os.environ["_DOTENV_PATH"] = ""

    app = FastAPI(
        title="Success Story Refiner API",
        description="API-only service for refining success stories using AI",
        version="1.0.0"
    )

    if not os.environ.get("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set. Refinement will not work until it's configured.")

    model_name = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    temperature = float(os.environ.get("LLM_TEMPERATURE", "0.2"))

    # System instruction templates
    template_instructions = {
        "style1": (
            "Strictly follow this structure for the HTML output:\n"
            "- Story Title\n"
            "- Situation (2 bullet-point sentences, each >15 words)\n"
            "- Task (2 bullet-point sentences, each >15 words)\n"
            "- Action (2 bullet-point sentences, each >15 words)\n"
            "- Result (2 bullet-point sentences, each >15 words)\n"
            "Rules for bullet points:\n"
            "1. Each bullet must be concise but preserve the full meaning of the user's story.\n"
            "2. If the user story contains any URLs, whether in HTML (<a href=...>) or raw text (starting with http:// or https://), "
            "you MUST include each URL as a clickable link **directly inside one of the Result section bullets**.\n"
            "3. Do NOT create a separate 'Links' section.\n"
            "4. Do not invent URLs, shorten them, or remove any part of the original URL.\n"
            "5. Ensure that every URL in the user's input text is included in the Result section."
        ),
        "style2": (
            "Strictly follow this structure for the HTML output:\n"
            "- Story Title\n"
            "- Before (2 bullet-point sentences, each >15 words)\n"
            "- After (2 bullet-point sentences, each >15 words)\n"
            "- Impact (2 bullet-point sentences, each >15 words)\n"
            "Rules for bullet points:\n"
            "1. Each bullet must be concise but preserve the full meaning of the user's story.\n"
            "2. If the user story contains any URLs, you must include each URL as a clickable link **directly inside one of the Impact section bullets**.\n"
            "3. Do NOT create a separate 'Links' section.\n"
            "4. Do not invent URLs, shorten them, or remove any part of the original URL.\n"
            "5. Ensure that every URL in the user's input text is included in the Impact section."
        ),
        "style3": (
            "CRITICAL: This is STYLE3 template. Do NOT use Style1 or Style2 format.\n"
            "STRICT INSTRUCTION: Your output MUST use ONLY the following structure for the HTML:\n"
            "1. Story Title as a heading (e.g., <h1> or <h2>).\n"
            "2. Situation section: Use a heading (e.g., <h2>Situation</h2>) followed by a <ul> list of 2 bullet-point sentences (>15 words) describing the situation.\n"
            "3. Links section (OPTIONAL): Only include if actual URLs are present in the story. "
            "Use a heading (e.g., <h2>Links</h2>) followed by a <ul> list of links as bullet points. "
            "If no URLs are found in the input, OMIT this section entirely.\n"
            "FORBIDDEN: Do NOT use Task, Action, Result, Before, After, or Impact sections.\n"
            "IMPORTANT: If the input is HTML, extract the text content and URLs from it. Ignore the input HTML structure completely.\n"
            "Do NOT add, remove, or rename sections. Output must be valid full HTML with proper <html>, <head>, and <body> structure.\n"
            "Extract any URLs from the input (whether plain text URLs or HTML <a> tags) and include them in the Links section as clickable links.\n"
            "REMINDER: This is Style3 - only Story Title, Situation, and optional Links sections allowed."
        ),
    }

    base_instruction = (
        "You are an expert editor and HTML formatter. "
        "The user will provide a project success story as plain text or HTML. "
        "If input is HTML, extract the text content and any URLs, then ignore the HTML structure. "
        "Improve grammar and clarity while keeping facts intact. "
        "Write in a professional, friendly, and readable tone, as if a manager is writing it for an internal newsletter. "
        "Return valid full HTML (<html>, <head>, <body>). "
        "Strictly follow the selected template structure. "
        "Always use <ul>/<li> for content sections. "
        "For each content section, generate **exactly 2 bullet points**. "
        "Each bullet-point sentence MUST be clear, concise, and more than fifteen words, while sounding natural and professional. "
        "Maintain all important details of the user's story without losing context. "
        "If any URLs are detected in the input, include them as clickable links according to template rules. "
        "Do not invent links or extra content."
    )

    @app.get("/health", response_model=HealthResponse)
    async def health():
        """Health check endpoint"""
        return HealthResponse(
            env_key_set=bool(os.environ.get("OPENAI_API_KEY")),
            dotenv_path=os.environ.get("_DOTENV_PATH", ""),
            model=os.environ.get("LLM_MODEL", "gpt-4o-mini"),
            status="healthy"
        )

    @app.post("/refine", response_model=StoryResponse)
    async def refine_story(request: StoryRequest):
        """Refine a success story using AI"""
        
        # Validate template choice
        if request.template_choice not in template_instructions:
            raise HTTPException(status_code=400, detail="Invalid template_choice. Must be one of: style1, style2, style3")

        # Check API key
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not set. See README to configure your API key.")

        story = request.story.strip()

        # Optional: Moderation check
        try:
            mod_headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
            mod_payload = {"model": "omni-moderation-latest", "input": story}
            async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
                mod_resp = await client.post(
                    "https://api.openai.com/v1/moderations",
                    headers=mod_headers,
                    json=mod_payload,
                )
                mod_resp.raise_for_status()
                mod = mod_resp.json()
                if mod.get("results") and mod["results"][0].get("flagged"):
                    raise HTTPException(status_code=400, detail="Story failed safety checks (moderation flagged). Please revise the content.")
        except HTTPException:
            raise
        except Exception as e:
            print(f"Warning: Moderation check skipped due to error: {e}")

        # Call OpenAI REST API to refine and generate HTML
        try:
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
            system_instruction = base_instruction + "\n" + template_instructions.get(request.template_choice, template_instructions["style1"])
            payload = {
                "model": model_name,
                "temperature": temperature,
                "messages": [
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": story},
                ],
            }
            async with httpx.AsyncClient(timeout=60.0, trust_env=False) as client:
                resp = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers=headers,
                    json=payload,
                )
                resp.raise_for_status()
                data = resp.json()
                refined_html = data["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"Error: OpenAI REST call failed: {e}")
            raise HTTPException(status_code=500, detail=f"Refinement failed: {e}")

        return StoryResponse(
            refined_html=refined_html,
            template_used=request.template_choice,
            success=True,
            message="Story refined successfully"
        )

    # Individual template endpoints for backward compatibility
    @app.post("/style1", response_model=StoryResponse)
    async def refine_style1(request: StoryRequest):
        """Refine story using Style 1: Situation-Task-Action-Result template"""
        request.template_choice = "style1"
        return await refine_story(request)

    @app.post("/style2", response_model=StoryResponse)
    async def refine_style2(request: StoryRequest):
        """Refine story using Style 2: Before-After-Impact template"""
        request.template_choice = "style2"
        return await refine_story(request)

    @app.post("/style3", response_model=StoryResponse)
    async def refine_style3(request: StoryRequest):
        """Refine story using Style 3: Situation + Links template"""
        request.template_choice = "style3"
        return await refine_story(request)

    return app

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 5000))
    app = create_app()
    print(f"Starting API-only FastAPI server on http://localhost:{port}")
    print("API Documentation available at http://localhost:{port}/docs")
    print("Press CTRL+C to stop the server")
    uvicorn.run(app, host="0.0.0.0", port=port, reload=False)