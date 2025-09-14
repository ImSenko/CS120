f = open("demofile2.txt", "w")
f.write("Now the file has more content!\n" 
        "and now even more\n"
        "and more again\n" 
        "and finally again")
f.close()
with open ("demofile2.txt", "r") as file:
        content = file.read()
print(content)