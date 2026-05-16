with open("abc.txt","w+") as f:
    f.write("python programming")
    f.seek(0)
    print(f.read())
    f.seek(5)
    print(f.read())
    print(f.tell())
