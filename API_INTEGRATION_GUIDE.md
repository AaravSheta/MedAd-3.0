# Med AD - API Integration Guide

## 🤖 AI Services Used

### 1. Hugging Face Inference API

**Purpose**: Translation & Health Insights

#### Models Used:

**A. Translation Model**
- **Model**: `facebook/nllb-200-distilled-600M`
- **Purpose**: Hindi/Hinglish to English translation
- **Languages**: 200+ languages supported
- **Speed**: ~2-5 seconds per request

**Example Request:**
```python
import requests

API_KEY = "hf_xxxxxxxxxxxxx"
url = "https://api-inference.huggingface.co/models/facebook/nllb-200-distilled-600M"

headers = {"Authorization": f"Bearer {API_KEY}"}
payload = {
    "inputs": "मुझे सिर दर्द है",
    "parameters": {
        "src_lang": "hin_Deva",  # Hindi
        "tgt_lang": "eng_Latn"    # English
    }
}

response = requests.post(url, headers=headers, json=payload)
print(response.json())
# Output: [{"translation_text": "I have a headache"}]
```

**B. Health Insights Model**
- **Model**: `microsoft/Phi-3-mini-4k-instruct`
- **Purpose**: Generate AI health advice
- **Context**: 4K tokens (medical advice generation)
- **Speed**: ~5-10 seconds per request

**Example Request:**
```python
url = "https://api-inference.huggingface.co/models/microsoft/Phi-3-mini-4k-instruct"

payload = {
    "inputs": "Provide health advice for headache and fever",
    "parameters": {
        "max_new_tokens": 200,
        "temperature": 0.7,
        "top_p": 0.9
    }
}

response = requests.post(url, headers=headers, json=payload)
print(response.json()[0]["generated_text"])
```

#### API Limits (Free Tier):
- ✅ **Requests**: 1000/month free
- ✅ **Rate limit**: ~30 requests/minute
- ⚠️ **Timeout**: 60 seconds per request
- 💰 **Paid**: $9/month for 10K requests

#### Getting API Key:
1. Sign up: https://huggingface.co/join
2. Go to: https://huggingface.co/settings/tokens
3. Create token with "Read" permission
4. Copy token (starts with `hf_`)

---

### 2. Skininve Cloud AI

**Purpose**: Skin Condition Image Analysis

#### API Endpoint:
```
POST https://api.skininve.com/v1/analyze
```

#### Request Format:
```python
import requests
import base64

API_KEY = "sk_xxxxxxxxxxxxx"

# Prepare image (base64 encoded)
with open("skin_image.jpg", "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "image": image_data,
    "analysis_type": "comprehensive",
    "return_recommendations": True
}

response = requests.post(
    "https://api.skininve.com/v1/analyze",
    headers=headers,
    json=payload,
    timeout=30
)

result = response.json()
print(result)
```

#### Response Format:
```json
{
    "detected_conditions": [
        {
            "name": "Acne",
            "confidence": 0.92,
            "severity": "moderate",
            "description": "Inflammatory skin condition...",
            "affected_area": "face"
        }
    ],
    "overall_confidence": 0.89,
    "recommendations": [
        "Use non-comedogenic products",
        "Consult dermatologist for treatment",
        "Avoid touching affected area"
    ]
}
```

#### Features:
- ✅ Detects 50+ skin conditions
- ✅ Confidence scores for each detection
- ✅ Severity levels (low/moderate/high)
- ✅ Treatment recommendations
- ✅ Affected area identification

#### API Limits:
- 🆓 **Free Tier**: 100 images/month
- ⚡ **Processing**: 10-30 seconds per image
- 📸 **Image size**: Max 10MB, Min 300x300px
- 🎯 **Accuracy**: ~85-95% (varies by condition)
- 💰 **Paid Plans**: $29/month for 1000 images

#### Getting API Key:
1. Visit: https://skininve.com/api
2. Create account
3. Go to Dashboard → API Keys
4. Generate new key
5. Copy key (starts with `sk_`)

---

## 🔧 Implementation in Med AD

### File: `app.py`

#### Configuration (Lines 120-130):
```python
# Hugging Face Inference API
HF_API_KEY = os.getenv('HF_API_KEY', '')
HF_API_URL = "https://api-inference.huggingface.co/models/"

# Skininve Cloud AI
SKININVE_API_KEY = os.getenv('SKININVE_API_KEY', '')
SKININVE_API_URL = "https://api.skininve.com/v1/analyze"

# Feature flags
AI_TRANSLATION_ENABLED = True
AI_INSIGHTS_ENABLED = True
SKIN_ANALYSIS_ENABLED = True
```

#### Translation Function (Lines ~145-180):
```python
def translate_to_english(text):
    """Uses NLLB-200 model for translation"""
    # Calls HF Inference API
    # Returns translated text or original if fails
```

#### Health Insights Function (Lines ~195-240):
```python
def get_gemini_health_advice(symptom, medicines):
    """Uses Phi-3 model for health advice"""
    # Generates personalized health tips
    # Returns formatted advice or None if fails
```

#### Skin Analysis Callback (Lines ~4541-4650):
```python
@app.callback(...)
def analyze_skin_image(contents, filename):
    """Uses Skininve API for image analysis"""
    # Processes uploaded image
    # Returns detected conditions + recommendations
```

---

## 🚨 Error Handling

### Common Errors & Solutions:

#### 1. HF API Errors

**401 Unauthorized**
```
Solution: Check HF_API_KEY is correct and active
```

**503 Service Unavailable**
```
Solution: Model is loading, wait 20-30 seconds and retry
```

**429 Rate Limit**
```
Solution: Exceeded free tier limits, wait or upgrade
```

#### 2. Skininve API Errors

**401 Invalid API Key**
```
Solution: Verify SKININVE_API_KEY in environment
```

**413 Payload Too Large**
```
Solution: Compress image to < 10MB
```

**429 Rate Limit**
```
Solution: Exceeded monthly quota, upgrade plan
```

#### 3. Network Errors

**Timeout**
```python
try:
    response = requests.post(url, timeout=30)
except requests.Timeout:
    print("Request timed out, retry with smaller payload")
```

---

## 📊 Performance Optimization

### 1. Caching Translations
```python
# Store common translations to reduce API calls
translation_cache = {}

def translate_cached(text):
    if text in translation_cache:
        return translation_cache[text]
    
    result = translate_to_english(text)
    translation_cache[text] = result
    return result
```

### 2. Async Requests (Future Enhancement)
```python
import asyncio
import aiohttp

async def translate_async(text):
    # Non-blocking API calls for better performance
    pass
```

### 3. Image Compression
```python
from PIL import Image
import io

def compress_image(image_data, max_size_mb=5):
    # Reduce image size before sending to Skininve
    img = Image.open(io.BytesIO(image_data))
    # ... compression logic
```

---

## 🔒 Security Best Practices

### 1. API Key Management
```bash
# NEVER hardcode keys
❌ HF_API_KEY = "hf_xxxxxxxx"

# ALWAYS use environment variables
✅ HF_API_KEY = os.getenv('HF_API_KEY')
```

### 2. Input Validation
```python
def validate_image(contents):
    # Check file size
    if len(contents) > 10_000_000:  # 10MB
        raise ValueError("Image too large")
    
    # Check file type
    if not contents.startswith('data:image'):
        raise ValueError("Invalid image format")
```

### 3. Rate Limiting
```python
from functools import lru_cache
import time

last_api_call = {}

def rate_limit(user_id, limit_seconds=2):
    now = time.time()
    if user_id in last_api_call:
        if now - last_api_call[user_id] < limit_seconds:
            raise Exception("Rate limit exceeded")
    last_api_call[user_id] = now
```

---

## 📈 Monitoring & Analytics

### Track API Usage:
```python
import logging

logging.basicConfig(filename='api_usage.log')

def log_api_call(service, endpoint, status):
    logging.info(f"{service} | {endpoint} | {status}")
```

### Example Logs:
```
2026-01-20 10:30:15 | HF_TRANSLATION | /nllb-200 | 200
2026-01-20 10:30:22 | HF_INSIGHTS | /phi-3 | 200
2026-01-20 10:30:45 | SKININVE | /analyze | 200
```

---

## 🎯 Alternative Free APIs (Backup Options)

If HF or Skininve have issues:

### Translation Alternatives:
1. **LibreTranslate** (Self-hosted, free)
2. **Google Translate API** (Free tier available)
3. **DeepL API** (500 chars/month free)

### Health Insights Alternatives:
1. **OpenAI API** (Paid, but powerful)
2. **Anthropic Claude** (Free tier)
3. **Cohere Generate** (Free tier)

### Skin Analysis Alternatives:
1. **Google Cloud Vision API** (Free tier)
2. **Azure Computer Vision** (Free tier)
3. **Custom ML model** (Deploy on HF)

---

## 🔗 Useful Links

- HF Inference API Docs: https://huggingface.co/docs/api-inference
- NLLB Model Card: https://huggingface.co/facebook/nllb-200-distilled-600M
- Phi-3 Model Card: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Skininve Docs: https://docs.skininve.com
- Requests Library: https://docs.python-requests.org

---

**Med AD uses best-in-class AI APIs for accurate, fast, and reliable health assistance! 🚀**
