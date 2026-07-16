"""
This is the "knowledge base" the RAG chatbot searches through.
Add more entries any time — each one becomes a searchable chunk.
"""

INTERVIEW_DOCS = [
    {
        "id": "behavioral_star",
        "text": (
            "The STAR method is a structured way to answer behavioral "
            "interview questions. STAR stands for Situation, Task, Action, "
            "Result. First describe the Situation you were in, then the "
            "Task you needed to accomplish, then the specific Actions you "
            "took, and finally the Result or outcome, ideally with a "
            "measurable impact. Example: 'In my last internship (Situation), "
            "I was asked to fix a slow database query (Task). I profiled the "
            "query, added an index, and rewrote a join (Action). This cut "
            "response time by 70% (Result).'"
        ),
    },
    {
        "id": "tell_me_about_yourself",
        "text": (
            "For 'Tell me about yourself', use the Present-Past-Future "
            "framework: start with your current role/status, briefly cover "
            "relevant past experience that led you here, then explain why "
            "you're excited about this specific opportunity. Keep it under "
            "2 minutes, and end by connecting your background to the job "
            "you're applying for."
        ),
    },
    {
        "id": "weakness_question",
        "text": (
            "When asked about your greatest weakness, pick a real but not "
            "disqualifying weakness, show self-awareness, and describe the "
            "concrete steps you are taking to improve. Avoid fake weaknesses "
            "like 'I work too hard' or 'I'm a perfectionist' — interviewers "
            "have heard these many times and they can come across as insincere."
        ),
    },
    {
        "id": "system_design_basics",
        "text": (
            "For system design interviews: first clarify requirements and "
            "scale (users, requests per second, data size). Then sketch a "
            "high-level architecture: client, load balancer, application "
            "servers, cache, database. Discuss trade-offs like SQL vs NoSQL, "
            "caching strategy, and how you'd handle scaling reads vs writes. "
            "Always state assumptions out loud."
        ),
    },
    {
        "id": "dsa_prep",
        "text": (
            "For data structures & algorithm interviews, focus on arrays, "
            "hashmaps, two pointers, sliding window, trees, graphs (BFS/DFS), "
            "and dynamic programming. Practice explaining your approach out "
            "loud before coding, state the time and space complexity, and "
            "test with edge cases like empty input or duplicates."
        ),
    },
    {
        "id": "why_this_company",
        "text": (
            "For 'Why do you want to work here?', research the company's "
            "product, recent news, and mission. Connect specific things you "
            "admire about the company to your own skills and career goals. "
            "Avoid generic answers like 'great culture' without specifics."
        ),
    },
    {
        "id": "salary_negotiation",
        "text": (
            "When discussing salary, try to get the employer to share their "
            "range first. Research market rates for the role, location, and "
            "your experience level beforehand. If pressed for a number early, "
            "you can give a well-researched range instead of a single figure."
        ),
    },
    {
        "id": "questions_to_ask",
        "text": (
            "Always prepare 2-3 questions to ask the interviewer. Good "
            "examples: 'What does success look like in this role after 6 "
            "months?', 'What are the biggest challenges the team is facing "
            "right now?', 'How would you describe the team's working style?'"
        ),
    },
    {
        "id": "mock_technical_hr",
        "text": (
            "HR round questions commonly include: strengths/weaknesses, "
            "reason for leaving previous job, salary expectations, notice "
            "period, and long-term career goals. Keep answers honest, "
            "concise, and aligned with the role you're interviewing for."
        ),
    },
    {
        "id": "resume_screening_tips",
        "text": (
            "Recruiters often scan a resume for 6-10 seconds initially. Make "
            "sure your most relevant experience and measurable achievements "
            "are near the top, use action verbs, and tailor keywords to match "
            "the job description so you pass automated resume screening."
        ),
    },
]