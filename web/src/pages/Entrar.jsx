import { useState } from 'react';
import { Link, Navigate, useNavigate, useSearchParams } from 'react-router-dom';
import { api } from '../api.js';
import { useAuth } from '../auth.jsx';
import { useTitulo } from '../hooks.js';
import { Aviso, CampoSenha } from '../components/ui.jsx';

// Só aceita voltar para caminhos internos.
export const destinoSeguro = (volta) => (volta?.startsWith('/') && !volta.startsWith('//') ? volta : null);
export const inicioDo = (usuario) => (usuario.tipo === 'INSTITUICAO' ? '/painel' : '/');

export default function Entrar() {
  useTitulo('Entrar');
  const { usuario, entrar } = useAuth();
  const navegar = useNavigate();
  const [params] = useSearchParams();
  const volta = destinoSeguro(params.get('volta'));
  const [dados, setDados] = useState({ email: '', senha: '' });
  const [erro, setErro] = useState(null);
  const [enviando, setEnviando] = useState(false);

  if (usuario) return <Navigate to={volta || inicioDo(usuario)} replace />;

  const mudar = (e) => setDados((d) => ({ ...d, [e.target.name]: e.target.value }));

  async function enviar(e) {
    e.preventDefault();
    setEnviando(true);
    setErro(null);
    try {
      const resposta = await api('/auth/login', { metodo: 'POST', corpo: dados });
      entrar(resposta);
      navegar(volta || inicioDo(resposta.usuario), { replace: true });
    } catch (e) {
      setErro(e.message);
      setEnviando(false);
    }
  }

  const cadastro = `/cadastro${volta ? `?volta=${encodeURIComponent(volta)}` : ''}`;

  return (
    <section className="acesso">
      <div className="acesso__form">
        <h1>Entrar</h1>

        <form onSubmit={enviar} className="acesso__campos">
          <Aviso>{erro}</Aviso>

          <div className="campo">
            <label htmlFor="email">E-mail</label>
            <input id="email" name="email" type="email" autoComplete="email" inputMode="email" required
              value={dados.email} onChange={mudar} />
          </div>

          <CampoSenha name="senha" autoComplete="current-password" required value={dados.senha} onChange={mudar}
            aoLado={<Link to="/esqueci-senha">Esqueci minha senha</Link>} />

          <button className="botao botao--grande acesso__entrar" disabled={enviando}>
            {enviando ? 'Entrando…' : 'Entrar'}
          </button>
        </form>

        <p className="acesso__criar">
          Ainda não tem conta? <Link to={cadastro}>Criar conta</Link>
        </p>
      </div>
    </section>
  );
}
