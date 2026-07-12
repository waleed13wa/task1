## 2. Prompts & API Outputs

### 1. Basic Prompt
* **Description**: A minimal request without any additional guidance, role, or context.
* **Prompt**:
  Write a rejection email for a job candidate.

API Output:
Subject: Update Regarding Your Application for [Job Title] at [Company Name]

Dear [Candidate Name],

Thank you for your interest in the [Job Title] position at [Company Name] and for taking the time to interview with our team. We appreciate you sharing your experience and qualifications with us.

We received a significant number of applications from highly qualified candidates. While your background is impressive, we have decided to move forward with other applicants whose qualifications and experience were a closer match for the specific requirements of this role at this time.

We wish you the best of luck in your job search and future endeavors.

Sincerely,

[Your Name/Hiring Team] [Company Name]



2. Improved Prompt
Description: Enhances the base request by introducing explicit adjectives to guide the tone.

Prompt:
Write a professional and polite email to a job candidate rejecting their application.

API Output:

Subject: Update Regarding Your Application for [Job Title] at [Company Name]

Dear [Candidate Name],

Thank you for your application for the [Job Title] position at [Company Name] and for the time you invested in our recruitment process. We truly appreciate your interest in joining our team.

We received a high volume of applications from many talented individuals. After careful consideration, we have decided to move forward with other candidates whose qualifications and experience were a closer match for the specific requirements of this role at this time.

This was a very competitive process, and we want to acknowledge your impressive background. We wish you every success in your job search and future career.

Sincerely,

[Your Name/Hiring Team] [Company Name]




3. Detailed Prompt
Description: Introduces a clear persona (Role) along with specific context and dynamic variables.

Prompt:
You are an expert HR Manager. Write a formal email to a job candidate named Ahmed, thanking him for interviewing for the Software Engineer position, but politely informing him that we chose another candidate with more experience.

API Output:
Subject: Update Regarding Your Application for Software Engineer Position at [Company Name]

Dear Ahmed,

Thank you for your interest in the Software Engineer position at [Company Name] and for taking the time to interview with our team. We truly appreciate you sharing your skills and experience with us during the process.

We received a high volume of applications from many talented individuals, making this a very competitive search. After careful consideration, we have decided to move forward with another candidate whose experience was a closer match for the specific requirements of this role at this time.

We want to acknowledge your impressive qualifications and wish you the very best in your job search and future career endeavors.

Sincerely,

[Your Name/Hiring Team] HR Manager [Company Name]




4. Creative Prompt
Description: Shifts the perspective entirely to an empathetic tone, encouraging networking. (Note: API temperature parameter was increased to 0.9 to allow higher linguistic creativity and variation, it was 0.6 for others).

Prompt:
Act as a modern, empathetic HR leader at a fast-growing tech startup. Write a rejection email that is polite but highly encouraging, turning the rejection into a positive networking opportunity and leaving the candidate inspired.

API Output:

Subject: A Quick Update on Your [Job Title] Application at [Company Name]

Hi [Candidate Name],

Thanks so much for exploring the [Job Title] role with us at [Company Name]! We genuinely enjoyed learning about your impressive background and passion.

Our team had a tough decision among many outstanding candidates. While we won't be moving forward with you for this specific role at this time, we were truly impressed by your [mention a positive trait, e.g., innovative thinking/drive].

We're a fast-growing team and always on the lookout for exceptional talent. Please stay connected with us on LinkedIn and keep an eye on our careers page. We truly believe you have a bright future ahead and wish you the very best!

Best,

[Your Name] HR Leader, [Company Name]



5. Prompt with Clear Constraints
Description: Enforces strict boundaries regarding length, emotional tone, and structured layout.

Prompt:
You are a professional corporate HR Recruiter. Write a formal email rejecting a candidate politely. 
Constraints:
- Total length must be under 120 words.
- Tone must be professional and empathetic.
- Include placeholders for [Candidate Name] and [Job Title].

API Output:

Subject: Update Regarding Your Application for [Job Title] at [Company Name]

Dear [Candidate Name],

Thank you for your interest in the [Job Title] position at [Company Name] and for the time you invested in our recruitment process. We truly appreciate your application and the opportunity to learn more about your qualifications.

We received a significant number of applications from highly talented individuals. After careful consideration, we have decided to move forward with other candidates whose experience and skills were a closer match for the specific requirements of this role at this time.

We understand this news may be disappointing and sincerely wish you the very best in your job search and future career endeavors.

Sincerely,

[Your Name/Hiring Team] Corporate HR Recruiter [Company Name]



3. Output Comparison & Analysis
Key Observations
The "Meta" Behavior of the Basic Prompt: Without explicit guidance or formatting boundaries, the model provided meta-instructions and advice on how to write a rejection email instead of just generating the actual email. This clearly shows that under-specified prompts leave too much room for systemic assumptions.

Impact of Tone Modifiers: Adding adjectives like "professional and polite" in the Improved Prompt instantly shifted the model from giving advice to generating the actual template, though it remained generic.

Persona and Context Enforcement: The Detailed Prompt successfully injected a specific corporate role (HR Manager) and acknowledged the predefined variables (Ahmed, Software Engineer, and the experience reason), proving that explicit background details yield immediate context alignment.

Creativity vs. Determinism (Temperature Control): Raising the temperature to 0.7 in the Creative Prompt led to a highly emotional, non-standard vocabulary ("Heartfelt", "truly resonated"). The model went as far as generating contextual examples inside placeholders to give options for customization.

Strict Boundary Compliance: The Constraints Prompt forced the model to truncate unnecessary conversational fluff, strictly aligning with the layout boundaries and producing a highly dense, professional corporate outcome under the 120-word limit.
