"""Integração real com Chromium em um portal local controlado, sem IA paga."""
from __future__ import annotations

import os
import tempfile
import threading
from time import monotonic
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from ambiente import ler_json
from capturador import Capturador, aguardar_componentes, url_publica
from motor import Opcoes, validar_capturas


@unittest.skipUnless(os.environ.get('BARCO_TESTAR_NAVEGADOR') == '1', 'Defina BARCO_TESTAR_NAVEGADOR=1 para o teste local de navegador.')
class TesteNavegador(unittest.TestCase):
    """Verifica carregamento, modal, download, documento e filtro efetivamente capturados."""

    def test_reaproveita_duas_urls_sem_repetir_ids_no_mesmo_criterio(self):
        urls = ['https://portal.test/licitacoes', 'https://outro.test/licitacoes']
        criterios = [{'criterio_id': numero} for numero in ('8.2', '8.3')]
        with tempfile.TemporaryDirectory() as diretorio:
            pasta = Path(diretorio)
            capturador = Capturador(pasta, Opcoes(), lambda *a: None, lambda: None)
            originais = []
            for indice, url in enumerate(urls):
                arquivo = pasta / f'captura-{indice}.png'
                arquivo.write_bytes(b'imagem de teste')
                item = {'id': f'8.1-atual-{indice}', 'url': url, 'arquivo': arquivo.name,
                        'capturado_em_iso': '2026-11-16T12:00:00-03:00'}
                originais.append(dict(item))
                capturador.cache[url] = [item]
            itens, pendencias = capturador.executar(
                {c['criterio_id']: {'urls': urls} for c in criterios}, criterios)
            validar_capturas(pasta, itens, criterios)
            self.assertFalse(pendencias)
            self.assertEqual(len({item['id'] for grupo in itens.values() for item in grupo}), 4)
            for criterio in criterios:
                for item, original in zip(itens[criterio['criterio_id']], originais):
                    self.assertEqual({k: v for k, v in item.items() if k != 'id'},
                                     {k: v for k, v in original.items() if k != 'id'})
            self.assertEqual([capturador.cache[url][0] for url in urls], originais)

    def test_espera_conteudo_atrasado_antes_de_tirar_a_foto(self):
        from playwright.sync_api import sync_playwright
        html = '''<html><body><span id="estado">Buscando documentos...</span><script>
          setTimeout(() => document.getElementById('estado').textContent = '2 documentos encontrados', 1500);
          </script></body></html>'''
        with sync_playwright() as pw, tempfile.TemporaryDirectory() as diretorio:
            browser = pw.chromium.launch()
            try:
                page = browser.new_page()
                page.route('https://portal.test/**', lambda route: route.fulfill(body=html, content_type='text/html'))
                page.goto('https://portal.test/diarias')
                capturador = Capturador(Path(diretorio), Opcoes(espera=5), lambda *a: None, lambda: None)
                inicio = monotonic()
                item = capturador.registrar_tela(page, '7.2', 'Página atual do portal')
                self.assertGreaterEqual(monotonic()-inicio, 1.4)
                self.assertIsNotNone(item)
                self.assertIn('2 documentos encontrados', ler_json(Path(diretorio)/item['texto_arquivo'])['texto'])
                self.assertFalse(capturador.solicitacoes_captura)
            finally:
                browser.close()

    def test_item_que_nao_carrega_pede_foto_manual_sem_salvar_print(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw, tempfile.TemporaryDirectory() as diretorio:
            browser = pw.chromium.launch()
            try:
                page = browser.new_page()
                page.route('https://portal.test/**', lambda route: route.fulfill(body='<span>Buscando documentos...</span>', content_type='text/html'))
                page.goto('https://portal.test/diarias')
                capturador = Capturador(Path(diretorio), Opcoes(espera=1), lambda *a: None, lambda: None)
                inicio = monotonic()
                self.assertIsNone(capturador.registrar_tela(page, '7.2', 'Página atual do portal'))
                self.assertLess(monotonic()-inicio, 2.5)
                self.assertFalse(list(Path(diretorio).rglob('*.png')))
                self.assertFalse(capturador.itens)
                pedido = capturador.solicitacoes_captura[0]
                self.assertEqual((pedido['criterio_id'], pedido['url']), ('7.2', 'https://portal.test/diarias'))
                self.assertIn('envie uma foto junto com o prompt', capturador.pendencias[0])
            finally:
                browser.close()

    def test_rede_continua_nao_impede_foto_de_conteudo_pronto(self):
        from playwright.sync_api import sync_playwright
        html = '<h1>Dados carregados</h1><div role="progressbar" aria-valuenow="80">Índice: 80%</div><script>setInterval(() => fetch("/ping"), 200)</script>'
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            try:
                page = browser.new_page()
                page.route('https://portal.test/**', lambda route: route.fulfill(body=html if route.request.url.endswith('/diarias') else 'ok', content_type='text/html'))
                page.goto('https://portal.test/diarias')
                consulta = aguardar_componentes(page, 3)
                self.assertTrue(consulta['carregamento_concluido'])
                self.assertFalse(consulta['avisos'])
                self.assertTrue(consulta['avisos_rede'])
            finally:
                browser.close()

    def test_capturas_e_documentos(self) -> None:
        """Abre um portal de teste e inspeciona os arquivos reais produzidos pelo motor."""
        import pymupdf
        with pymupdf.open() as pdf:
            pdf.new_page().insert_text((50, 80), 'DECLARACAO DE INEXISTENCIA - exercicio 2026')
            pdf.new_page().insert_text((50, 80), 'Responsavel do orgao - 01/07/2026')
            conteudo_pdf = pdf.tobytes()
        html = '''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Portal de teste</title>
          <style>body{font-family:Arial;padding:32px}table{margin:24px;border-collapse:collapse}td{padding:20px}dialog{width:70%;height:70%}</style>
          <h1>Portal da transparência - Plano de Contratações Anual</h1>
          <label for="ano">Ano</label><select id="ano" aria-label="Ano"><option>2026</option><option>2025</option></select>
          <button onclick="document.querySelector('#resultado').textContent='Consulta aplicada: '+document.querySelector('#ano').value">Filtrar</button>
          <p id="resultado">Consulta inicial</p><table><tr><td>Declaração PCA 2026</td><td>
          <button onclick="document.querySelector('dialog').showModal();document.querySelector('iframe').src='/documento.pdf'">Visualizar</button>
          <a href="/documento.pdf" download>Baixar</a></td></tr></table>
          <dialog><button onclick="document.querySelector('dialog').close()">Fechar</button><h2>Documento aberto</h2><iframe style="width:100%;height:80%"></iframe></dialog></html>'''

        class Servidor(BaseHTTPRequestHandler):
            """Fornece apenas HTML e o PDF de teste, com GET público local."""

            def do_GET(self) -> None:
                """Responde à consulta sem modificar qualquer serviço externo."""
                dados = conteudo_pdf if self.path.startswith('/documento.pdf') else html.encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'application/pdf' if self.path.startswith('/documento.pdf') else 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(dados)))
                self.end_headers()
                self.wfile.write(dados)

            def log_message(self, *args: object) -> None:
                """Mantém o teste silencioso, sem registros de acesso desnecessários."""

        servidor = ThreadingHTTPServer(('127.0.0.1', 0), Servidor)
        thread = threading.Thread(target=servidor.serve_forever, daemon=True)
        thread.start()
        endereco = f'http://127.0.0.1:{servidor.server_port}'
        try:
            with tempfile.TemporaryDirectory() as diretorio, patch('capturador.url_publica', side_effect=lambda u: u.startswith(endereco) or url_publica(u)):
                pasta = Path(diretorio)
                capturador = Capturador(pasta, Opcoes(espera=5), lambda *a: None, lambda: None)
                itens, pendencias = capturador.executar({'8.6': {'urls': [endereco], 'acoes': []}}, [
                    {'criterio_id': '8.6', 'criterio': '8.6 Divulga o Plano de Contratações Anual?', 'falhas': ['Série Histórica']}])
                self.assertFalse(pendencias, pendencias)
                self.assertGreaterEqual(len(itens['8.6']), 6)
                self.assertEqual(len([i for i in itens['8.6'] if 'documento_arquivo' in i]), 2)
                self.assertTrue(any('2025' in i['titulo'] for i in itens['8.6']))
                textos = [ler_json(pasta / i['texto_arquivo']) for i in itens['8.6']]
                self.assertTrue(any('Consulta aplicada: 2025' in t.get('texto', '') for t in textos))
                self.assertTrue(any('DECLARACAO DE INEXISTENCIA' in ' '.join(t.get('textos', [])) for t in textos))
                self.assertTrue(all((pasta / i['arquivo']).is_file() and i['capturado_em_iso'] for i in itens['8.6']))
        finally:
            servidor.shutdown()
            servidor.server_close()


if __name__ == '__main__':
    unittest.main()
