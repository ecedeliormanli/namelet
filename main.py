def main():
    name = 'ece'
    print(f"first ai learning project from {name}")

    temiz = []
    with open("isimler.txt", encoding="utf-8") as f:
        for i in f:
            temiz.append(i.strip())
        print(len(temiz))
        print(temiz[:10])    


if __name__ == "__main__":
    main()
