import os, json

def read_file_dict(filename: str):
    if os.path.exists(filename):
        with open(filename, 'r+') as f:
            return json.loads(f.read())
    else:
        raise Exception()

def read_file(filename: str):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return f.read()
    else:
        raise Exception

PFREQ_OUT = os.path.join(os.getcwd(), "out_freq.txt")
PFREQ_IN = os.path.join(os.getcwd(), "crypto_cryptoconundrum", "frequencies.txt")
PATH = os.path.join(os.getcwd(), "crypto_cryptoconundrum", "output.txt")

FREQ_OUT = read_file_dict(PFREQ_OUT)
FREQ_IN = read_file_dict(PFREQ_IN)
OUTPUT = read_file(PATH)

FLAG = ""

for elem in OUTPUT.split("\n"):
    
    freq = FREQ_OUT.get(elem)

    for key, value in FREQ_IN.items():

        if freq == value:
            FLAG += key + "\n"
    else:
        FLAG += elem

print(FLAG)