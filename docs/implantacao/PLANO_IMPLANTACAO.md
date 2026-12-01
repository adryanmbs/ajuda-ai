# Ajuda Aí — Plano de Implantação

Atualizado em 30/11/2026 · Adryan Martins Batista dos Santos e Arthur Quintanilha Duarte

## Identificação e objetivo

O Ajuda Aí está publicado na internet, com HTTPS e acesso pelo celular, usando apenas serviços gratuitos.

- **Projeto:** Ajuda Aí, plataforma de gestão de voluntariado em que instituições sociais publicam demandas e voluntários se inscrevem.
- **Disciplina:** CSI991 Projeto Integrador II, UFOP 2026/2. Professor: Dr. George Henrique Godim da Fonseca.
- **Equipe:** Adryan Martins Batista dos Santos e Arthur Quintanilha Duarte.
- **Código-fonte:** [github.com/adryanmbs/ajuda-ai](https://github.com/adryanmbs/ajuda-ai)
- **Objetivo:** colocar o protótipo em um ambiente real, com banco de dados persistente e envio de e-mails, para demonstração e uso.

## Ambiente de produção

O site compilado fica no Firebase Hosting e a API Express roda no Google Cloud Run; o Hosting repassa as chamadas a `/api` para a API, então tudo responde no mesmo endereço. O banco é um PostgreSQL no Supabase e o e-mail sai pelo Gmail.

![Arquitetura de produção: Firebase Hosting, Cloud Run, Supabase e Gmail](arquitetura.png)

O deploy é feito à mão: `firebase deploy` publica o site e `gcloud run deploy` publica a API. As tabelas são criadas sozinhas na primeira execução, a partir de `server/src/schema.sql`.

## Passos da implantação

São 8 passos; Arthur conduz o deploy e Adryan cuida do e-mail, da verificação e do registro.

| # | Passo | Responsável | Como fica pronto |
| --- | --- | --- | --- |
| 1 | Criar o banco PostgreSQL gratuito e guardar a `DATABASE_URL` | Arthur | Conexão testada a partir do computador |
| 2 | Publicar a API no Cloud Run (imagem do `Dockerfile`) e o site no Firebase Hosting; o site é gerado com `npm install && npm run build` | Arthur | Site abre no endereço do Firebase e `/api/demandas` responde |
| 3 | Definir as variáveis `NODE_ENV=production`, `JWT_SECRET`, `DATABASE_URL` e `APP_URL` | Arthur | Servidor inicia e cria as tabelas sozinho |
| 4 | Definir as variáveis de e-mail `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` e `EMAIL_FROM` (Gmail com senha de app) | Adryan entrega, Arthur cadastra | E-mail enviado pelo site publicado chega na caixa de entrada |
| 5 | Popular o banco com os dados de demonstração (`npm run seed` apontando para a `DATABASE_URL`) | Arthur | Demandas aparecem na página inicial |
| 6 | Testar o fluxo completo no endereço público, no celular e no computador | Arthur e Adryan | Roteiro de validação (abaixo) sem falhas |
| 7 | Corrigir o que falhar, com um commit `fix:` por ajuste | Quem encontrar | Novo deploy do site e da API com a correção |
| 8 | Registrar a implantação: data, link e prints | Adryan | Seção de registro preenchida |

Segredos (`JWT_SECRET`, `DATABASE_URL`, `SMTP_PASS`) ficam só nas variáveis do Cloud Run e não devem entrar no repositório.

## Riscos e mitigação

O maior risco é a camada gratuita: servidor que hiberna e limites de uso; os demais são de configuração e têm conserto rápido.

| Risco | Impacto | Mitigação |
| --- | --- | --- |
| Servidor gratuito hiberna sem acesso e demora para acordar | Primeira página lenta na demonstração | Abrir o site alguns minutos antes de apresentar ou gravar |
| Banco gratuito pausa ou atinge o limite | Perda dos dados publicados | O Supabase gratuito pausa o projeto após uma semana sem uso: acessar o site antes da apresentação; o seed recria os dados de demonstração em segundos |
| Variável de ambiente errada ou faltando | Servidor não inicia ou links de e-mail apontam para localhost | Conferir a lista do passo 3 e o arquivo `server/.env.example`; em produção o servidor se recusa a iniciar sem `JWT_SECRET` |
| E-mails caem no spam ou o Gmail bloqueia o envio | Voluntários e instituições não recebem avisos | Remetente dedicado ao projeto com senha de app; testar os e-mails no ambiente publicado; falhas de envio não derrubam a operação e ficam no log |
| Segredo vazado no repositório | Acesso indevido ao banco ou ao e-mail | `.env` no `.gitignore`; segredos só no Cloud Run; trocar a senha imediatamente se vazar |
| Bug encontrado só no ambiente publicado | Fluxo quebrado na demonstração | Testes automáticos da API antes de cada push; validar no celular logo após o deploy |
| Prazo apertado até 04/12 | Apresentação sem o site publicado | Fazer o deploy com folga para correções e vídeo; em último caso, demonstrar rodando localmente |

## Validação após a implantação

A implantação é dada como concluída quando os 8 itens abaixo passam no endereço público, no celular e no computador.

- [ ] Site abre com HTTPS e a página inicial lista as demandas
- [ ] Cadastro de voluntário e de instituição, com aceite da LGPD
- [ ] Login, saída e redefinição de senha com o link recebido por e-mail
- [ ] Instituição publica, edita e cancela uma demanda
- [ ] Filtros por dia e por local funcionam
- [ ] Voluntário se inscreve, vê em Minhas inscrições e cancela; a vaga é liberada
- [ ] Os 5 e-mails chegam: nova inscrição, cancelamento, demanda editada, demanda cancelada e redefinição de senha
- [ ] Painel público de impacto da instituição mostra os números

## Registro da implantação

| Item | Registro |
| --- | --- |
| Data da implantação | 29/11/2026, por volta das 10h (horário de Brasília), feita por Arthur |
| Endereço público | [ajuda-ai-2b624.web.app](https://ajuda-ai-2b624.web.app) |
| Hospedagem e banco usados | Firebase Hosting (site), Google Cloud Run em us-west1 (API), Supabase (PostgreSQL), Gmail (e-mail) |
| Commit publicado | [117abd3](https://github.com/adryanmbs/ajuda-ai/commit/117abd3), novo rodapé e tela de login |
| Resultado da validação | Página inicial, login, painel da instituição, formulário de demanda e Minhas inscrições funcionando no site publicado (prints abaixo). E-mail de demanda alterada enviado pelo site publicado e recebido na caixa de entrada, fora do spam. |
### Prints do site publicado

**Página inicial com as demandas abertas e os filtros**

![Página inicial](print-inicio.png)

**Tela de login**

![Tela de login](print-login.png)

**Painel da instituição**

![Painel da instituição](print-painel.png)

**Formulário de publicação de demanda**

![Publicar demanda](print-publicar.png)

**Minhas inscrições do voluntário**

![Minhas inscrições](print-minhas-inscricoes.png)

**E-mail de demanda alterada recebido**

![E-mail de demanda atualizada](print-email.png)
