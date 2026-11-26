"""A fonte é a última etapa do documento inteiro, sem misturar resultados anteriores."""
import unittest
from unittest.mock import patch

import ambiente  # disponibiliza os módulos compartilhados e as dependências locais
from pdf_atricon import parse_report_text


def documento(etapas, resultados, linha_extra=''):
    nomes = {'avaliacao': 'Avaliação', 'validacao': 'Validação', 'revisao': 'Revisão'}
    cabecalho = '''RELATÓRIO DE AVALIAÇÃO DA TRANSPARÊNCIA PÚBLICA
2026
Questionário: 42
Status: Validado
Entidade Avaliada: Câmara Municipal de Teste (TO)
RESUMO
Dimensão        Itens    ''' + '       '.join(nomes[e] for e in etapas) + '''
Informações      1       ''' + '       '.join('0 / 1 (0,0%)' for _ in etapas) + '\nInformações\n'
    corpo = '''1.1 Divulga as informações?
Item de Verificação                ''' + '       '.join(nomes[e] for e in etapas) + '''
Disponibilidade                    ''' + '       '.join(resultados) + '\nEvidências do Critério\n' + linha_extra
    return parse_report_text([cabecalho, corpo])


class TesteUltimaEtapa(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import gerar_pdfs_barco
        cls.gerador = gerar_pdfs_barco
        cls.classificacoes = {'1.1': {'categoria': 'Obrigatórios', 'enunciado': '1.1 Divulga as informações?', 'pagina_cartilha': 1}}

    def preparar(self, dados):
        with patch.object(self.gerador, 'extrair_documento', return_value=dados):
            return self.gerador.preparar_documento(ambiente.PASTA / 'teste.pdf', self.classificacoes)

    def test_sem_revisao_usa_somente_validacao(self):
        for avaliacao, validacao, falha in [('Atende', 'Não atende', True), ('Não atende', 'Atende', False)]:
            with self.subTest(avaliacao=avaliacao, validacao=validacao):
                dados = self.preparar(documento(['avaliacao', 'validacao'], [avaliacao, validacao]))
                self.assertEqual(dados['etapa_resultado'], 'validacao')
                self.assertTrue(dados['sem_revisao'])
                self.assertEqual(bool(dados['reprovados']), falha)
                if falha:
                    self.assertEqual(dados['reprovados'][0]['falhas'], ['Disponibilidade'])

    def test_revisao_existente_prevalece_sobre_validacao(self):
        for validacao, revisao, falha in [('Não atende', 'Atende', False), ('Atende', 'Não atende', True)]:
            with self.subTest(validacao=validacao, revisao=revisao):
                dados = self.preparar(documento(['avaliacao', 'validacao', 'revisao'], ['Atende', validacao, revisao]))
                self.assertEqual(dados['etapa_resultado'], 'revisao')
                self.assertFalse(dados['sem_revisao'])
                self.assertEqual(bool(dados['reprovados']), falha)

    def test_somente_avaliacao_tambem_gera_criterios(self):
        dados = self.preparar(documento(['avaliacao'], ['Não atende']))
        self.assertEqual(dados['etapa_resultado'], 'avaliacao')
        self.assertTrue(dados['sem_revisao'])
        self.assertEqual([c['criterio_id'] for c in dados['reprovados']], ['1.1'])

    def test_lacuna_na_etapa_final_nao_aproveita_resultado_antigo(self):
        dados = documento(['avaliacao', 'validacao', 'revisao'], ['Atende', 'Não atende', 'Não avaliado'])
        self.assertEqual(dados['etapa_resultado'], 'revisao')
        self.assertTrue(dados['avisos_pdf'])
        with self.assertRaises(ValueError):
            self.preparar(dados)


if __name__ == '__main__':
    unittest.main()
