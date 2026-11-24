from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from datetime import date

wb = Workbook()

header_font = Font(name="Arial", bold=True, color="FFFFFF", size=11)
title_font = Font(name="Arial", bold=True, size=16, color="221B2A")
subtitle_font = Font(name="Arial", size=11, color="5F5866")
body_font = Font(name="Arial", size=10)
blue_input = Font(name="Arial", size=10, color="0000FF")
header_fill = PatternFill("solid", fgColor="6E2A6B")
yellow_fill = PatternFill("solid", fgColor="FFF2CC")
alt_fill = PatternFill("solid", fgColor="F7F6F9")
ok_fill = PatternFill("solid", fgColor="C6EFCE")
fail_fill = PatternFill("solid", fgColor="FFC7CE")
na_fill = PatternFill("solid", fgColor="D9D9D9")
thin = Border(
    left=Side(style="thin", color="E3DEE6"),
    right=Side(style="thin", color="E3DEE6"),
    top=Side(style="thin", color="E3DEE6"),
    bottom=Side(style="thin", color="E3DEE6"),
)
wrap = Alignment(wrap_text=True, vertical="top")
green_formula = Font(name="Arial", size=10, color="008000")

capa = wb.active
capa.title = "Capa"
capa["A1"] = "Ajuda Aí — Teste funcional (RF01–RF10)"
capa["A1"].font = title_font
capa["A2"] = "CSI991 · Projeto Integrador II · UFOP 2026/2"
capa["A2"].font = subtitle_font
capa["A4"] = "Responsável"
capa["B4"] = "Arthur Quintanilha Duarte"
capa["A5"] = "Ambiente publicado (URL)"
capa["B5"] = ""
capa["B5"].fill = yellow_fill
capa["B5"].font = blue_input
capa["A6"] = "Data da execução"
capa["B6"] = date.today().isoformat()
capa["B6"].font = blue_input
capa["B6"].fill = yellow_fill
capa["A7"] = "Build / commit"
capa["B7"] = "main @ origin"
capa["B7"].font = blue_input
capa["B7"].fill = yellow_fill

capa["A9"] = "Como usar"
capa["A9"].font = Font(name="Arial", bold=True, size=12)
capa["A10"] = (
    "1) Preencha a URL pública em B5 depois do deploy.\n"
    "2) Na aba Casos, execute cada passo no Computador e no Celular.\n"
    "3) Preencha Resultado obtido e Status (OK / Falha / N/A) — células em azul/amarelo.\n"
    "4) A aba Resumo atualiza sozinha com contagens e % de aprovação.\n"
    "5) Contas de demo (senha ajudaai123): casalar@exemplo.com e biblioteca@exemplo.com "
    "(instituição); joana@exemplo.com e pedro@exemplo.com (voluntário)."
)
capa["A10"].alignment = wrap
capa.merge_cells("A10:F14")

capa["A16"] = "Legenda"
capa["A16"].font = Font(name="Arial", bold=True, size=12)
capa["A17"] = "Células amarelas com texto azul = campos a preencher durante o teste."
capa["A18"] = "Status OK = comportamento conforme o esperado; Falha = divergência; N/A = não aplicável neste ambiente."
capa["A19"] = "Fonte dos requisitos: Documento de Requisitos — Ajuda Aí (RF01–RF10)."

for col, w in [("A", 28), ("B", 55), ("C", 20), ("D", 20), ("E", 20), ("F", 20)]:
    capa.column_dimensions[col].width = w

casos = wb.create_sheet("Casos")
headers = [
    "ID",
    "RF",
    "Requisito",
    "Caso de teste",
    "Passo a passo",
    "Resultado esperado",
    "Ambiente",
    "Resultado obtido",
    "Status",
    "Observações / correção",
]
for i, h in enumerate(headers, 1):
    cell = casos.cell(1, i, h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    cell.border = thin
casos.row_dimensions[1].height = 30
casos.freeze_panes = "A2"
casos.auto_filter.ref = "A1:J80"

raw_cases = [
    (
        "TF-01",
        "RF01",
        "Cadastrar instituição (nome, descrição, área de atuação, contato).",
        "Cadastro completo de instituição",
        "1. Abrir /cadastro e escolher Instituição.\n2. Preencher nome, e-mail novo, senha, descrição, área, contato.\n3. Aceitar a política de privacidade (LGPD).\n4. Enviar o formulário.",
        "Conta criada; usuário autenticado; redireciona para o Painel.",
    ),
    (
        "TF-02",
        "RF01",
        "Cadastrar instituição (nome, descrição, área de atuação, contato).",
        "Cadastro sem aceite LGPD é bloqueado",
        "1. Em /cadastro (Instituição), preencher todos os campos.\n2. Não marcar o aceite da política.\n3. Tentar enviar.",
        "Formulário não conclui; mensagem pedindo aceite da política de privacidade.",
    ),
    (
        "TF-03",
        "RF02",
        "Cadastrar demanda de voluntariado (título, descrição, data, local, nº de vagas).",
        "Instituição publica demanda",
        "1. Entrar como instituição (ex.: casalar@exemplo.com).\n2. Ir em Painel → Nova demanda.\n3. Preencher título, descrição, data futura, local e nº de vagas.\n4. Salvar.",
        "Demanda criada com status aberta; aparece no Painel e na listagem pública /.",
    ),
    (
        "TF-04",
        "RF02",
        "Cadastrar demanda de voluntariado (título, descrição, data, local, nº de vagas).",
        "Voluntário não publica demanda",
        "1. Entrar como voluntário.\n2. Tentar acessar /demandas/nova (pela URL).",
        "Acesso negado ou redirecionamento; demanda não é criada.",
    ),
    (
        "TF-05",
        "RF03",
        "Cadastrar voluntário (nome, contato e, opcionalmente, áreas de interesse).",
        "Cadastro de voluntário com áreas opcionais",
        "1. Abrir /cadastro e escolher Voluntário.\n2. Preencher nome, e-mail novo, senha e contato.\n3. Deixar áreas de interesse em branco.\n4. Aceitar LGPD e enviar.",
        "Conta criada sem exigir áreas; login ok; acesso a Demandas e Minhas inscrições.",
    ),
    (
        "TF-06",
        "RF04",
        "Listar/buscar demandas abertas, com filtro por data e local.",
        "Listagem pública sem login",
        "1. Abrir / sem estar logado.\n2. Verificar que demandas abertas futuras aparecem.",
        "Lista no formato de agenda; demandas canceladas/passadas não aparecem.",
    ),
    (
        "TF-07",
        "RF04",
        "Listar/buscar demandas abertas, com filtro por data e local.",
        "Filtro por local",
        "1. Em /, digitar um trecho de local existente (ex.: Ouro Preto).\n2. Aplicar filtro.\n3. Depois filtrar por local inexistente (ex.: MarianaXYZ).",
        "Com local válido: só demandas compatíveis. Com inexistente: lista vazia ou sem essas demandas.",
    ),
    (
        "TF-08",
        "RF04",
        "Listar/buscar demandas abertas, com filtro por data e local.",
        "Filtro por data",
        "1. Em /, escolher a data de uma demanda conhecida do seed.\n2. Aplicar filtro.",
        "Só demandas daquele dia (fuso America/Sao_Paulo) aparecem.",
    ),
    (
        "TF-09",
        "RF05",
        "Permitir inscrição do voluntário em uma demanda, respeitando o limite de vagas.",
        "Inscrição bem-sucedida",
        "1. Entrar como voluntário sem inscrição na demanda.\n2. Abrir detalhe de uma demanda com vagas.\n3. Clicar em Inscrever-me.",
        "Inscrição confirmada; vagas restantes diminuem 1; botão passa a Cancelar inscrição.",
    ),
    (
        "TF-10",
        "RF05",
        "Permitir inscrição do voluntário em uma demanda, respeitando o limite de vagas.",
        "Limite de vagas",
        "1. Usar demanda com 1 vaga (ou esgotar as vagas).\n2. Com outro voluntário, tentar Inscrever-me.",
        "Inscrição recusada com mensagem de vagas esgotadas; demanda ainda visível sem botão de inscrição.",
    ),
    (
        "TF-11",
        "RF06",
        "Permitir que a instituição visualize e gerencie os inscritos de cada demanda.",
        "Lista de inscritos",
        "1. Entrar como instituição dona da demanda.\n2. No Painel, abrir Inscritos da demanda.\n3. Conferir nome, e-mail e contato.",
        "Lista mostra os voluntários ativos com dados de contato.",
    ),
    (
        "TF-12",
        "RF06",
        "Permitir que a instituição visualize e gerencie os inscritos de cada demanda.",
        "Instituição remove inscrito",
        "1. Na lista de inscritos, remover um voluntário.\n2. Conferir vagas restantes no detalhe da demanda.",
        "Inscrição cancelada; vaga liberada; voluntário deixa de constar como ativo.",
    ),
    (
        "TF-13",
        "RF07",
        "Permitir que a instituição veja suas demandas abertas, edite ou cancele uma demanda publicada.",
        "Painel lista demandas da instituição",
        "1. Entrar como instituição.\n2. Abrir /painel.\n3. Conferir próximas e anteriores.",
        "Aparecem só as demandas da instituição logada, com status e ações cabíveis.",
    ),
    (
        "TF-14",
        "RF07",
        "Permitir que a instituição veja suas demandas abertas, edite ou cancele uma demanda publicada.",
        "Editar demanda futura",
        "1. Abrir Editar em demanda ainda não ocorrida.\n2. Alterar título/local/vagas (sem reduzir abaixo dos inscritos).\n3. Salvar.",
        "Alterações refletidas na listagem pública e no detalhe.",
    ),
    (
        "TF-15",
        "RF07",
        "Permitir que a instituição veja suas demandas abertas, edite ou cancele uma demanda publicada.",
        "Cancelar demanda futura",
        "1. No Painel, cancelar uma demanda aberta futura.\n2. Voltar à listagem pública /.",
        "Demanda some da listagem pública; status cancelada no painel.",
    ),
    (
        "TF-16",
        "RF08",
        "Notificar a instituição por e-mail quando houver nova inscrição.",
        "E-mail (ou log) na nova inscrição",
        "1. Garantir SMTP configurado OU observar o log do servidor.\n2. Voluntário se inscreve em demanda.\n3. Verificar e-mail/caixa de saída/console da API.",
        "Mensagem de nova inscrição destinada ao e-mail da instituição; falha de SMTP não impede a inscrição.",
    ),
    (
        "TF-17",
        "RF09",
        "Exibir histórico de participações do voluntário em ações anteriores.",
        "Minhas inscrições",
        "1. Entrar como voluntário com histórico (ex.: joana@exemplo.com).\n2. Abrir Minhas inscrições.\n3. Conferir situações: em andamento / concluída / cancelada.",
        "Histórico lista as demandas com a situação correta de cada inscrição.",
    ),
    (
        "TF-18",
        "RF10",
        "Exibir painel público de impacto (ações realizadas, voluntários mobilizados) por instituição.",
        "Página pública de impacto",
        "1. Sem login, abrir /instituicoes/:id de uma instituição do seed.\n2. Conferir ações realizadas, voluntários mobilizados e próximas demandas.",
        "Indicadores batem com demandas CONCLUÍDA e voluntários distintos com inscrição ATIVA; página acessível publicamente.",
    ),
]

row = 2
for case in raw_cases:
    for ambiente in ("Computador", "Celular"):
        values = list(case) + [ambiente, "", "", ""]
        for col, val in enumerate(values, 1):
            cell = casos.cell(row, col, val)
            cell.font = body_font if col < 8 else blue_input
            cell.alignment = wrap
            cell.border = thin
            if col >= 8:
                cell.fill = yellow_fill
            elif row % 2 == 0:
                cell.fill = alt_fill
        casos.row_dimensions[row].height = 72
        row += 1

last_data_row = row - 1

dv = DataValidation(type="list", formula1='"OK,Falha,N/A"', allow_blank=True)
dv.error = "Escolha OK, Falha ou N/A"
dv.errorTitle = "Status inválido"
casos.add_data_validation(dv)
dv.add(f"I2:I{last_data_row}")

casos.conditional_formatting.add(f"I2:I{last_data_row}", FormulaRule(formula=['$I2="OK"'], fill=ok_fill))
casos.conditional_formatting.add(f"I2:I{last_data_row}", FormulaRule(formula=['$I2="Falha"'], fill=fail_fill))
casos.conditional_formatting.add(f"I2:I{last_data_row}", FormulaRule(formula=['$I2="N/A"'], fill=na_fill))

for i, w in enumerate([10, 8, 28, 28, 42, 36, 12, 28, 10, 28], 1):
    casos.column_dimensions[get_column_letter(i)].width = w

resumo = wb.create_sheet("Resumo", 1)
resumo["A1"] = "Resumo do teste funcional"
resumo["A1"].font = title_font
resumo["A3"] = "URL testada"
resumo["B3"] = "=Capa!B5"
resumo["B3"].font = green_formula
resumo["A4"] = "Data"
resumo["B4"] = "=Capa!B6"
resumo["B4"].font = green_formula

resumo["A6"] = "Indicador"
resumo["B6"] = "Valor"
for col in (1, 2):
    resumo.cell(6, col).font = header_font
    resumo.cell(6, col).fill = header_fill

indicators = [
    ("Total de casos", f"=COUNTA(Casos!A2:A{last_data_row})"),
    ("OK", '=COUNTIF(Casos!I:I,"OK")'),
    ("Falha", '=COUNTIF(Casos!I:I,"Falha")'),
    ("N/A", '=COUNTIF(Casos!I:I,"N/A")'),
    ("Pendentes (sem status)", f"=COUNTBLANK(Casos!I2:I{last_data_row})"),
    ("% aprovação (sobre executados OK+Falha)", "=IF((B8+B9)=0,\"—\",B8/(B8+B9))"),
]
for i, (label, formula) in enumerate(indicators, 7):
    resumo.cell(i, 1, label).font = body_font
    resumo.cell(i, 1).border = thin
    c = resumo.cell(i, 2, formula)
    c.font = green_formula
    c.border = thin
    if i == 12:
        c.number_format = "0.0%"

resumo["A14"] = "Por RF"
resumo["A14"].font = Font(name="Arial", bold=True, size=12)
resumo["A15"] = "RF"
resumo["B15"] = "Total"
resumo["C15"] = "OK"
resumo["D15"] = "Falha"
resumo["E15"] = "Pendentes"
for col in range(1, 6):
    resumo.cell(15, col).font = header_font
    resumo.cell(15, col).fill = header_fill

rfs = [f"RF0{i}" for i in range(1, 10)] + ["RF10"]
for i, rf in enumerate(rfs, 16):
    resumo.cell(i, 1, rf).font = body_font
    resumo.cell(i, 2, f"=COUNTIF(Casos!B:B,A{i})").font = green_formula
    resumo.cell(i, 3, f'=COUNTIFS(Casos!B:B,A{i},Casos!I:I,"OK")').font = green_formula
    resumo.cell(i, 4, f'=COUNTIFS(Casos!B:B,A{i},Casos!I:I,"Falha")').font = green_formula
    resumo.cell(i, 5, f'=COUNTIFS(Casos!B:B,A{i},Casos!I:I,"")').font = green_formula
    for col in range(1, 6):
        resumo.cell(i, col).border = thin

resumo["A27"] = "Por ambiente"
resumo["A27"].font = Font(name="Arial", bold=True, size=12)
resumo["A28"] = "Ambiente"
resumo["B28"] = "OK"
resumo["C28"] = "Falha"
resumo["D28"] = "Pendentes"
for col in range(1, 5):
    resumo.cell(28, col).font = header_font
    resumo.cell(28, col).fill = header_fill
for i, amb in enumerate(("Computador", "Celular"), 29):
    resumo.cell(i, 1, amb).font = body_font
    resumo.cell(i, 2, f'=COUNTIFS(Casos!G:G,A{i},Casos!I:I,"OK")').font = green_formula
    resumo.cell(i, 3, f'=COUNTIFS(Casos!G:G,A{i},Casos!I:I,"Falha")').font = green_formula
    resumo.cell(i, 4, f'=COUNTIFS(Casos!G:G,A{i},Casos!I:I,"")').font = green_formula
    for col in range(1, 5):
        resumo.cell(i, col).border = thin

resumo["A32"] = "Falhas encontradas (preencher após execução)"
resumo["A32"].font = Font(name="Arial", bold=True, size=12)
resumo["A33"] = "ID do caso"
resumo["B33"] = "Descrição da falha"
resumo["C33"] = "Correção (commit fix: …)"
resumo["D33"] = "Reteste OK?"
for col in range(1, 5):
    resumo.cell(33, col).font = header_font
    resumo.cell(33, col).fill = header_fill
for r in range(34, 39):
    for col in range(1, 5):
        cell = resumo.cell(r, col, "")
        cell.fill = yellow_fill
        cell.font = blue_input
        cell.border = thin

resumo.column_dimensions["A"].width = 42
resumo.column_dimensions["B"].width = 40
resumo.column_dimensions["C"].width = 28
resumo.column_dimensions["D"].width = 14
resumo.column_dimensions["E"].width = 12

ref = wb.create_sheet("Requisitos")
ref["A1"] = "Referência rápida — RF01 a RF10"
ref["A1"].font = title_font
ref["A3"] = "ID"
ref["B3"] = "Descrição"
ref["C3"] = "Prioridade"
for col in range(1, 4):
    ref.cell(3, col).font = header_font
    ref.cell(3, col).fill = header_fill

reqs = [
    ("RF01", "Cadastrar instituição (nome, descrição, área de atuação, contato).", "Alta"),
    ("RF02", "Cadastrar demanda de voluntariado (título, descrição, data, local, nº de vagas).", "Alta"),
    ("RF03", "Cadastrar voluntário (nome, contato e, opcionalmente, áreas de interesse).", "Alta"),
    ("RF04", "Listar/buscar demandas abertas, com filtro por data e local.", "Alta"),
    ("RF05", "Permitir inscrição do voluntário em uma demanda, respeitando o limite de vagas.", "Alta"),
    ("RF06", "Permitir que a instituição visualize e gerencie os inscritos de cada demanda.", "Alta"),
    ("RF07", "Permitir que a instituição veja suas demandas abertas, edite ou cancele uma demanda publicada.", "Alta"),
    ("RF08", "Notificar a instituição por e-mail quando houver nova inscrição.", "Média"),
    ("RF09", "Exibir histórico de participações do voluntário em ações anteriores.", "Média"),
    ("RF10", "Exibir painel público de impacto (ações realizadas, voluntários mobilizados) por instituição.", "Baixa"),
]
for i, (rid, desc, pri) in enumerate(reqs, 4):
    ref.cell(i, 1, rid).font = body_font
    ref.cell(i, 2, desc).font = body_font
    ref.cell(i, 2).alignment = wrap
    ref.cell(i, 3, pri).font = body_font
    for col in range(1, 4):
        ref.cell(i, col).border = thin
ref.column_dimensions["A"].width = 8
ref.column_dimensions["B"].width = 90
ref.column_dimensions["C"].width = 12
ref["A15"] = "Fonte: Documento de Requisitos — Ajuda Aí (CSI991)."
ref["A15"].font = subtitle_font

out = r"c:\Users\Arthur\Desktop\UFOP\ajuda-ai\teste-funcional-RF.xlsx"
wb.save(out)
print(f"Saved {out} with {last_data_row - 1} data rows")
