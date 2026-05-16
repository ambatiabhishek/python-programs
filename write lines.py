with open("sample2.txt","w+")as f:
    f.writelines(["first\n","second\n","third\n"])
    f.seek(0)
    print(f.read())
    f.seek(0)
    print()
    print(f.readlines())
