#Write the following yourself:
#1. Import Python's re module.
#2. Create a variable called text containing a sentence with a DOI.
#3. Use re.search() to find the DOI.
#4. If a match exists, print the DOI using .group().
#5. Otherwise, print "DOI not found". 
import re
text="This is a sample text containing a DOI: 10.1000/xyz123 for testing purposes."
match = re.search(r'\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b', text, re.IGNORECASE)
if match:
    print("DOI found:", match.group())  
else:
    print("DOI not found")                  

def extract_doi(text):
    match = re.search(r'\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b', text, re.IGNORECASE)
    if match:
        return match.group()

    return " "

print(extract_doi("DOI: 10.1038/s41586-020-2649-2"))

print(extract_doi("No DOI available in this paper."))

print(extract_doi("Published at 10.1016/j.jacc.2021.03.006"))