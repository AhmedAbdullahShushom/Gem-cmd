import sys
if len(sys.argv) > 1:
    upt = " ".join(sys.argv[1:]) 
else:
    print("No argument provided")
    upt = str(input("prompt:")) 
if len(upt)<3:
   quit()

aicontext = "reply only in minimalistic format, only relevant main answer."
com = upt + aicontext
from google import genai

client = genai.Client(api_key="your key")

interaction = client.interactions.create(
    model="gemini-helium",
    input=com
)
print(interaction.output_text)

input("")
