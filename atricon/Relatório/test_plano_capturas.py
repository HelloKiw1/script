"""O plano deve consultar a seção real, sem transformar blobs em páginas HTTP."""
import unittest
from types import SimpleNamespace

from motor import montar_plano


class TestePlanoCapturas(unittest.TestCase):
    def test_blob_nao_ocupa_limite_antes_da_secao_rgf(self):
        raiz = 'https://camara.exemplo.gov.br'
        rgf = raiz + '/transparencia/relatorio-de-gestao-fiscal-rgf'
        blob = 'blob:' + raiz + '/83ff75e2-220c-409d-900c-39071f8b6847'
        criterio = {'criterio_id': '11.5', 'criterio': 'Divulga o RGF?', 'mensagens_evidencia': [
            {'tipo': 'Link do Validador', 'conteudo_texto': blob},
            {'tipo': 'Comentário do Validador', 'conteudo_texto': 'Documento: (' + blob + ').'},
        ]}
        links = [{'uri': url, 'from': SimpleNamespace(y0=100)}
                 for url in [raiz + '/', raiz + '/transparencia', blob, rgf]]
        pagina = SimpleNamespace(get_links=lambda: links)
        gerador = SimpleNamespace(delimitar_criterio=lambda *a: {1: (0, 800)})
        plano = montar_plano({'reprovados': [criterio]}, [pagina], gerador)['11.5']
        self.assertEqual(plano['urls'], [rgf, raiz + '/', raiz + '/transparencia'])
        self.assertNotIn(blob.removeprefix('blob:'), plano['urls'])

    def test_documentos_publicos_mantem_prioridade_e_deduplicacao(self):
        raiz = 'https://camara.exemplo.gov.br'
        pdf = raiz + '/documentos/rgf.pdf'
        pagina_criterio = raiz + '/transparencia/rgf'
        criterio = {'criterio_id': '11.5', 'criterio': 'Divulga o RGF?', 'mensagens_evidencia': [
            {'tipo': 'Link do Avaliador', 'conteudo_texto': raiz + '/'},
            {'tipo': 'Link do Avaliador', 'conteudo_texto': pagina_criterio},
            {'tipo': 'Link do Validador', 'conteudo_texto': pdf},
            {'tipo': 'Comentário do Validador', 'conteudo_texto': pdf},
        ]}
        gerador = SimpleNamespace(delimitar_criterio=lambda *a: {})
        plano = montar_plano({'reprovados': [criterio]}, [], gerador)['11.5']
        self.assertEqual(plano['urls'], [pagina_criterio, pdf, raiz + '/'])


if __name__ == '__main__':
    unittest.main()
