# handlers.py - CARE WhatsApp Bot Message Handler

# Simulated CARE patient database
PATIENT_DATA = {
    "patient1": {
        "name": "Rahul Sharma",
        "records": "Admitted: 20 Mar 2026 | Diagnosis: Pneumonia",
        "medications": "1. Amoxicillin 500mg\n2. Paracetamol 650mg",
        "procedures": "Chest X-Ray done on 21 Mar 2026",
        "schedule": "Follow-up on 30 Mar 2026 at 10:00 AM"
    }
}

# Simulated staff database
STAFF_DATA = {
    "staff1": {
        "name": "Dr. Priya",
        "patients": ["Rahul Sharma", "Amit Verma"]
    }
}

def handle_message(message, from_number):
    message = message.lower().strip()

    # Greeting
    if message in ("hi", "hello", "hey", "start"):
        return (
            "Welcome to CARE Health Bot!\n\n"
            "Please choose:\n"
            "1. Patient\n"
            "2. Hospital Staff\n\n"
            "Reply with 1 or 2"
        )

    # Patient menu
    elif message == "1":
        return (
            "Patient Menu:\n\n"
            "A. My Records\n"
            "B. My Medications\n"
            "C. My Procedures\n"
            "D. My Schedule\n\n"
            "Reply A, B, C or D"
        )

    # Staff menu
    elif message == "2":
        return (
            "Staff Menu:\n\n"
            "A. View My Patients\n"
            "B. Patient Records\n\n"
            "Reply A or B"
        )

    # Patient responses
    elif message == "a":
        data = PATIENT_DATA["patient1"]
        return f"Your Records:\n{data['records']}"

    elif message == "b":
        data = PATIENT_DATA["patient1"]
        return f"Your Medications:\n{data['medications']}"

    elif message == "c":
        data = PATIENT_DATA["patient1"]
        return f"Your Procedures:\n{data['procedures']}"

    elif message == "d":
        data = PATIENT_DATA["patient1"]
        return f"Your Schedule:\n{data['schedule']}"

    # Exit
    elif message in ("quit", "exit", "bye"):
        return "Thank you for using CARE Bot. Stay healthy!"

    # Default
    else:
        return (
            "Sorry, I did not understand that.\n"
            "Type 'Hi' to start again."
        )