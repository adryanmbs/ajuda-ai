import { useState } from 'react';
import { Link, Navigate, useNavigate, useSearchParams } from 'react-router-dom';
import { api } from '../api.js';
import { useAuth } from '../auth.jsx';
import { useTitulo } from '../hooks.js';
import { Aviso } from '../components/ui.jsx';

// Só aceita voltar para caminhos internos.
export const destinoSeguro = (volta) => (volta?.startsWith('/') && !volta.startsWith('//') ? volta : null);
export const inicioDo = (usuario) => (usuario.tipo === 'INSTITUICAO' ? '/painel' : '/');

// Ignora o "volta" que leva a uma página do outro tipo de conta (ex.: voluntário voltando ao Painel).
const SO_INSTITUICAO = /^\/(painel|demandas\/nova|demandas\/[^/]+\/(editar|inscritos))(\/|$|\?)/;
const SO_VOLUNTARIO = /^\/minhas-inscricoes(\/|$|\?)/;
export function destinoApos(usuario, volta) {
  if (!volta) return inicioDo(usuario);
  const proibida = usuario.tipo === 'INSTITUICAO' ? SO_VOLUNTARIO : SO_INSTITUICAO;
  return proibida.test(volta) ? inicioDo(usuario) : volta;
}

// Olho aberto: a senha está escondida e o clique mostra. Riscado: a senha está à mostra e o clique esconde.
function Olho({ aberto }) {
  return (
    <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none"
      stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z" />
      <circle cx="12" cy="12" r="3" />
      {!aberto && <path d="M4 4l16 16" />}
    </svg>
  );
}

export default function Entrar() {
  useTitulo('Entrar');
  const { usuario, entrar } = useAuth();
  const navegar = useNavigate();
  const [params] = useSearchParams();
  const volta = destinoSeguro(params.get('volta'));
  const [dados, setDados] = useState({ email: '', senha: '' });
  const [verSenha, setVerSenha] = useState(false);
  const [erro, setErro] = useState(null);
  const [enviando, setEnviando] = useState(false);

  if (usuario) return <Navigate to={destinoApos(usuario, volta)} replace />;

  const mudar = (e) => setDados((d) => ({ ...d, [e.target.name]: e.target.value }));

  async function enviar(e) {
    e.preventDefault();
    setEnviando(true);
    setErro(null);
    try {
      const resposta = await api('/auth/login', { metodo: 'POST', corpo: dados });
      entrar(resposta);
      navegar(destinoApos(resposta.usuario, volta), { replace: true });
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

          <div className="campo">
            <div className="acesso__rotulo">
              <label htmlFor="senha">Senha</label>
              <Link to="/esqueci-senha">Esqueci minha senha</Link>
            </div>
            <div className="acesso__senha">
              <input id="senha" name="senha" type={verSenha ? 'text' : 'password'} autoComplete="current-password"
                required value={dados.senha} onChange={mudar} />
              <button type="button" className="acesso__ver" aria-pressed={verSenha} aria-controls="senha"
                aria-label={verSenha ? 'Ocultar senha' : 'Mostrar senha'} onClick={() => setVerSenha((v) => !v)}>
                <Olho aberto={!verSenha} />
              </button>
            </div>
          </div>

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
