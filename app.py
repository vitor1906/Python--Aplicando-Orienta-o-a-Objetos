from restaurante import Restaurante

restaurante_praca = Restaurante('Praça', 'Gourmet')

restaurante_praca.receber_avaliacao('Gui', 4)
restaurante_praca.receber_avaliacao('Emy', 4)


def main():
    Restaurante.listar_restaurantes()


if __name__ == '__main__':
    main()
 