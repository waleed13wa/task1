import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

# شحن المتغيرات من ملف .env
load_dotenv()

# إعداد واجهة Streamlit
st.title("🤖 HR Assistant Chatbot")
st.caption("Powered by gemini-2.5-flash")

# التأكد من وجود مفتاح الـ API
if not os.environ.get("GEMINI_API_KEY"):
    st.error("الرجاء التأكد من وضع GEMINI_API_KEY في ملف .env")
    st.stop()

# تهيئة عميل الجيل الجديد من مكتبة Google GenAI
client = genai.Client()

# إدارة ذاكرة الجلسة لحفظ المحادثة
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "model", "text": "أهلاً بك! أنا مساعدك الذكي في الموارد البشرية. كيف يمكنني مساعدتك اليوم؟"}
    ]

# عرض الرسائل السابقة في الواجهة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["text"])

# استقبال مدخلات المستخدم الجديدة
if user_input := st.chat_input("اكتب رسالتك هنا..."):
    # عرض رسالة المستخدم فوراً
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "text": user_input})

    # إرسال المحادثة كاملة للنموذج للحفاظ على السياق (Context)
    try:
        with st.chat_message("model"):
            with st.spinner("جاري التفكير..."):
                # تجهيز التاريخ لارساله للـ API
                contents = [
                    genai.types.Content(
                        role="user" if m["role"] == "user" else "model",
                        parts=[genai.types.Part.from_text(text=m["text"])]
                    ) for m in st.session_state.messages
                ]
                
                # استدعاء الموديل وتمرير المعاملات (الحرارة والتوكنز)
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=contents,
                    config=genai.types.GenerateContentConfig(
                system_instruction="يجب أن تكون الإجابة في حدود 120 كلمة فقط.",
                temperature=0.6,
               
                        )
                )
                
                # عرض رد البوت وحفظه
                st.write(response.text)
                st.session_state.messages.append({"role": "model", "text": response.text})
                
    except Exception as e:
        st.error(f"حدث خطأ أثناء الاتصال بالـ API: {e}")