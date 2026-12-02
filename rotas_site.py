"""
Rotas das páginas do site (parte visual).

- Usam somente dados de exemplo (dados_exemplo.py).
- Não acessam o banco de dados.
- Não alteram o CRUD de doadores do app.py.
"""

from datetime import date
from decimal import Decimal, InvalidOperation

from flask import (Blueprint, abort, flash, redirect, render_template,
                   request, session, url_for)

from dados_exemplo import (CAMPANHAS, DOACOES, DOADOR_DEMO_EMAIL,
                           DOADOR_DEMO_SENHA, INSCRICOES, LOCAIS,
                           NOTIFICACOES, VOUCHERS, autenticar_doador,
                           buscar_campanha,
                           buscar_local, calcular_elegibilidade,
                           formatar_data, locais_por_proximidade,
                           obter_doador_logado)


from banco import obter_conexao
site_bp = Blueprint('site', __name__)


# Filtro de template: {{ valor|data_br }}
# Registrado pelo Blueprint, então o app.py não precisa mudar.
@site_bp.app_template_filter('data_br')
def filtro_data_br(valor):
    return formatar_data(valor)


# ---------------------------------------------------------------------------
# Área pública
# ---------------------------------------------------------------------------

@site_bp.route('/inicio')
def inicio():
    return render_template(
        'publico/inicio.html',
        campanhas=CAMPANHAS[:3],
        locais=LOCAIS
    )


@site_bp.route('/campanhas')
def campanhas():
    return render_template('publico/campanhas.html', campanhas=CAMPANHAS)


@site_bp.route('/campanhas/<int:id_campanha>')
def campanha_detalhe(id_campanha):
    campanha = buscar_campanha(id_campanha)
    if campanha is None:
        abort(404)
    return render_template('publico/campanha_detalhe.html', campanha=campanha)


@site_bp.route('/locais')
def locais():
    return render_template('publico/locais.html', locais=LOCAIS)


@site_bp.route('/locais/<int:id_local>')
def local_detalhe(id_local):
    local = buscar_local(id_local)
    if local is None:
        abort(404)
    campanhas_do_local = [
        campanha for campanha in CAMPANHAS
        if campanha['local'] == local['nome']
    ]
    return render_template(
        'publico/local_detalhe.html',
        local=local,
        campanhas=campanhas_do_local
    )


@site_bp.route('/autocadastro', methods=['GET', 'POST'])
def autocadastro():
    if request.method == 'POST':
        # Demonstração: nada é salvo. Só mostramos a página de confirmação.
        nome = request.form.get('nome', '').strip()
        return render_template('publico/confirmacao.html', nome=nome)
    return render_template('publico/autocadastro.html')


# ---------------------------------------------------------------------------
# Área do doador
# ---------------------------------------------------------------------------

# Endereços da área do doador que NÃO exigem login.
ROTAS_DOADOR_LIVRES = ('site.doador_login',)


@site_bp.before_request
def exigir_login_do_doador():
    """Barra o acesso às telas do doador quando não há login."""
    endpoint = request.endpoint or ''
    if endpoint.startswith('site.doador_') and endpoint not in ROTAS_DOADOR_LIVRES:
        # BACK-END: aqui a sessão terá o id do usuário vindo do banco.
        if not session.get('doador_id'):
            flash('Entre para acessar a área do doador.', 'erro')
            return redirect(url_for('site.doador_login'))


@site_bp.route('/doador/entrar', methods=['GET', 'POST'])
def doador_login():
    if session.get('doador_id'):
        return redirect(url_for('site.doador_painel'))

    if request.method == 'POST':
        email = request.form.get('email', '')
        senha = request.form.get('senha', '')
        doador = autenticar_doador(email, senha)
        if doador is not None:
            session['doador_id'] = doador['id_doador']
            flash('Login realizado com sucesso.', 'sucesso')
            return redirect(url_for('site.doador_painel'))
        flash('E-mail ou senha incorretos.', 'erro')

    return render_template(
        'doador/login.html',
        demo_email=DOADOR_DEMO_EMAIL,
        demo_senha=DOADOR_DEMO_SENHA
    )


@site_bp.route('/doador/sair')
def doador_logout():
    session.pop('doador_id', None)
    flash('Você saiu da área do doador.', 'sucesso')
    return redirect(url_for('site.inicio'))


def contexto_doador():
    """Dados que todas as telas do doador usam (menu e cabeçalho)."""
    # BACK-END: aqui entra o doador da sessão e as consultas ao banco.
    doador = obter_doador_logado()
    return {
        'doador': doador,
        'elegibilidade': calcular_elegibilidade(doador, DOACOES),
    }


def campanhas_inscritas():
    """Campanhas em que o doador está inscrito (com dados da inscrição)."""
    resultado = []
    for inscricao in INSCRICOES:
        campanha = buscar_campanha(inscricao['id_campanha'])
        if campanha is not None:
            resultado.append({'campanha': campanha, 'inscricao': inscricao})
    return resultado


def ids_das_inscricoes():
    return [i['id_campanha'] for i in INSCRICOES]


@site_bp.route('/doador')
def doador_painel():
    contexto = contexto_doador()
    doador = contexto['doador']
    concluidas = [d for d in DOACOES if d['status'] == 'CONCLUIDA']
    vouchers_disponiveis = [v for v in VOUCHERS if v['status'] == 'DISPONIVEL']
    return render_template(
        'doador/painel.html',
        total_doacoes=len(concluidas),
        total_vouchers=len(vouchers_disponiveis),
        total_inscricoes=len(INSCRICOES),
        locais_proximos=locais_por_proximidade(doador['cidade'])[:2],
        cidade_doador=doador['cidade'],
        modo_doador=True,
        **contexto
    )


@site_bp.route('/doador/perfil')
def doador_perfil():
    return render_template('doador/perfil.html', **contexto_doador())


@site_bp.route('/doador/doacoes')
def doador_doacoes():
    concluidas = [d for d in DOACOES if d['status'] == 'CONCLUIDA']
    return render_template(
        'doador/doacoes.html',
        doacoes=sorted(DOACOES, key=lambda d: d['data_doacao'], reverse=True),
        total_doacoes=len(concluidas),
        **contexto_doador()
    )


@site_bp.route('/doador/campanhas')
def doador_campanhas():
    return render_template(
        'doador/minhas_campanhas.html',
        inscritas=campanhas_inscritas(),
        ids_inscritas=ids_das_inscricoes(),
        modo_doador=True,
        **contexto_doador()
    )


@site_bp.route('/doador/campanhas-disponiveis')
def doador_campanhas_disponiveis():
    disponiveis = [c for c in CAMPANHAS if c['status'] in ('ATIVA', 'APROVADA')]
    return render_template(
        'doador/campanhas_disponiveis.html',
        campanhas=disponiveis,
        ids_inscritas=ids_das_inscricoes(),
        modo_doador=True,
        **contexto_doador()
    )


@site_bp.route('/doador/campanhas/<int:id_campanha>/inscrever', methods=['POST'])
def doador_inscrever(id_campanha):
    campanha = buscar_campanha(id_campanha)
    if campanha is None:
        abort(404)
    # BACK-END: gravar a inscrição no banco. Por enquanto é só simulação.
    flash(
        f'Inscrição simulada na campanha "{campanha["nome"]}". '
        'Nada foi salvo ainda.',
        'sucesso'
    )
    return redirect(url_for('site.doador_campanhas_disponiveis'))


@site_bp.route('/doador/locais')
def doador_locais():
    contexto = contexto_doador()
    cidade = contexto['doador']['cidade']
    return render_template(
        'doador/locais_proximos.html',
        locais=locais_por_proximidade(cidade),
        cidade_doador=cidade,
        modo_doador=True,
        **contexto
    )


@site_bp.route('/doador/vouchers')
def doador_vouchers():
    return render_template(
        'doador/vouchers.html',
        vouchers=VOUCHERS,
        **contexto_doador()
    )


@site_bp.route('/doador/notificacoes')
def doador_notificacoes():
    return render_template(
        'doador/notificacoes.html',
        notificacoes=NOTIFICACOES,
        **contexto_doador()
    )



# ---------------------------------------------------------------------------
# Área do administrador: cadastro de campanhas e locais (usa o banco de dados)
# ---------------------------------------------------------------------------

TIPOS_BENEFICIO = [
    ('DESCONTO_PERCENTUAL', 'Desconto percentual'),
    ('DESCONTO_VALOR', 'Desconto em valor (R$)'),
    ('BRINDE', 'Brinde'),
    ('OUTRO', 'Outro'),
]

STATUS_CAMPANHA = [
    ('RASCUNHO', 'Rascunho'),
    ('PENDENTE', 'Pendente'),
    ('APROVADA', 'Aprovada'),
    ('ATIVA', 'Ativa'),
    ('ENCERRADA', 'Encerrada'),
    ('CANCELADA', 'Cancelada'),
]


@site_bp.before_request
def exigir_login_do_admin():
    """Telas /admin/... só para administrador logado (login do app.py)."""
    endpoint = request.endpoint or ''
    if endpoint.startswith('site.admin_') and 'admin_id' not in session:
        flash('Faça login para acessar o sistema.', 'erro')
        return redirect(url_for('login'))


def consultar(sql, parametros=()):
    """Executa um SELECT e devolve uma lista de dicionários."""
    conexao = obter_conexao()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute(sql, parametros)
    linhas = cursor.fetchall()
    cursor.close()
    conexao.close()
    return linhas


def texto(nome_campo):
    return (request.form.get(nome_campo) or '').strip()


def converter_data(valor):
    try:
        return date.fromisoformat(valor)
    except ValueError:
        return None


@site_bp.route('/admin/campanhas')
def admin_campanhas():
    campanhas_banco = consultar(
        '''
        SELECT c.id_campanha, c.titulo, c.status, c.tipo_beneficio,
               c.data_inicio_doacao, c.data_fim_doacao,
               e.nome_fantasia AS parceiro
        FROM campanha c
        JOIN estabelecimento e ON e.id_estabelecimento = c.id_estabelecimento
        ORDER BY c.data_inicio_doacao DESC
        '''
    )
    return render_template('admin/campanhas.html', campanhas=campanhas_banco)


@site_bp.route('/admin/campanhas/nova', methods=['GET', 'POST'])
def admin_campanha_nova():
    parceiros = consultar(
        'SELECT id_estabelecimento, nome_fantasia FROM estabelecimento '
        'WHERE ativo = TRUE ORDER BY nome_fantasia'
    )
    hemocentros = consultar(
        'SELECT id_hemocentro, nome FROM hemocentro WHERE ativo = TRUE ORDER BY nome'
    )

    def mostrar_formulario(valores):
        return render_template(
            'admin/campanha_form.html',
            valores=valores,
            parceiros=parceiros,
            hemocentros=hemocentros,
            tipos_beneficio=TIPOS_BENEFICIO,
            status_lista=STATUS_CAMPANHA
        )

    if request.method == 'GET':
        return mostrar_formulario({'status': 'RASCUNHO', 'hemocentros': []})

    valores = {
        'id_estabelecimento': texto('id_estabelecimento'),
        'titulo': texto('titulo'),
        'descricao': texto('descricao'),
        'tipo_beneficio': texto('tipo_beneficio'),
        'valor_beneficio': texto('valor_beneficio'),
        'data_inicio_doacao': texto('data_inicio_doacao'),
        'data_fim_doacao': texto('data_fim_doacao'),
        'validade_voucher_inicio': texto('validade_voucher_inicio'),
        'validade_voucher_fim': texto('validade_voucher_fim'),
        'status': texto('status'),
        'hemocentros': request.form.getlist('hemocentros'),
    }

    erros = []
    ids_parceiros = [str(p['id_estabelecimento']) for p in parceiros]
    ids_hemocentros = [str(h['id_hemocentro']) for h in hemocentros]

    if valores['id_estabelecimento'] not in ids_parceiros:
        erros.append('Escolha um estabelecimento parceiro.')
    if not valores['titulo']:
        erros.append('O título é obrigatório.')
    if len(valores['titulo']) > 150:
        erros.append('O título pode ter no máximo 150 caracteres.')
    if valores['tipo_beneficio'] not in [t[0] for t in TIPOS_BENEFICIO]:
        erros.append('Escolha o tipo de benefício.')
    if valores['status'] not in [s[0] for s in STATUS_CAMPANHA]:
        erros.append('Escolha a situação da campanha.')

    valor_beneficio = None
    if valores['valor_beneficio']:
        try:
            valor_beneficio = Decimal(valores['valor_beneficio'].replace(',', '.'))
            if valor_beneficio < 0:
                raise InvalidOperation
        except InvalidOperation:
            erros.append('O valor do benefício deve ser um número positivo.')

    datas = {}
    for campo, rotulo in [
        ('data_inicio_doacao', 'início da campanha'),
        ('data_fim_doacao', 'fim da campanha'),
        ('validade_voucher_inicio', 'início da validade do voucher'),
        ('validade_voucher_fim', 'fim da validade do voucher'),
    ]:
        datas[campo] = converter_data(valores[campo])
        if datas[campo] is None:
            erros.append(f'Informe a data de {rotulo}.')

    if all(datas.values()):
        if datas['data_fim_doacao'] < datas['data_inicio_doacao']:
            erros.append('O fim da campanha não pode ser antes do início.')
        if datas['validade_voucher_fim'] < datas['validade_voucher_inicio']:
            erros.append('O fim da validade do voucher não pode ser antes do início.')

    if not valores['hemocentros']:
        erros.append('Escolha pelo menos um hemocentro participante.')
    elif any(h not in ids_hemocentros for h in valores['hemocentros']):
        erros.append('Hemocentro inválido.')

    if erros:
        for erro in erros:
            flash(erro, 'erro')
        return mostrar_formulario(valores)

    conexao = obter_conexao()
    cursor = conexao.cursor()
    cursor.execute(
        '''
        INSERT INTO campanha
            (id_estabelecimento, titulo, descricao, tipo_beneficio, valor_beneficio,
             data_inicio_doacao, data_fim_doacao,
             validade_voucher_inicio, validade_voucher_fim, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ''',
        (
            int(valores['id_estabelecimento']), valores['titulo'],
            valores['descricao'] or None, valores['tipo_beneficio'], valor_beneficio,
            datas['data_inicio_doacao'], datas['data_fim_doacao'],
            datas['validade_voucher_inicio'], datas['validade_voucher_fim'],
            valores['status']
        )
    )
    id_campanha = cursor.lastrowid
    for id_hemocentro in valores['hemocentros']:
        cursor.execute(
            'INSERT INTO campanha_hemocentro (id_campanha, id_hemocentro) VALUES (%s, %s)',
            (id_campanha, int(id_hemocentro))
        )
    conexao.commit()
    cursor.close()
    conexao.close()

    flash('Campanha cadastrada com sucesso.', 'sucesso')
    return redirect(url_for('site.admin_campanhas'))


@site_bp.route('/admin/locais')
def admin_locais():
    locais_banco = consultar(
        '''
        SELECT p.id_ponto_coleta, p.nome, p.endereco, p.cidade, p.uf, p.ativo,
               h.nome AS hemocentro
        FROM ponto_coleta p
        JOIN hemocentro h ON h.id_hemocentro = p.id_hemocentro
        ORDER BY p.cidade, p.nome
        '''
    )
    return render_template('admin/locais.html', locais=locais_banco)


@site_bp.route('/admin/locais/novo', methods=['GET', 'POST'])
def admin_local_novo():
    hemocentros = consultar(
        'SELECT id_hemocentro, nome FROM hemocentro WHERE ativo = TRUE ORDER BY nome'
    )

    def mostrar_formulario(valores):
        return render_template(
            'admin/local_form.html', valores=valores, hemocentros=hemocentros
        )

    if request.method == 'GET':
        return mostrar_formulario({'uf': 'PI', 'ativo': 'on'})

    valores = {
        'id_hemocentro': texto('id_hemocentro'),
        'nome': texto('nome'),
        'endereco': texto('endereco'),
        'cidade': texto('cidade'),
        'uf': texto('uf').upper(),
        'ativo': request.form.get('ativo'),
    }

    erros = []
    if valores['id_hemocentro'] not in [str(h['id_hemocentro']) for h in hemocentros]:
        erros.append('Escolha o hemocentro responsável.')
    if not valores['nome']:
        erros.append('O nome do local é obrigatório.')
    if len(valores['nome']) > 150:
        erros.append('O nome pode ter no máximo 150 caracteres.')
    if not valores['cidade']:
        erros.append('A cidade é obrigatória.')
    if len(valores['uf']) != 2:
        erros.append('A UF deve ter duas letras, por exemplo PI.')

    if erros:
        for erro in erros:
            flash(erro, 'erro')
        return mostrar_formulario(valores)

    conexao = obter_conexao()
    cursor = conexao.cursor()
    cursor.execute(
        '''
        INSERT INTO ponto_coleta (id_hemocentro, nome, endereco, cidade, uf, ativo)
        VALUES (%s, %s, %s, %s, %s, %s)
        ''',
        (
            int(valores['id_hemocentro']), valores['nome'],
            valores['endereco'] or None, valores['cidade'], valores['uf'],
            1 if valores['ativo'] == 'on' else 0
        )
    )
    conexao.commit()
    cursor.close()
    conexao.close()

    flash('Local de coleta cadastrado com sucesso.', 'sucesso')
    return redirect(url_for('site.admin_locais'))