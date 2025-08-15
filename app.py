from modelos.restaurante import Restaurante

restaurante_praca = Restaurante("Espeto.com", "Churrasco")
restaurante_praca.receber_avaliao("Arthur", 10)
restaurante_praca.receber_avaliao("Letícia", 8)
restaurante_praca.receber_avaliao("Emy", 2)


def main():
    Restaurante.listar_restaurantes()

if __name__ == "__main__":
    main()