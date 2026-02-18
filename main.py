import os

path = os.path.join(os.getcwd(), "target.url")
url = input("Enter the URL to save: ")

enforcelockdown = input("Input y if you want to lock the device during the assessment: ").strip().lower() == "y"
enabletextsuggestion = input("Input y if you want to enable text suggestion during the assessment: ").strip().lower() == "y"
enablescreenmonitoring = input("Input y if you want to enable screen monitoring during the assessment: ").strip().lower() == "y"
requierprinting = input("Input y if you want to require printing during the assessment: ").strip().lower() == "y"

ms_edu_url = 'ms-edu-secureassessment:' + url
if enforcelockdown or enabletextsuggestion or enablescreenmonitoring or requierprinting:
    ms_edu_url += '#'
if enforcelockdown:
    ms_edu_url += 'enforcelockdown'
if enabletextsuggestion:
    if enforcelockdown:
        ms_edu_url += '&'
    ms_edu_url += 'enableTextSuggestion'
if enablescreenmonitoring:
    if enforcelockdown or enabletextsuggestion:
        ms_edu_url += '&'
    ms_edu_url += 'enableScreenMonitoring'
if requierprinting:
    if enforcelockdown or enabletextsuggestion or enablescreenmonitoring:
        ms_edu_url += '&'
    ms_edu_url += 'requirePrinting'

print("Generated URL: " + ms_edu_url)

url_code = \
"""[{000214A0-0000-0000-C000-000000000046}]
Prop3=19,11
[InternetShortcut]
IDList=
URL="""
url_code += ms_edu_url

try:
    with open(path, "w") as file:
        file.write(url_code)
except Exception as e:
    print("An error occurred while saving the URL: " + str(e))
else:
    print(f"URL saved to {path}")