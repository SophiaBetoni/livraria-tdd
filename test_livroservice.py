from livro_service import filtrar_livros, Livro, FiltroLivro

def test_filtrar_por_autor_e_preco():
    livros = [
        Livro("Livro A", "Autor 1", "Romance", 50.0, True),
        Livro("Livro B", "Autor 2", "Terror", 30.0, True),
        Livro("Livro C", "Autor 1", "Romance", 70.0, False),
    ]

    filtro = FiltroLivro(autor="Autor 1", preco_maximo=60.0)

    resultado = filtrar_livros(livros, filtro)

    assert len(resultado) == 1
    assert resultado[0].titulo == "Livro A"