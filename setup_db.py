"""Create campus_faq.db and load sample data.

Usage:  python setup_db.py          (resets the table, then loads sample FAQs)

NOTE: topics listed in UNANSWERED_TEST_QUESTIONS are deliberately NOT stored, so the
assistant can be tested on abstention (Feature 5).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "app"))
from database import add_faq, get_all_faqs, reset_db  # noqa: E402

SAMPLE_FAQS = [
    # Admissions
    ("What are the admission requirements for Computer Science?",
     "Admission requirements for Computer Science include a high school diploma with mathematics, minimum 60% marks, and valid JEE Main score.",
     "Admissions"),
    ("When is the application deadline for B.Tech?",
     "The application deadline for B.Tech is typically June 30th each year. Please check the official website for exact dates.",
     "Admissions"),
    ("Where is the admission office?",
     "The Admission Office is on the ground floor of the Administrative Block.", "Admissions"),
    ("What are the admission office timings?",
     "The Admission Office is open Monday to Friday, 9:00 AM to 4:30 PM.", "Admissions"),
    # Academics
    ("What is the course structure for B.Sc. Physics?",
     "The B.Sc. Physics course structure includes classical mechanics, thermodynamics, electromagnetism, and quantum mechanics across 6 semesters.",
     "Academics"),
    ("How many credits are required to graduate?",
     "A minimum of 120 credits are required to graduate with a bachelor's degree. Consult your academic advisor for specific requirements.",
     "Academics"),
    ("What is the minimum attendance required?",
     "Students must maintain at least 75% attendance in each course to be eligible for exams.", "Academics"),
    # Examination
    ("When will the exam results be declared?",
     "Exam results are typically declared within 4-6 weeks after the last examination paper. Check the university portal for updates.",
     "Examination"),
    ("What is the re-evaluation process?",
     "The re-evaluation process application window opens 10 days after result declaration. A fee of Rs. 500 per subject is required.",
     "Examination"),
    ("How do I get my exam hall ticket?",
     "Hall tickets are issued by the Examination Section after attendance eligibility is verified.", "Examination"),
    # Library
    ("What are the library working hours?",
     "The library is open from 8:00 AM to 10:00 PM on weekdays and 9:00 AM to 6:00 PM on weekends during semester.",
     "Library"),
    ("Can I reserve books online?",
     "Book reservation is available through the library portal. Login with your student ID to reserve and collect books.",
     "Library"),
    # Placement
    ("When is the placement season?",
     "Placement season typically occurs during the final semester, usually between November and February.",
     "Placement"),
    ("What companies visit the campus for placements?",
     "Placement company visits vary by year. Check the placement cell portal for the current year's recruiter list.",
     "Placement"),
    ("How do I contact the placement cell?",
     "Contact the Placement Cell at placements@college.example or visit the Training and Placement Office.",
     "Placement"),
    # Facilities
    ("Where is the canteen located?",
     "The main canteen is located behind the academic building, near the sports complex.", "Facilities"),
    ("What are the hostel facilities available?",
     "Hostel facilities include separate accommodations for boys and girls, mess services, and internet connectivity.",
     "Facilities"),
    ("Is Wi-Fi available on campus?",
     "Campus Wi-Fi is available in classrooms, labs and the library using your student login.", "Facilities"),
]

# Deliberately NOT in the knowledge base (abstention tests):
UNANSWERED_TEST_QUESTIONS = [
    "What is the exact fee for B.Tech per semester?",
    "When is the next cultural festival?",
]

if __name__ == "__main__":
    reset_db()
    for q, a, c in SAMPLE_FAQS:
        add_faq(q, a, c)
    print(f"campus_faq.db ready with {len(get_all_faqs())} FAQs.")
    print("Abstention test questions (not stored):")
    for q in UNANSWERED_TEST_QUESTIONS:
        print("  -", q)
