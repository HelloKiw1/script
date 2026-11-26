"""Reprovações por etapa e sua representação nas tabelas e no gráfico do PDF."""
import io
import unittest

import ambiente


class TesteVerificacaoVisual(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import gerar_pdfs_barco
        cls.g = gerar_pdfs_barco
        cls.estilos = cls.g.criar_estilos()

    def test_grafico_separa_disponibilidade_e_falhas_especificas_sem_misturar_etapas(self):
        criterios = [
            {'validacoes_resultado': [
                {'item': 'Disponibilidade', 'status': 'Não atende'},
                {'item': 'Atualidade', 'status': 'Não atende'},
                {'item': 'Série Histórica', 'status': 'Não atende'}]},
            {'validacoes_resultado': [
                {'item': 'Disponibilidade', 'status': 'Atende'},
                {'item': 'Atualidade', 'status': 'Não atende'},
                {'item': 'Série Histórica', 'status': 'Não atende'}]},
            {'validacoes_avaliacao': [{'item': 'Disponibilidade', 'status': 'Não atende'}],
             'validacoes_resultado': [
                {'item': 'Disponibilidade', 'status': 'Atende'},
                {'item': 'Atualidade', 'status': 'Não se aplica'},
                {'item': 'Gravação de Relatórios', 'status': 'Não atende'}]},
        ]
        linhas = {r['item']: r for r in self.g.resumir_itens_verificacao(criterios)}
        self.assertEqual(linhas['Disponibilidade'], {'item': 'Disponibilidade', 'total': 1,
                         'por_disponibilidade': 1, 'especificos': 0, 'avaliados': 3})
        for item in ('Atualidade', 'Série Histórica'):
            self.assertEqual(linhas[item]['total'], 2)
            self.assertEqual(linhas[item]['por_disponibilidade'], 1)
            self.assertEqual(linhas[item]['especificos'], 1)
            self.assertEqual(linhas[item]['avaliados'], 2)
        self.assertEqual(linhas['Gravação de Relatórios']['avaliados'], 1)
        self.assertEqual(linhas['Gravação de Relatórios']['especificos'], 1)

    def test_tabela_preserva_tres_etapas_e_pinta_somente_as_celulas_nao_atende(self):
        import pymupdf
        from reportlab.pdfgen.canvas import Canvas
        criterio = {'criterio_id': '3.3'}
        for etapa, resultados in [('avaliacao', ['Não atende', 'Atende']),
                                  ('validacao', ['Atende', 'Não atende']),
                                  ('revisao', ['Atende', 'Não atende'])]:
            criterio[f'validacoes_{etapa}'] = [dict(item=item, status=status)
                for item, status in zip(['Disponibilidade', 'Atualidade'], resultados)]
        tabela = self.g.montar_tabela_verificacao(criterio, self.estilos, 500)
        _, altura = tabela.wrap(500, 800)
        buffer = io.BytesIO()
        tela = Canvas(buffer, pagesize=(600, 400))
        tabela.drawOn(tela, 50, 300-altura)
        tela.save()
        with pymupdf.open(stream=buffer.getvalue(), filetype='pdf') as pdf:
            texto = pdf[0].get_text()
            for nome in ('Item de Verificação', 'Avaliação', 'Validação', 'Revisão'):
                self.assertIn(nome, texto)
            self.assertEqual(texto.count('Não atende'), 3)
            for linha in (1, 2):
                y = 100+sum(tabela._rowHeights[:linha])+3
                for coluna in (1, 2, 3):
                    x = 50+sum(tabela._colWidths[:coluna])+3
                    mapa = pdf[0].get_pixmap(clip=pymupdf.Rect(x, y, x+1, y+1), alpha=False)
                    cor = tuple(mapa.samples[:3])
                    falhou = (linha, coluna) in {(1, 1), (2, 2), (2, 3)}
                    esperada = (254, 226, 226) if falhou else (255, 255, 255)
                    self.assertTrue(all(abs(a-b) <= 1 for a,b in zip(cor, esperada)), (linha, coluna, cor))

    def test_tabela_nao_inventa_revisao_quando_so_existe_validacao(self):
        criterio = {'criterio_id': '1.1', 'validacoes_avaliacao': [{'item': 'Disponibilidade', 'status': 'Atende'}],
                    'validacoes_validacao': [{'item': 'Disponibilidade', 'status': 'Não atende'}], 'validacoes_revisao': []}
        tabela = self.g.montar_tabela_verificacao(criterio, self.estilos, 500)
        self.assertEqual([p.getPlainText() for p in tabela._cellvalues[0]], ['Item de Verificação', 'Avaliação', 'Validação'])


if __name__ == '__main__':
    unittest.main()
