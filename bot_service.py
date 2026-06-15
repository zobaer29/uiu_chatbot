import re
import uuid

class UIUAdmissionBot:
    def __init__(self):
        # FAQ Database with Spring 2026 admission info
        self.faq = {
            # Application Process
            "how to apply": "Apply online at admission.uiu.ac.bd or visit UIU office (Dhaka). Online application is available 24/7.",
            "apply": "Apply online at admission.uiu.ac.bd or visit UIU office at Khilkhet, Dhaka.",
            "application form": "Download from admission.uiu.ac.bd or collect from UIU office (Khilkhet, Dhaka) for 1000 BDT.",
            "where to apply": "Online: admission.uiu.ac.bd | Office: UIU Building, Khilkhet, Dhaka (9 AM - 4 PM)",
            
            # Fees
            "application fee": "1000 BDT for undergraduate programs.",
            "fee": "Application fee: 1000 BDT. Tuition varies by program (BSc: ~45,000 BDT/semester).",
            "tuition fee": "BSc CSE: ~45,000 BDT/semester. BSc EEE: ~48,000 BDT/semester. Contact admission office for exact fees.",
            "how much fee": "Application: 1000 BDT. Tuition: BSc CSE ~45,000 BDT/semester, BSc EEE ~48,000 BDT/semester.",
            
            # Eligibility
            "eligibility": "Minimum GPA 2.5 in SSC and 2.5 in HSC (or equivalent). No third division in academic history.",
            "requirements": "SSC: GPA >=2.5, HSC: GPA >=2.5. Total GPA >=5.00. No third division. Valid NID/Birth certificate.",
            "gpa requirement": "Minimum GPA 2.5 in SSC and GPA 2.5 in HSC. Total combined GPA must be >=5.00.",
            "minimum gpa": "GPA 2.5 in SSC + GPA 2.5 in HSC = Total 5.00 minimum.",
            "who can apply": "SSC/HSC pass (or equivalent) with GPA >=2.5 each, total >=5.00. No third division.",
            
            # Admission Test
            "admission test": "No admission test for Spring 2026! Admission based on SSC+HSC GPA only.",
            "test": "No admission test required for Spring 2026 undergraduate programs.",
            "written test": "Not required. Spring 2026 admission is GPA-based only.",
            
            # Programs
            "programs": "Undergraduate: BSc in CSE, EEE, ECE, ME, CE, BBA, BSc in Architecture. Graduate: MBA, MSc in CSE, MSc in EEE.",
            "courses": "BSc: CSE, EEE, ECE, ME, CE, Architecture, BBA. Graduate: MBA, MSc CSE, MSc EEE.",
            "bachelor": "BSc CSE, EEE, ECE, ME (Mechanical), CE (Civil), Architecture, BBA.",
            "what programs": "Undergraduate: CSE, EEE, ECE, Mechanical, Civil, Architecture, BBA. Graduate: MBA, MSc CSE, MSc EEE.",
            
            # Deadline
            "deadline": "Spring 2026 application deadline: January 14, 2026 (10 PM). Apply before deadline!",
            "date": "Application: Until Jan 14, 2026 (10 PM). Result: Jan 17, 2026. Classes: Spring 2026.",
            "when last": "January 14, 2026 at 10:00 PM (Online submission deadline).",
            "last date": "Jan 14, 2026, 10 PM for online application.",
            
            # Result
            "result": "Admission result: January 17, 2026. Check on admission.uiu.ac.bd",
            "when result": "Result published: January 17, 2026. Download from admission.uiu.ac.bd",
            "result date": "January 17, 2026",
            
            # Contact
            "contact": "Phone: +880-2-8812XXX | Email: admission@uiu.ac.bd | Office: Khilkhet, Dhaka (9 AM - 4 PM)",
            "phone": "+880-2-8812XXX or visit admission.uiu.ac.bd",
            "email": "admission@uiu.ac.bd",
            "office": "UIU Building, Khilkhet, Dhaka. Open: 9 AM - 4 PM (Saturday-Thursday)",
            
            # Scholarships
            "scholarship": "Merit-based scholarships available (up to 50% tuition). GPA >=3.50 has higher chances.",
            "scholarship available": "Yes! Merit-based scholarships up to 50% tuition. High GPA (>=3.50) preferred.",
            "discount": "Merit scholarships up to 50% tuition fee for high GPA students.",
            
            # Semester
            "spring 2026": "Spring 2026 admission open! Apply until Jan 14. Result Jan 17. No admission test. GPA-based only.",
            "spring": "Spring 2026: Apply until Jan 14, 2026. Result Jan 17. No test. GPA >=2.5 each in SSC+HSC.",
            "semester": "Spring 2026 semester admission open. Deadline: Jan 14, 2026.",
            
            # General
            "uiu": "United International University (UIU), Khilkhet, Dhaka. Top-ranked private university in Bangladesh.",
            "admission": "Spring 2026 admission open! Apply at admission.uiu.ac.bd. Deadline: Jan 14, 2026. No test.",
            "hello": "Hello! I'm your UIU Admission Assistant. Ask me about: application, fee, eligibility, programs, deadline, result, contact.",
            "hi": "Hi! I help with UIU Spring 2026 admission. Ask about: how to apply, fee, GPA requirement, programs, deadline.",
            "help": "Ask me about:\n• How to apply\n• Application fee\n• GPA requirement\n• Available programs\n• Admission deadline\n• Result date\n• Contact info",
        }

        # Intent mapping keywords
        self.keywords = {
            "apply": "how to apply",
            "how to": "how to apply",
            "application": "how to apply",
            "fee": "fee",
            "cost": "fee",
            "price": "fee",
            "money": "fee",
            "gpa": "gpa requirement",
            "requirement": "eligibility",
            "eligibility": "eligibility",
            "qualify": "eligibility",
            "program": "programs",
            "course": "courses",
            "subject": "courses",
            "deadline": "deadline",
            "date": "deadline",
            "when": "deadline",
            "last": "last date",
            "result": "result",
            "outcome": "result",
            "test": "admission test",
            "exam": "admission test",
            "written": "written test",
            "scholarship": "scholarship",
            "waiver": "scholarship",
            "contact": "contact",
            "phone": "phone",
            "email": "email",
            "office": "office",
            "hi": "hello",
            "hello": "hello",
            "hey": "hello",
            "help": "help"
        }

        # Context store to manage state across sessions
        self.sessions = {}

    def get_or_create_session(self, session_id):
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "last_intent": None,
                "history": []
            }
        return self.sessions[session_id]

    def _get_pattern(self, phrase):
        words = phrase.split()
        pattern_parts = []
        for word in words:
            if word.endswith('s') and len(word) > 3:
                pattern_parts.append(re.escape(word[:-1]) + r's?')
            else:
                pattern_parts.append(re.escape(word) + r's?')
        return r'\b' + r'\s+'.join(pattern_parts) + r'\b'

    def detect_intent(self, question):
        # 1. Exact matches or word-boundary matches in FAQ keys (longest keys checked first)
        for key in sorted(self.faq.keys(), key=len, reverse=True):
            pattern = self._get_pattern(key)
            if re.search(pattern, question):
                return key

        # 2. Keyword matching with word-boundary checks (longest keywords checked first)
        for keyword, faq_key in sorted(self.keywords.items(), key=lambda x: len(x[0]), reverse=True):
            pattern = self._get_pattern(keyword)
            if re.search(pattern, question):
                return faq_key

        return None

    def find_answer(self, question, session_id):
        question = question.lower().strip()
        session = self.get_or_create_session(session_id)
        
        # 1. Detect Intent
        intent = self.detect_intent(question)
        
        # 2. Handle Context-Aware Follow-ups
        if not intent and session["last_intent"]:
            # Check for vague follow-ups based on the last intent
            if "what about" in question or "and" in question or "how much" in question:
                if session["last_intent"] in ["how to apply", "deadline"]:
                    if "cost" in question or "much" in question:
                        intent = "fee"
                elif session["last_intent"] in ["programs", "courses"]:
                    if "when" in question:
                        intent = "deadline"
                    elif "how" in question:
                        intent = "how to apply"

        # 3. Formulate Answer
        if intent:
            answer = self.faq.get(intent, self.faq["help"])
            session["last_intent"] = intent
        else:
            answer = "I'm not sure about that. Try asking about:\n• How to apply\n• Application fee\n• GPA requirement\n• Available programs\n• Admission deadline\n• Result date\n• Contact info"
            
        session["history"].append({"user": question, "bot": answer})
        
        return {
            "answer": answer,
            "intent": intent,
            "session_id": session_id
        }
