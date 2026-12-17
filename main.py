from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
entry = """Subject: Quick idea for {{company}} / {{pain}} at {{company}}? / Worth a 10-min look?
Hi {{first_name}} — noticed {{specific_trigger}} at {{company}}. Teams in that spot usually lose time on {{pain}}.
Formula: Trigger → Pain → Proof → Tiny ask.
"We helped a similar team cut {{metric}} by {{result}} in {{timeframe}}" (only if true).
Open to a 10-minute look at how it'd work for you? If not, a simple "no" is fine.
Follow-up (3 days later): Floating this up, {{first_name}} — want me to send the 2-line version instead?
Rules: one trigger, one pain, one proof, one ask. No fake data, no attachments, under 75 words.
"""
Path("/output/entry.txt").write_text(entry, encoding="utf-8")
