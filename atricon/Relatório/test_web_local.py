"""Testa a página local, sessão, envio e processamento sem acessar portais."""
import json
import tempfile
import threading
import sys
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from unittest.mock import patch

from web_local import Aplicacao, Servidor, principal


class TestePaginaLocal(unittest.TestCase):
    def setUp(self):
        self.app = Aplicacao()
        self.servidor = Servidor(('127.0.0.1', 0), self.app)
        def servir():
            try:
                self.servidor.serve_forever()
            finally:
                self.servidor.server_close()
        self.thread = threading.Thread(target=servir, daemon=True)
        self.thread.start()
        self.url = f'http://127.0.0.1:{self.servidor.server_port}'

    def tearDown(self):
        if self.app.thread:
            self.app.thread.join(timeout=5)
        self.servidor.shutdown()
        self.servidor.server_close()
        self.thread.join(timeout=5)

    def requisitar(self, caminho, corpo=None, headers=None, token=True):
        cabecalhos = {'X-Barco-Token': self.app.token} if token else {}
        cabecalhos.update(headers or {})
        if isinstance(corpo, dict):
            corpo = json.dumps(corpo).encode()
            cabecalhos['Content-Type'] = 'application/json'
        req = urllib.request.Request(self.url + caminho, data=corpo, headers=cabecalhos)
        return urllib.request.urlopen(req, timeout=5)

    def test_html_e_ativos_locais(self):
        with self.requisitar('/', token=False) as r:
            html = r.read().decode()
            self.assertIn(self.app.token, html)
            self.assertNotIn('__LOCAL_TOKEN__', html)
            self.assertIn('Gerar PDF e prompt', html)
        for caminho in ('/app.css', '/app.js', '/logo.png'):
            with self.requisitar(caminho, token=False) as r:
                self.assertEqual(r.status, 200)
        with self.requisitar('/api/ping', token=False) as r:
            self.assertEqual(json.load(r)['aplicacao'], 'barco-relatorio-local')

    def test_api_rejeita_outra_origem_e_sessao_invalida(self):
        for kwargs in ({'token': False}, {'headers': {'Origin': 'https://outro-site.test'}},
                       {'headers': {'Host': 'outro-site.test'}}):
            with self.subTest(kwargs=kwargs), self.assertRaises(urllib.error.HTTPError) as erro:
                self.requisitar('/api/config', **kwargs)
            self.assertEqual(erro.exception.code, 403)
        with self.assertRaises(urllib.error.HTTPError) as erro:
            self.requisitar('/api/resultado/qualquer-arquivo')
        self.assertEqual(erro.exception.code, 404)

    def test_envio_e_execucao_na_pagina(self):
        with tempfile.TemporaryDirectory() as diretorio:
            raiz = Path(diretorio)
            saida, entrada = raiz / 'saida', raiz / 'entrada'
            saida.mkdir()

            class ProcessoLocal:
                def __init__(self, opcoes, registrar, cancelar):
                    self.opcoes, self.registrar = opcoes, registrar

                def executar(self):
                    assert self.opcoes.arquivo.is_file()
                    self.registrar(50, 'Gerando PDF de teste')
                    pdf, prompt = saida / 'teste.pdf', saida / 'teste_PROMPT_CODEX.md'
                    pdf.write_bytes(b'%PDF-1.4 teste')
                    prompt.write_text('Prompt de teste.', encoding='utf-8')
                    return {'arquivo': str(pdf), 'prompt': str(prompt), 'origem': str(self.opcoes.arquivo),
                            'pacote': str(saida), 'paginas': 1, 'pendencias': [], 'revisao_importada': False}

            with patch('web_local.ENTRADA', entrada), patch('web_local.dependencias_ausentes', return_value=[]), \
                    patch('web_local.Processo', ProcessoLocal):
                with self.requisitar('/api/arquivo?tipo=pdf&nome=original.pdf', b'%PDF-1.4 original') as r:
                    envio = json.load(r)
                with self.requisitar('/api/iniciar', {'tipo': 'gerar', 'origem': 'pdf', 'pdf_id': envio['id'], 'destino': str(saida)}) as r:
                    self.assertEqual(r.status, 202)
                self.app.thread.join(timeout=5)
                with self.requisitar('/api/status') as r:
                    estado = json.load(r)
                self.assertEqual(estado['situacao'], 'concluido')
                self.assertTrue(any('Gerando PDF' in linha for linha in estado['logs']))
                self.assertFalse(self.app.envios)
                self.assertEqual({p.suffix for p in saida.iterdir()}, {'.pdf', '.md'})
                with self.requisitar('/api/resultado/pdf') as r:
                    self.assertEqual(r.headers['Content-Type'], 'application/pdf')
                    self.assertTrue(r.read().startswith(b'%PDF-'))
                with self.requisitar('/api/prompt') as r:
                    self.assertEqual(json.load(r)['texto'], 'Prompt de teste.')
                # Enviar novamente o mesmo original não acumula cópias PDF.
                self.app.guardar_original({'nome': 'original.pdf', 'conteudo': b'%PDF-1.4 original'})
                self.assertEqual(len(list(entrada.iterdir())), 1)

    def test_validacao_e_cancelamento(self):
        with patch('web_local.dependencias_ausentes', return_value=[]):
            with self.assertRaisesRegex(ValueError, 'Selecione o PDF'):
                self.app.iniciar({'tipo': 'gerar'})
        with self.assertRaisesRegex(ValueError, 'PDF válido'):
            self.app.enviar('pdf', 'arquivo.pdf', b'nao e pdf')
        self.app.estado.update(situacao='executando', tipo='gerar')
        self.app.pedir_cancelamento()
        self.assertTrue(self.app.cancelar.is_set())
        self.assertEqual(self.app.snapshot()['situacao'], 'cancelando')
        self.app.estado['situacao'] = 'cancelado'

    def test_erro_apos_baixar_pdf_mostra_causa_sem_culpar_cadastro(self):
        for percentual in (12, 59, 87):
            with self.subTest(percentual=percentual):
                app = Aplicacao()
                class ProcessoComFalha:
                    def __init__(self, opcoes, registrar, cancelar):
                        self.registrar = registrar

                    def executar(self):
                        self.registrar(percentual, 'Processando o PDF')
                        raise ValueError('Identificação de captura ausente ou repetida.')

                with patch('web_local.Processo', ProcessoComFalha):
                    app.executar('gerar', {'origem': 'orgao', 'orgao_indice': 0}, {})
                estado = app.snapshot()
                self.assertEqual(estado['situacao'], 'erro')
                self.assertIn('Identificação de captura ausente ou repetida.', estado['etapa'])
                self.assertNotIn('cadastro', estado['etapa'])

    def test_falha_no_acesso_ao_avalia_preserva_dados_de_autenticacao(self):
        app = Aplicacao()
        class ProcessoComFalha:
            def __init__(self, opcoes, registrar, cancelar):
                self.registrar = registrar

            def executar(self):
                self.registrar(6, 'Localizando a avaliação')
                raise ValueError('Detalhes privados de autenticação de teste')

        with patch('web_local.Processo', ProcessoComFalha):
            app.executar('gerar', {'origem': 'orgao', 'orgao_indice': 0}, {})
        estado = app.snapshot()
        self.assertEqual(estado['situacao'], 'erro')
        self.assertIn('acesso ao Avalia', estado['etapa'])
        self.assertNotIn('Detalhes privados', json.dumps(estado))

    def test_reabrir_reutiliza_pagina_local_existente(self):
        with patch('web_local.webbrowser.open') as abrir, \
                patch('web_local.Servidor.serve_forever', side_effect=AssertionError('Não deve iniciar outro servidor.')):
            self.assertEqual(principal(['--porta', str(self.servidor.server_port)]), 0)
            abrir.assert_called_once_with(self.url + '/')

    def test_reabrir_substitui_servidor_antigo_ocioso_na_mesma_porta(self):
        self.app.codigo = 'versao-anterior'
        self.app.estado.update(situacao='erro', percentual=59)
        with patch('web_local.webbrowser.open') as abrir, \
                patch('web_local.Servidor.serve_forever', autospec=True) as servir:
            self.assertEqual(principal(['--porta', str(self.servidor.server_port)]), 0)
            servir.assert_called_once()
            novo = servir.call_args.args[0]
            self.assertEqual(novo.server_port, self.servidor.server_port)
            self.assertIsNot(novo.app, self.app)
            self.assertNotEqual(novo.app.codigo, self.app.codigo)
            abrir.assert_called_once_with(self.url + '/')
        self.thread.join(timeout=5)
        self.assertFalse(self.thread.is_alive())

    def test_reabrir_nao_interrompe_servidor_antigo_com_execucao_ativa(self):
        self.app.codigo = 'versao-anterior'
        for situacao in ('executando', 'cancelando'):
            with self.subTest(situacao=situacao):
                self.app.estado.update(situacao=situacao, tipo='gerar')
                with patch('web_local.webbrowser.open') as abrir, \
                        patch.object(self.app, 'pedir_cancelamento', side_effect=AssertionError('Execução ativa deve continuar.')):
                    self.assertEqual(principal(['--porta', str(self.servidor.server_port)]), 0)
                    abrir.assert_called_once_with(self.url + '/')
                self.assertTrue(self.thread.is_alive())
                self.assertFalse(self.app.cancelar.is_set())
        self.app.estado['situacao'] = 'inativo'

    def test_entrada_padrao_abre_html_em_vez_de_tkinter(self):
        from relatorio import principal as entrada
        with patch.object(sys, 'argv', ['relatorio.py']), patch('web_local.principal', return_value=0) as pagina:
            self.assertEqual(entrada(), 0)
            pagina.assert_called_once_with([])


if __name__ == '__main__':
    unittest.main()
