# seed_data.py (extended)
from pymongo import MongoClient
import os
import json
import pathlib

# 1. Configuration and Connection
# ---------------------------------------------------------
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["citizen_portal"]

# Define Collections
services_col = db["services"]
categories_col = db["categories"]
officers_col = db["officers"]
ads_col = db["ads"]

# 2. Clean existing data (Reset)
# ---------------------------------------------------------
print("Cleaning old data...")
services_col.delete_many({})
categories_col.delete_many({})
officers_col.delete_many({})
ads_col.delete_many({})

# 3. Seed Categories
# ---------------------------------------------------------
categories = [
    {
        "id": "cat_it",
        "name": {
            "en": "IT & Digital",
            "si": "තොරතුරු/ඩිජිටල්",
            "ta": "தகவல் மற்றும் டிஜிட்டல்"
        },
        "ministry_ids": ["ministry_it"]
    },
    {
        "id": "cat_public",
        "name": {
            "en": "Public Administration",
            "si": "පොදු පරිපාලන",
            "ta": "பொது நிர்வாகம்"
        },
        "ministry_ids": ["ministry_public"]
    },
    {
        "id": "cat_land",
        "name": {
            "en": "Land & Housing",
            "si": "භූමි/නිවොස",
            "ta": "நிலம் மற்றும் வீடுகள்"
        },
        "ministry_ids": ["ministry_housing", "ministry_land"]
    }
]

categories_col.insert_many(categories)
print(f"Inserted {len(categories)} categories.")

# 4. Seed Officers
# ---------------------------------------------------------
officers = [
    {
        "id": "off_it_01",
        "name": "Ms. Nayana Perera",
        "role": "Director - Digital Services",
        "ministry_id": "ministry_it",
        "contact": {
            "email": "nayana@it.gov.lk",
            "phone": "071-xxxxxxx"
        }
    },
    {
        "id": "off_public_01",
        "name": "Mr. Ruwan Silva",
        "role": "Assistant Secretary - Public Admin",
        "ministry_id": "ministry_public",
        "contact": {
            "email": "ruwan@pub.gov.lk",
            "phone": "071-yyyyyyy"
        }
    }
]

officers_col.insert_many(officers)
print(f"Inserted {len(officers)} officers.")

# 5. Seed Ads/Announcements
# ---------------------------------------------------------
ads = [
    {
        "id": "ad_courses_01",
        "title": "Free Digital Skills Course",
        "body": "Enroll now for government digital skills training. Limited seats.",
        "link": "https://spacexp.edu.lk/courses",
        "start": None,
        "end": None,
        "image": "/static/img/course-card.png"
    },
    {
        "id": "ad_exams_01",
        "title": "Exam Results Portal",
        "body": "Check latest exam results",
        "link": "https://exam.gov.lk/results",
        "start": None,
        "end": None,
        "image": None
    }
]

ads_col.insert_many(ads)
print(f"Inserted {len(ads)} ads.")

# 6. Seed Services (Ministries & Docs)
# ---------------------------------------------------------
docs = [
    {
        "id": "ministry_it",
        "category": "cat_it",
        "name": {
            "en": "Ministry of IT & Digital Affairs",
            "si": "තොරතුරු/ඩිජිටල්",
            "ta": "தகவல் மற்றும் டிஜிட்டல்"
        },
        "subservices": [
            {
                "id": "it_cert",
                "name": {
                    "en": "IT Certificates",
                    "si": "අයිටී සහතික",
                    "ta": "ஐடி சான்றிதழ்"
                },
                "questions": [
                    {
                        "q": {"en": "How to apply for an IT certificate?"},
                        "answer": {"en": "Fill online form and upload NIC."},
                        "downloads": ["/static/forms/it_cert_form.pdf"],
                        "location": "https://maps.google.com/?q=Ministry+of+IT",
                        "instructions": "Visit the digital portal, register and submit application."
                    }
                ]
            }
        ]
    }
    # You can add more ministries here...
]

services_col.insert_many(docs)
print(f"Inserted {len(docs)} service documents.")

print("Seed complete.")