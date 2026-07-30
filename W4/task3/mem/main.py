import os
import sys
from curl_cffi import requests

def fetch_target_data(target_url: str):
    """
    Fetches data from a target URL securely using browser impersonation,
    adhering strictly to the SKILL.md constraints (curl_cffi + try/except).
    """
    print(f"[*] Initializing request to: {target_url}")
    
    try:
        # تنفيذ الطلب باستخدام مكتبة curl_cffi لتجاوز الحماية (حسب القاعدة الصارمة)
        response = requests.get(target_url, impersonate="chrome", timeout=15)
        
        if response.status_code == 200:
            print("[+] Data fetched successfully!")
            return response.text
        else:
            print(f"[-] Server returned unexpected status code: {response.status_code}")
            return None
            
    except Exception as err:
        # التعامل الإجباري مع الأخطاء لمنع توقف السكريبت (حسب القاعدة الصارمة)
        print(f"[!] Critical error occurred during network request: {err}")
        return None

if __name__ == "__main__":
    # رابط تجريبي للاختبار الفعلي
    test_url = "https://httpbin.org/json"
    html_result = fetch_target_data(test_url)
    
    if html_result:
        print("[*] Execution completed cleanly.")
    else:
        print("[!] Execution failed.")