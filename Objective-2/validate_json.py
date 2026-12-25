
import json

# Sample JSON output received from AI
response = '''
{
    "name": "Alex",
    "age": 20,
    "department": "Computer Science",
    "cgpa": 9.2,
    "status": "Passed"
}
'''

# Convert JSON string into Python data
data = json.loads(response)

# Display the extracted information
print("Valid JSON format")

for key, value in data.items():
    print(key, ":", value)
