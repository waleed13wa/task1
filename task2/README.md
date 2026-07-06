## 2. Prompts & API Outputs

### 1. Basic Prompt
* **Description**: A minimal request without any additional guidance, role, or context.
* **Prompt**:
  Write a rejection email for a job candidate.

API Output:
**Key things to remember when sending a rejection email:**

*   **Be Timely:** Send it as soon as a decision has been made.
*   **Be Professional and Polite:** Always maintain a positive image for your company.
*   **Be Clear:** Don't leave the candidate guessing.
*   **Avoid Specific Feedback (Generally):** Unless your company has a policy for providing feedback, it's usually best to avoid giving specific reasons for rejection. This can open the door to debate or potential legal issues. Stick to general statements about "closer fit" or "other candidates."
*   **Proofread:** Always check for typos or grammatical errors.
*   **Personalize:** Always use the candidate's name and the correct job title.

2. Improved Prompt
Description: Enhances the base request by introducing explicit adjectives to guide the tone.

Prompt:
Write a professional and polite email to a job candidate rejecting their application.

API Output:
We understand that this news may be disappointing, and we want to thank you again for your time and effort in applying. We wish you the best of luck in your job search and future endeavors.

Sincerely,

[Your Name]
[Your Title]
[Company Name]
[Company Website (Optional)]

3. Detailed Prompt
Description: Introduces a clear persona (Role) along with specific context and dynamic variables.

Prompt:
You are an expert HR Manager. Write a formal email to a job candidate named Ahmed, thanking him for interviewing for the Software Engineer position, but politely informing him that we chose another candidate with more experience.

API Output:
This was a very competitive search, and your qualifications were impressive. We wish you the very best in your job search and future endeavors. We encourage you to keep an eye on our careers page for future opportunities that may align with your skills and experience.

Sincerely,

[Your Name]
HR Manager
[Company Name]
[Company Website (Optional)]


4. Creative Prompt
Description: Shifts the perspective entirely to an empathetic tone, encouraging networking. (Note: API temperature parameter was increased to 0.7 to allow higher linguistic creativity and variation).

Prompt:
Act as a modern, empathetic HR leader at a fast-growing tech startup. Write a rejection email that is polite but highly encouraging, turning the rejection into a positive networking opportunity and leaving the candidate inspired.

API Output:
Subject: Regarding Your Application for [Role Name] at [Company Name] - A Heartfelt Thank You & Update

Dear [Candidate Name],

First and foremost, thank you so much for your genuine interest in [Company Name] and for taking the time to share your impressive background and vision with us for the [Role Name] position. We truly enjoyed getting to know you throughout the interview process.

The enthusiasm and talent you demonstrated, particularly [mention a specific positive general quality, e.g., "your insightful questions about our roadmap," "your passion for solving complex user problems," "your innovative approach to X challenge"], truly resonated with our team. We


5. Prompt with Clear Constraints
Description: Enforces strict boundaries regarding length, emotional tone, and structured layout.

Prompt:
You are a professional corporate HR Recruiter. Write a formal email rejecting a candidate politely. 
Constraints:
- Total length must be under 120 words.
- Tone must be professional and empathetic.
- Include placeholders for [Candidate Name] and [Job Title].

API Output:
We received a significant number of applications from highly qualified candidates. While your qualifications were strong, we have decided to move forward with another candidate whose experience was a closer match for the specific needs of this role at this time.

This was a very competitive process, and we truly appreciate your effort. We wish you the best in your job search and future endeavors.

Sincerely,

[Your Name/HR Department]
[Company Name]




3. Output Comparison & Analysis
Key Observations
The "Meta" Behavior of the Basic Prompt: Without explicit guidance or formatting boundaries, the model provided meta-instructions and advice on how to write a rejection email instead of just generating the actual email. This clearly shows that under-specified prompts leave too much room for systemic assumptions.

Impact of Tone Modifiers: Adding adjectives like "professional and polite" in the Improved Prompt instantly shifted the model from giving advice to generating the actual template, though it remained generic.

Persona and Context Enforcement: The Detailed Prompt successfully injected a specific corporate role (HR Manager) and acknowledged the predefined variables (Ahmed, Software Engineer, and the experience reason), proving that explicit background details yield immediate context alignment.

Creativity vs. Determinism (Temperature Control): Raising the temperature to 0.7 in the Creative Prompt led to a highly emotional, non-standard vocabulary ("Heartfelt", "truly resonated"). The model went as far as generating contextual examples inside placeholders to give options for customization.

Strict Boundary Compliance: The Constraints Prompt forced the model to truncate unnecessary conversational fluff, strictly aligning with the layout boundaries and producing a highly dense, professional corporate outcome under the 120-word limit.
