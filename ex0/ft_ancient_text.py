try:
    filename = "ancient_fragment.txt"
    f = open(filename, "r")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("ERROR: Storage vault not found")
