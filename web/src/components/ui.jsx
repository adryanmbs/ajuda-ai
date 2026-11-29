import { useState } from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../auth.jsx';

export function Campo({ rotulo, dica, multilinha, id, ...props }) {
  const idCampo = id || props.name;
  const Tag = multilinha ? 'textarea' : 'input';
  return (
    <div className="campo">
      <label htmlFor={idCampo}>
        {rotulo}
        {props.required && <Obrigatorio />}
      </label>
      <Tag id={idCampo} aria-describedby={dica ? `${idCampo}-dica` : undefined} {...props} />
      {dica && <p className="campo__dica" id={`${idCampo}-dica`}>{dica}</p>}
    </div>
  );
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

// Campo de senha com botão para mostrar/ocultar. `aoLado` fica à direita do rótulo (ex.: "Esqueci minha senha");
// `asterisco` marca o campo como obrigatório no visual, como o Campo faz.
export function CampoSenha({ rotulo = 'Senha', dica, aoLado, asterisco, id, ...props }) {
  const [ver, setVer] = useState(false);
  const idCampo = id || props.name;
  return (
    <div className="campo">
      <div className="campo__rotulo">
        <label htmlFor={idCampo}>
          {rotulo}
          {asterisco && <Obrigatorio />}
        </label>
        {aoLado}
      </div>
      <div className="senha">
        <input id={idCampo} type={ver ? 'text' : 'password'} aria-describedby={dica ? `${idCampo}-dica` : undefined} {...props} />
        <button type="button" className="senha__ver" aria-pressed={ver} aria-controls={idCampo}
          aria-label={ver ? 'Ocultar senha' : 'Mostrar senha'} onClick={() => setVer((v) => !v)}>
          <Olho aberto={!ver} />
        </button>
      </div>
      {dica && <p className="campo__dica" id={`${idCampo}-dica`}>{dica}</p>}
    </div>
  );
}

// O asterisco é só visual: o atributo required já avisa leitores de tela.
export function Obrigatorio() {
  return <span className="obrigatorio" aria-hidden="true"> *</span>;
}

export function NotaObrigatorios() {
  return (
    <p className="nota-obrigatorios">
      Campos com <span className="obrigatorio" aria-hidden="true">*</span>
      <span className="sr-only">asterisco</span> são obrigatórios.
    </p>
  );
}

export function Aviso({ tipo = 'erro', children }) {
  if (!children) return null;
  return (
    <p className={`aviso aviso--${tipo}`} role={tipo === 'erro' ? 'alert' : 'status'}>
      {children}
    </p>
  );
}

export function Carregando() {
  return <p className="carregando" role="status">Carregando…</p>;
}

// Exige login (e, opcionalmente, um tipo de conta) para mostrar a página.
export function Protegida({ tipo, children }) {
  const { usuario } = useAuth();
  const local = useLocation();
  if (!usuario) return <Navigate to={`/entrar?volta=${encodeURIComponent(local.pathname)}`} replace />;
  if (tipo && usuario.tipo !== tipo) {
    return (
      <section className="pagina">
        <h1>Página indisponível</h1>
        <p>
          {tipo === 'INSTITUICAO'
            ? 'Esta página é só para contas de instituição.'
            : 'Esta página é só para contas de voluntário.'}
        </p>
      </section>
    );
  }
  return children;
}

// Atualiza o formulário a partir do evento de mudança de qualquer campo.
export const aoMudar = (setDados) => (e) => {
  const { name, value, type, checked } = e.target;
  setDados((d) => ({ ...d, [name]: type === 'checkbox' ? checked : value }));
};
