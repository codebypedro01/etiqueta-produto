from models.etiqueta_produto import Produto

def main():

    p1 = Produto("iPhone 17 Pro Max", 25_000.85)
    p2 = Produto("Notebook Gamer", 8_000)

    p1.etiqueta()
    p2.etiqueta()

if __name__ == "__main__":
    main()