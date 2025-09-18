import pytest
from io import StringIO
import sys
from books import Biblioteca


class TestBiblioteca:
    """Testes para a classe Biblioteca"""

    def test_init_biblioteca_vazia(self):
        """Testa inicialização de biblioteca vazia"""
        biblioteca = Biblioteca()
        assert biblioteca.catalogo_biblioteca == []

    def test_init_biblioteca_com_catalogo(self):
        """Testa inicialização de biblioteca com catálogo"""
        catalogo_inicial = [
            {"titulo": "Teste", "autor": "Autor Teste", "ano": 2023}
        ]
        biblioteca = Biblioteca(catalogo_inicial)
        assert biblioteca.catalogo_biblioteca == catalogo_inicial

    def test_adicionar_catalogo(self):
        """Testa adição de catálogo à biblioteca"""
        biblioteca = Biblioteca()
        catalogo = [
            {"titulo": "1984", "autor": "George Orwell", "ano": 1949},
            {"titulo": "Brave New World", "autor": "Aldous Huxley", "ano": 1932}
        ]
        biblioteca.adicionar_catalogo(catalogo)
        assert len(biblioteca.catalogo_biblioteca) == 2
        assert biblioteca.catalogo_biblioteca[0]["titulo"] == "1984"
        assert biblioteca.catalogo_biblioteca[1]["titulo"] == "Brave New World"

    def test_adicionar_catalogo_a_biblioteca_existente(self):
        """Testa adição de catálogo a uma biblioteca que já possui livros"""
        catalogo_inicial = [{"titulo": "Livro Inicial", "autor": "Autor", "ano": 2020}]
        biblioteca = Biblioteca(catalogo_inicial)
        
        novo_catalogo = [{"titulo": "Novo Livro", "autor": "Novo Autor", "ano": 2021}]
        biblioteca.adicionar_catalogo(novo_catalogo)
        
        assert len(biblioteca.catalogo_biblioteca) == 2
        assert biblioteca.catalogo_biblioteca[0]["titulo"] == "Livro Inicial"
        assert biblioteca.catalogo_biblioteca[1]["titulo"] == "Novo Livro"

    def test_adicionar_livro(self):
        """Testa adição de livro individual"""
        biblioteca = Biblioteca()
        
        # Captura a saída do print
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis", 1899)
        
        # Restaura stdout
        sys.stdout = sys.__stdout__
        
        # Verifica se o livro foi adicionado
        assert len(biblioteca.catalogo_biblioteca) == 1
        livro = biblioteca.catalogo_biblioteca[0]
        assert livro["titulo"] == "Dom Casmurro"
        assert livro["autor"] == "Machado de Assis"
        assert livro["ano"] == 1899
        
        # Verifica a mensagem de sucesso
        output = captured_output.getvalue()
        assert "Livro 'Dom Casmurro' adicionado com sucesso!" in output

    def test_listar_livros_biblioteca_vazia(self):
        """Testa listagem de livros quando biblioteca está vazia"""
        biblioteca = Biblioteca()
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.listar_livros()
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "A biblioteca está vazia." in output

    def test_listar_livros_com_livros(self):
        """Testa listagem de livros quando biblioteca tem livros"""
        catalogo = [
            {"titulo": "O Cortiço", "autor": "Aluísio Azevedo", "ano": 1890},
            {"titulo": "O Guarani", "autor": "José de Alencar", "ano": 1857}
        ]
        biblioteca = Biblioteca(catalogo)
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.listar_livros()
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "--- Catálogo da Biblioteca ---" in output
        assert "Título: O Cortiço | Autor: Aluísio Azevedo | Ano: 1890" in output
        assert "Título: O Guarani | Autor: José de Alencar | Ano: 1857" in output

    def test_buscar_livro_por_titulo_encontrado(self):
        """Testa busca por título quando livro existe"""
        catalogo = [
            {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899},
            {"titulo": "O Cortiço", "autor": "Aluísio Azevedo", "ano": 1890}
        ]
        biblioteca = Biblioteca(catalogo)
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.buscar_livro_por_titulo("Dom")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "--- Livros encontrados com o título 'Dom' ---" in output
        assert "Título: Dom Casmurro | Autor: Machado de Assis | Ano: 1899" in output
        assert "---------------------------------------------" in output

    def test_buscar_livro_por_titulo_case_insensitive(self):
        """Testa busca por título com case insensitive"""
        catalogo = [
            {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899}
        ]
        biblioteca = Biblioteca(catalogo)
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.buscar_livro_por_titulo("dom")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "--- Livros encontrados com o título 'dom' ---" in output
        assert "Título: Dom Casmurro | Autor: Machado de Assis | Ano: 1899" in output

    def test_buscar_livro_por_titulo_nao_encontrado(self):
        """Testa busca por título quando livro não existe"""
        catalogo = [
            {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899}
        ]
        biblioteca = Biblioteca(catalogo)
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.buscar_livro_por_titulo("Inexistente")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Nenhum livro encontrado com o título 'Inexistente'." in output

    def test_buscar_livro_multiplos_resultados(self):
        """Testa busca por título que retorna múltiplos resultados"""
        catalogo = [
            {"titulo": "O Cortiço", "autor": "Aluísio Azevedo", "ano": 1890},
            {"titulo": "O Guarani", "autor": "José de Alencar", "ano": 1857},
            {"titulo": "O Ateneu", "autor": "Raul Pompéia", "ano": 1888}
        ]
        biblioteca = Biblioteca(catalogo)
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.buscar_livro_por_titulo("O")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "--- Livros encontrados com o título 'O' ---" in output
        assert "Título: O Cortiço | Autor: Aluísio Azevedo | Ano: 1890" in output
        assert "Título: O Guarani | Autor: José de Alencar | Ano: 1857" in output
        assert "Título: O Ateneu | Autor: Raul Pompéia | Ano: 1888" in output

    def test_fluxo_completo_biblioteca(self):
        """Testa um fluxo completo de uso da biblioteca"""
        # Cria biblioteca vazia
        biblioteca = Biblioteca()
        assert len(biblioteca.catalogo_biblioteca) == 0
        
        # Adiciona catálogo inicial
        catalogo_inicial = [
            {"titulo": "1984", "autor": "George Orwell", "ano": 1949}
        ]
        biblioteca.adicionar_catalogo(catalogo_inicial)
        assert len(biblioteca.catalogo_biblioteca) == 1
        
        # Adiciona livro individual
        captured_output = StringIO()
        sys.stdout = captured_output
        
        biblioteca.adicionar_livro("Animal Farm", "George Orwell", 1945)
        
        sys.stdout = sys.__stdout__
        
        assert len(biblioteca.catalogo_biblioteca) == 2
        output = captured_output.getvalue()
        assert "Livro 'Animal Farm' adicionado com sucesso!" in output
        
        # Verifica se ambos os livros estão na biblioteca
        titulos = [livro["titulo"] for livro in biblioteca.catalogo_biblioteca]
        assert "1984" in titulos
        assert "Animal Farm" in titulos


if __name__ == "__main__":
    pytest.main([__file__])