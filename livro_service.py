from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Livro:
    titulo: str
    autor: str
    genero: str
    preco: float
    disponivel: bool

@dataclass
class FiltroLivro:
    autor: Optional[str] = None
    genero: Optional[str] = None
    preco_maximo: Optional[float] = None
    disponivel: Optional[bool] = None


def filtrar_livros(livros: List[Livro], filtro: FiltroLivro) -> List[Livro]:
    resultado = []

    for livro in livros:
        if filtro.autor and livro.autor != filtro.autor:
            continue
        if filtro.genero and livro.genero != filtro.genero:
            continue
        if filtro.preco_maximo is not None and livro.preco > filtro.preco_maximo:
            continue
        if filtro.disponivel is not None and livro.disponivel != filtro.disponivel:
            continue

        resultado.append(livro)

    return resultado