import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.vision import process_image
from app.services.agent import evaluate_issue_with_groq
from app.services.aws import upload_to_s3

print("Imports successful.")
print("Testing vision...")
res = process_image("nonexistent_file.jpg")
print("Vision mock result:", res)

print("Testing agent...")
res = evaluate_issue_with_groq(res)
print("Agent mock result:", res)
