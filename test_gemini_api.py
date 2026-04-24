"""
Test script to debug Gemini API dietary advice generation
"""
import requests
import json

GEMINI_API_KEY = "AIzaSyBkbn4Cdk4CnhFlrPfe3gsOWlNZaiVgGPo"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

def test_dietary_advice():
    # Simulate the exact prompt from your app
    food_name = "Pizza"
    nutrients = {
        "calories": 266,
        "protein": 11.2,
        "fat": 10.5,
        "carbohydrates": 33.8,
        "fiber": 2.1,
        "sugar": 3.5,
        "sodium": 598,
        "cholesterol": 17
    }
    confidence = 95.5
    
    nutrition_text = ", ".join([
        f"{k}: {v}" for k, v in nutrients.items() if v != "N/A"
    ])
    
    prompt = f"""You are a professional nutritionist analyzing a food image. Provide a concise, structured response.

Food Detected: {food_name}
Confidence: {confidence:.2f}%
Nutrition (per 100g): {nutrition_text}

Respond in this EXACT format with these 3 sections only:

**Food Name:** [Name of the analyzed food]

**Quantity:** [Estimated portion size in grams as seen in the image, e.g., "150g" or "~200g"]

**Weight Goal Assessment:**
- For Weight Loss: [Good/Moderate/Not Recommended] - [Brief reason]
- For Weight Gain: [Good/Moderate/Not Recommended] - [Brief reason]

Keep each section brief and practical. No additional sections or explanations."""

    headers = {
        "Content-Type": "application/json"
    }
    
    payload = {
        "contents": [{
            "parts": [{
                "text": prompt
            }]
        }],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 800
        }
    }
    
    print("="*60)
    print("Testing Gemini API for Dietary Advice")
    print("="*60)
    print(f"\nSending request to: {GEMINI_API_URL}")
    print(f"Food: {food_name}")
    print(f"Nutrients: {nutrition_text}\n")
    
    try:
        response = requests.post(
            f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
            headers=headers,
            json=payload,
            timeout=30
        )
        
        print(f"{'='*60}")
        print(f"Response Status: {response.status_code}")
        print(f"{'='*60}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nResponse keys: {data.keys()}")
            
            if "candidates" in data:
                print(f"✓ Candidates found: {len(data['candidates'])}")
                
                if len(data["candidates"]) > 0:
                    candidate = data["candidates"][0]
                    print(f"✓ Candidate[0] keys: {candidate.keys()}")
                    
                    if "content" in candidate:
                        content = candidate["content"]
                        print(f"✓ Content found, keys: {content.keys()}")
                        
                        if "parts" in content and len(content["parts"]) > 0:
                            advice = content["parts"][0]["text"]
                            print(f"\n{'='*60}")
                            print("✓ SUCCESS! Advice extracted:")
                            print(f"{'='*60}")
                            print(advice)
                            print(f"{'='*60}")
                            return True
                        else:
                            print("✗ ERROR: No parts found in content")
                            print(f"Content: {json.dumps(content, indent=2)}")
                    else:
                        print("✗ ERROR: No content in candidate")
                        print(f"Candidate: {json.dumps(candidate, indent=2)}")
                else:
                    print("✗ ERROR: No candidates in response")
            else:
                print("✗ ERROR: No candidates key in response")
                print(f"Full response: {json.dumps(data, indent=2)}")
        else:
            print(f"✗ API ERROR: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")
        import traceback
        traceback.print_exc()
    
    return False

if __name__ == "__main__":
    success = test_dietary_advice()
    print(f"\n{'='*60}")
    print(f"Test Result: {'PASSED ✓' if success else 'FAILED ✗'}")
    print(f"{'='*60}")
