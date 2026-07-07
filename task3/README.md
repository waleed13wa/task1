شرح بسيط للـ workflow D

User: يطلب الطلب.
Prompt: نص السؤال أو الأمر.
Application: واجهة البرنامج التي تستقبل الطلب وترسله.
API: المرسول الذي ينقل الطلب للخادم السحابي ويعود بالإجابة.
LLM: العقل الذي يحلل ويفهم ويصنع الإجابة الذكية.



الأمثلة الثلاث:

مثال تطبيق ChatGPT (app)
المستخدم (User): أنت عندما تفتح المتصفح وتريد كتابة سؤال.

البرومبت (Prompt): تكتب له: "اكتب لي كود بايثون لحساب عمر المستخدم".

التطبيق (Application): واجهة موقع ChatGPT الفتحتها أمامك على الشاشة.

الـ API: بمجرد ضغطك على زر الإرسال، تقوم واجهة الموقع بإرسال نص سؤالك بشكل خفي عبر الإنترنت إلى خوادم الشركة.

الـ LLM: خادم شركة OpenAI (نموذج GPT) يستقبل النص، يحلله برمجياً، ويوجه الإجابة الذكية (كود البايثون)، ويعود بها الـ API لتظهر على شاشتك داخل الموقع.


مثال موقع ويب يستخدم الذكاء الاصطناعي (مثل متجر إلكتروني)
المستخدم (User): زبون يدخل على متجر عبايات أو ملابس ويريد تتبع شحنته.

البرومبت (Prompt): يكتب الشات بوت في أسفل الموقع: "أين شحنتي رقم #12345؟".

الـ API: يأخذ كود الموقع هذا السؤال ورقم الشحنة، ويرسله فوراً إلى نظام الذكاء الاصطناعي المرتبط بالمتجر.

الـ LLM: نموذج الذكاء الاصطناعي يقرأ البيانات، ويربطها بحالة الطقس أو التوصيل، ويوجه الرد.

التطبيق (Application): تظهر النتيجة فوراً للزبون داخل شات المتجر بشكل منسق: "أهلاً بك، شحنتك متوجهة الآن إلى مدينة جدة ومتوقع وصولها غداً".


مثال سكربت Python يستدعي الـ API (عمل ميكانيكي/مطور)
المستخدم والبرومبت: تكتب كود بايثون داخل الـ IDE (برنامج VS Code) يقرأ ملف نصي طويل جداً يحتوي على مقال علمي، والبرومبت المكتوب في الكود هو: "لخص هذا المقال في 5 نقاط رئيسية".

الـ API: الكود يستخدم مكتبة مخصصة (مثل مكتبة google-genai أو openai) ويرسل النص والبرومبت عبر الإنترنت مستخدماً الـ API Key السري المخزن في ملف الـ .env.

الـ LLM: يستقبل النموذج اللغوي (مثل Gemini) المقال ويقوم بتلخيصه، ثم يعيد الإجابة لكود البايثون.

التطبيق (Application): يستقبل كود البايثون هذه الإجابة ويعرضها للمستخدم بالشكل النهائي المطلوب (سواء بطباعتها على الشاشة، أو إظهارها داخل واجهة موقع أو تطبيق جوال).



What is an API?
For me, I see an API as a "waiter" in a restaurant. As a developer, my application cannot go directly into the kitchen (the servers of big companies like OpenAI) to fetch data. Instead, I use the API as a digital bridge; my code sends a request to it, it delivers the request to the cloud server, and then returns to me with the prepared response. Simply put, it is the communication tool that allows my software to talk to other programs and services.

What is a CLI?
The CLI used to interact with the operating system or specific software by executing sequential text commands. Instead of relying on a Graphical User Interface (GUI) and clicking buttons, I type commands into a terminal to directly instruct the system to perform tasks, such as managing files, running Docker containers, or pushing Git repositories.

What is an IDE?
An IDE (Integrated Development Environment) is the core software where I write my code (like VS Code). To me, it is not just a basic text editor; it is a complete workspace that gathers everything I need in one place: an intelligent editor that highlights syntax and catches bugs, a built-in terminal (CLI), and integrated tools to manage and push repositories directly.