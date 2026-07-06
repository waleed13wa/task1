import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# 1. تحميل المتغيرات السرية من ملف .env المخفي
load_dotenv()

# 2. قراءة المفتاح تلقائياً من ذاكرة النظام دون كتابته صراحة في الكود
# تأكد أنك كتبت داخل ملف .env السطر التالي: GEMINI_API_KEY=مفتاحك_الجديد
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# 3. إرسال الطلب مع المعاملات المطلوبة
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents='You are a professional corporate HR Recruiter. Write a formal email rejecting a candidate politely. Constraints: - Total length must be under 120 words. - Tone must be professional and empathetic. - Include placeholders for [Candidate Name] and [Job Title].',
    config=types.GenerateContentConfig(
        temperature=0.3,
        max_output_tokens=2000,
    ),
)

# 4. طباعة الرد القادم من جوجل
print(response.text)