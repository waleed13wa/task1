import os
import json
from google import genai
from google.genai import types
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from dotenv import load_dotenv

# 1. تحميل مفتاح الـ API تلقائياً من ملف الـ .env لتهيئة العميل بأمان
load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print("--- AI Text Summarizer Tool (Professional & Stable Mode) ---")

# 2 + 3. حلقة تكرارية ذكية: تمنع البرنامج من الإغلاق العشوائي وتضمن قراءة ملف صحيح
while True:
    file_input = input("Enter the filename or full path to summarize (Press Enter for 'source.txt'):\n> ")
    source_file = file_input.strip() if file_input.strip() else "source.txt"
    
    try:
        with open(source_file, "r", encoding="utf-8") as f:
            input_text = f.read()
        print(f"[Info] Successfully loaded text from '{source_file}'.\n")
        break  # الملف سليم وانقرأ؟ ممتاز، نكسر الحلقة ونكمل البرنامج
    except FileNotFoundError:
        # الملف خطأ؟ يطبع التحذير ويرجع يسأل المستخدم من جديد بدون إغلاق
        print(f"[Warning] File not found at: '{source_file}'. Please check the name and try again.\n")

# 4. استقبال البرومبت من المستخدم بعد ضمان وجود ملف المقال/النص
user_prompt = input("Please enter your prompt (e.g., Summarize it as a PDF):\n> ")

print("\n[AI is analyzing the file and thinking...]")

# 5. إرسال الطلب والمحتوى إلى موديل جيميناي
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=f"User Request: {user_prompt}\n\nText to summarize: {input_text}",
    config=types.GenerateContentConfig(
        system_instruction= (
            "You are an AI assistant that decides the best output format based on the user's prompt. "
            "You must return a valid JSON object with exactly two keys: "
            "'format' (which must be either 'pdf' or 'txt') and 'summary' (the actual summary text)."
        ),
        response_mime_type="application/json",
    ),
)

# 6. تحليل رد الجيميني واستخراج القرار والملخص
result = json.loads(response.text)
output_format = result.get("format", "txt").lower()
summary_text = result.get("summary", "")

# طمسنا أو حذفنا سطر طباعة النص الكامل واكتفينا بالصيغة المعتمدة
print(f"\n-> AI Decided Format: {output_format}")

# 7. الأداة التنفيذية: بناء وحفظ الملف الفعلي في مجلدك الحالي بناءً على قرار الذكاء الاصطناعي
if output_format == "pdf":
    pdf_filename = "summarize.pdf"
    c = canvas.Canvas(pdf_filename, pagesize=letter)
    c.setFont("Helvetica", 12)
    
    c.drawString(50, 750, "AI Summary Report (Professional)")
    c.drawString(50, 730, "-" * 40)
    c.drawString(50, 700, summary_text)
    c.save()
    print(f"[Success] Generated: {pdf_filename}")

else:
    txt_filename = "summarize.txt"
    with open(txt_filename, "w", encoding="utf-8") as f:
        f.write(summary_text)
    print(f"[Success] Generated: {txt_filename}")