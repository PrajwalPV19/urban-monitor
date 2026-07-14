import os
import requests

def evaluate_issue_with_groq(vision_results: dict) -> dict:
    """
    Send the vision detection results to Groq API to evaluate severity,
    prioritize the issue, and determine the routing.
    """
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key or api_key == "your_groq_api_key":
        print("Groq API key not configured. Using mock evaluation.")
        return {
            "priority": "High",
            "routing": "Department of Transportation",
            "recommended_action": "Dispatch repair crew immediately."
        }

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    detections_summary = ", ".join([f"{d['class']} ({d['confidence']:.2f})" for d in vision_results.get("detections", [])])
    prompt = f"Analyze the following urban infrastructure detections: {detections_summary}. " \
             f"Determine the severity (Low, Medium, High), the appropriate city department to route this to, " \
             f"and a recommended action."

    data = {
        "messages": [
            {"role": "system", "content": "You are an AI assistant for an urban infrastructure monitoring platform. Respond ONLY with valid JSON with keys: 'priority', 'routing', 'recommended_action'."},
            {"role": "user", "content": prompt}
        ],
        "model": "llama3-8b-8192", 
        "temperature": 0.3,
        "response_format": {"type": "json_object"}
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        
        import json
        content = json.loads(result['choices'][0]['message']['content'])
        return {
            "priority": content.get("priority", "Unknown"),
            "routing": content.get("routing", "Unknown"),
            "recommended_action": content.get("recommended_action", "Unknown"),
            "status": "success"
        }
    except Exception as e:
        print(f"Error calling Groq API: {e}")
        return {"error": str(e)}
