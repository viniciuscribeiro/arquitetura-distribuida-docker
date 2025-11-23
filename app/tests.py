import unittest
from app import app

class TestSistema(unittest.TestCase):

    def setUp(self):
        # Configura o modo de teste
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.app = app.test_client()

    def test_1_home_page(self):
        """Teste 1: Verifica se a página de login carrega (Código 200)"""
        response = self.app.get('/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        print("\n[OK] Página de Login carregada com sucesso.")

    def test_2_login_sucesso(self):
        """Teste 2: Tenta logar com admin/admin e verifica se entra"""
        response = self.app.post('/', data=dict(
            username='admin',
            password='admin'
        ), follow_redirects=True)
        # Se logar, deve aparecer o texto "Olá, Administrador"
        self.assertIn(b'Administrador', response.data)
        print("[OK] Login com credenciais corretas funcionou.")

    def test_3_login_falha(self):
        """Teste 3: Tenta logar com senha errada"""
        response = self.app.post('/', data=dict(
            username='admin',
            password='senha_errada'
        ), follow_redirects=True)
        # Deve continuar na tela de login e mostrar erro (ou não mostrar o perfil)
        self.assertNotIn(b'Ola, Administrador', response.data)
        print("[OK] Bloqueio de senha errada funcionou.")

if __name__ == '__main__':
    print("--- INICIANDO TESTES AUTOMATIZADOS ---\n")
    unittest.main()