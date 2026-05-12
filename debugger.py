import os

files = os.listdir()

pythonSourceCodeFiles = [f for f in files if f[len(f) - 3:len(f)] == ".py"]
pythonSourceCodeFiles.remove("resizeImage.py")
pythonSourceCodeFiles.remove("debugger.py")

def highlight_yellow(text):
    return f" \033[30;43m{text}\033[0m"

def highlight_red(text):
    return f" \033[30;41m{text}\033[0m"


def inAtAllQuery(string, sourceCode):

    for line in sourceCode:
            if string in line:
                return True

    return False

def searchForString(string, sourceCode, name, view=False):


    anyHitsQuery = inAtAllQuery(string, sourceCode)

    print(highlight_yellow(f"{name}"))
    found_idx = -1
    if anyHitsQuery:
        print(f"search string: {string} was found in lines:")

    for line in sourceCode:
        if string in line:
            found_idx = sourceCode.index(line)
            print(highlight_yellow(f"line {found_idx + 1}"))
            sourceCode[found_idx] = sourceCode[found_idx][:len(sourceCode[found_idx])-1] + highlight_yellow("#FOUND HERE") + '\n'

    if view and anyHitsQuery:
        for line in sourceCode:
            print(line)




string = "on_select"

for f in pythonSourceCodeFiles:
    with open(f, "r") as sourceCode:
        searchForString(string, sourceCode.readlines(), f, 1)
        print(highlight_red("====================================================================================="))
