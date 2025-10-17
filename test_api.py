#!/usr/bin/env python3
"""
Test script for the API-only Success Story Refiner
"""

import requests
import json
import sys

# API base URL
BASE_URL = "http://localhost:5000"

def test_health():
    """Test the health endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_refine_api():
    """Test the main refine endpoint"""
    print("\n🔍 Testing /refine endpoint...")
    
    # Sample story for testing
    test_story = """
    Our team successfully implemented a new customer support chatbot system. 
    Initially, our customer service was overwhelmed with repetitive questions, 
    causing long wait times and frustrated customers. We decided to develop 
    an AI-powered chatbot using Python and machine learning. The team worked 
    for 3 months to build, test, and deploy the system. After implementation, 
    we reduced response time by 80% and improved customer satisfaction scores 
    from 3.2 to 4.8 out of 5. The system now handles 70% of inquiries automatically, 
    allowing our human agents to focus on complex issues.
    """
    
    payload = {
        "story": test_story,
        "template_choice": "style1"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/refine", json=payload)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Refine API successful")
            print(f"Template used: {data['template_used']}")
            print(f"Success: {data['success']}")
            print(f"HTML length: {len(data['refined_html'])} characters")
            return True
        else:
            print(f"❌ Refine API failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Refine API error: {e}")
        return False

def test_style_endpoints():
    """Test individual style endpoints"""
    print("\n🔍 Testing style endpoints...")
    
    test_story = "We improved our deployment process by implementing CI/CD pipelines. This reduced deployment time from 2 hours to 15 minutes and eliminated human errors during releases."
    
    styles = ["style1", "style2", "style3"]
    
    for style in styles:
        try:
            # For individual style endpoints, we send JSON with story field
            payload = {"story": test_story}
            response = requests.post(f"{BASE_URL}/{style}", json=payload)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {style} endpoint successful")
            else:
                print(f"❌ {style} endpoint failed: {response.status_code}")
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"❌ {style} endpoint error: {e}")

def main():
    """Run all tests"""
    print("🚀 Testing API-only Success Story Refiner")
    print("=" * 50)
    
    # Test health endpoint
    if not test_health():
        print("❌ Health check failed. Exiting.")
        sys.exit(1)
    
    # Test main API
    test_refine_api()
    
    # Test style endpoints
    test_style_endpoints()
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    
    # Show API documentation URL
    print(f"\n📚 API Documentation: {BASE_URL}/docs")
    print(f"📊 Interactive API: {BASE_URL}/redoc")

if __name__ == "__main__":
    main()