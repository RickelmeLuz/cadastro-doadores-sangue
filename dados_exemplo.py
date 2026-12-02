"""
Dados de exemplo usados nas páginas do site.

Todos os dados são fictícios. Os nomes dos campos seguem o modelo do banco
(doador, doacao, campanha, voucher, ponto_coleta...). Quando o banco estiver
pronto, estas listas serão trocadas por consultas e os templates continuam
recebendo os mesmos campos.

Trechos marcados com "BACK-END" são os pontos que serão ligados ao banco.
"""

from datetime import date, timedelta

CAMPANHAS = [
    {
        'id': 1,
        'nome': 'Doe Sangue, Compartilhe Vida',
        'descricao': 'Campanha fictícia de incentivo à doação de sangue.',
        'data_inicio': '01/12/2026',
        'data_fim': '31/12/2026',
        'local': 'Hemocentro Central',
        'cidade': 'Teresina',
        'estado': 'PI',
        'tipo_prioritario': 'O+',
        'vagas': 50,
        'status': 'ATIVA',
        'parceiro': {
            'nome': 'Restaurante Parceiro',
            'descricao': 'Estabelecimento fictício que apoia a campanha.',
            'promocao': 'Benefício promocional informado pelo parceiro',
            'periodo': '01/12/2026 a 31/12/2026',
            'regras': 'Regras fictícias informadas pelo parceiro, sujeitas à disponibilidade.',
        },
    },
    {
        'id': 2,
        'nome': 'Natal Solidário',
        'descricao': 'Mutirão fictício de fim de ano em pontos de coleta da cidade.',
        'data_inicio': '10/12/2026',
        'data_fim': '20/12/2026',
        'local': 'Posto de Coleta Norte',
        'cidade': 'Teresina',
        'estado': 'PI',
        'tipo_prioritario': None,
        'vagas': 30,
        'status': 'ATIVA',
        'parceiro': None,
    },
    {
        'id': 3,
        'nome': 'Doe com um amigo',
        'descricao': 'Campanha fictícia de janeiro, aprovada e aguardando o início.',
        'data_inicio': '05/01/2027',
        'data_fim': '30/01/2027',
        'local': 'Hemocentro Central',
        'cidade': 'Teresina',
        'estado': 'PI',
        'tipo_prioritario': 'A-',
        'vagas': 40,
        'status': 'APROVADA',
        'parceiro': None,
    },
    {
        'id': 4,
        'nome': 'Junho Solidário',
        'descricao': 'Campanha fictícia já encerrada, mantida como exemplo de histórico.',
        'data_inicio': '01/06/2026',
        'data_fim': '30/06/2026',
        'local': 'Hemocentro Central',
        'cidade': 'Teresina',
        'estado': 'PI',
        'tipo_prioritario': None,
        'vagas': 60,
        'status': 'ENCERRADA',
        'parceiro': {
            'nome': 'Lanchonete Parceira',
            'descricao': 'Estabelecimento fictício que apoiou a campanha.',
            'promocao': 'Benefício promocional informado pelo parceiro',
            'periodo': '01/06/2026 a 30/06/2026',
            'regras': 'Regras fictícias informadas pelo parceiro.',
        },
    },
    {
        'id': 5,
        'nome': 'Outubro Solidário',
        'descricao': 'Campanha fictícia de outubro, já encerrada.',
        'data_inicio': '01/10/2026',
        'data_fim': '31/10/2026',
        'local': 'Posto de Coleta Norte',
        'cidade': 'Teresina',
        'estado': 'PI',
        'tipo_prioritario': 'B+',
        'vagas': 35,
        'status': 'ENCERRADA',
        'parceiro': {
            'nome': 'Sorveteria Parceira',
            'descricao': 'Estabelecimento fictício que apoiou a campanha.',
            'promocao': 'Benefício promocional informado pelo parceiro',
            'periodo': '01/10/2026 a 31/12/2026',
            'regras': 'Regras fictícias informadas pelo parceiro.',
        },
    },
]

LOCAIS = [
    {
        'id': 1,
        'nome': 'Hemocentro Central',
        'endereco': 'Endereço fictício, 100',
        'cidade': 'Teresina',
        'estado': 'PI',
        'telefone': '(86) 3000-0000',
        'horario': 'Segunda a sexta, das 8h às 17h',
        'status': 'ATIVO',
    },
    {
        'id': 2,
        'nome': 'Posto de Coleta Norte',
        'endereco': 'Endereço fictício, 250',
        'cidade': 'Teresina',
        'estado': 'PI',
        'telefone': '(86) 3000-0001',
        'horario': 'Segunda a sábado, das 8h às 12h',
        'status': 'ATIVO',
    },
    {
        'id': 3,
        'nome': 'Posto de Coleta Leste',
        'endereco': 'Endereço fictício, 45',
        'cidade': 'Teresina',
        'estado': 'PI',
        'telefone': '(86) 3000-0002',
        'horario': 'Atendimento suspenso no momento',
        'status': 'INATIVO',
    },
    {
        'id': 4,
        'nome': 'Posto de Coleta Parnaíba',
        'endereco': 'Endereço fictício, 80',
        'cidade': 'Parnaíba',
        'estado': 'PI',
        'telefone': '(86) 3000-0003',
        'horario': 'Segunda a sexta, das 8h às 14h',
        'status': 'ATIVO',
    },
]


def buscar_campanha(id_campanha):
    for campanha in CAMPANHAS:
        if campanha['id'] == id_campanha:
            return campanha
    return None


def buscar_local(id_local):
    for local in LOCAIS:
        if local['id'] == id_local:
            return local
    return None


# ---------------------------------------------------------------------------
# Área do doador
# ---------------------------------------------------------------------------

# BACK-END: vem da tabela "doador" (e "tipo_sanguineo" por id_tipo_sanguineo).
# tipo_sanguineo = None significa "ainda não confirmado no local de coleta".
DOADOR = {
    'id_doador': 1,
    'nome': 'Alex Exemplo de Sousa',
    'cpf': '000.000.000-00',
    'data_nascimento': '15/03/1998',
    'sexo': 'M',
    'email': 'alex.exemplo@email.com',
    'whatsapp': '(86) 90000-0000',
    'canal_preferido': 'WHATSAPP',
    'aceita_notificacoes': True,
    'origem_cadastro': 'AUTOCADASTRO',
    'criado_em': '10/09/2026',
    'cidade': 'Teresina',
    'uf': 'PI',
    'tipo_sanguineo': 'O+',
}

# BACK-END: vem da tabela "regra_intervalo" (sexo -> intervalo_dias).
# Valores de exemplo; usar os valores reais do banco.
REGRA_INTERVALO = {'M': 60, 'F': 90}

# BACK-END: vem da tabela "doacao" (JOIN ponto_coleta e campanha).
DOACOES = [
    {
        'id_doacao': 3,
        'data_doacao': date(2026, 3, 5),
        'ponto_coleta': 'Hemocentro Central',
        'campanha': None,
        'volume_ml': None,
        'status': 'RECUSADA',
    },
    {
        'id_doacao': 2,
        'data_doacao': date(2026, 6, 12),
        'ponto_coleta': 'Hemocentro Central',
        'campanha': 'Junho Solidário',
        'volume_ml': 450,
        'status': 'CONCLUIDA',
    },
    {
        'id_doacao': 1,
        'data_doacao': date(2026, 10, 15),
        'ponto_coleta': 'Posto de Coleta Norte',
        'campanha': 'Outubro Solidário',
        'volume_ml': 450,
        'status': 'CONCLUIDA',
    },
]

# BACK-END: vem da tabela de inscrição do doador em campanhas.
INSCRICOES = [
    {'id_campanha': 1, 'data_inscricao': '02/11/2026', 'status': 'CONFIRMADA'},
    {'id_campanha': 3, 'data_inscricao': '10/11/2026', 'status': 'CONFIRMADA'},
]

# BACK-END: vem da tabela "voucher" (JOIN campanha e estabelecimento).
VOUCHERS = [
    {
        'id_voucher': 2,
        'codigo': 'DS-0002-K7Q4',
        'campanha': 'Outubro Solidário',
        'estabelecimento': 'Sorveteria Parceira',
        'beneficio': 'Benefício promocional informado pelo parceiro',
        'emitido_em': '15/10/2026',
        'valido_ate': '31/12/2026',
        'resgatado_em': None,
        'status': 'DISPONIVEL',
    },
    {
        'id_voucher': 1,
        'codigo': 'DS-0001-M2X9',
        'campanha': 'Junho Solidário',
        'estabelecimento': 'Lanchonete Parceira',
        'beneficio': 'Benefício promocional informado pelo parceiro',
        'emitido_em': '12/06/2026',
        'valido_ate': '12/07/2026',
        'resgatado_em': '20/06/2026',
        'status': 'RESGATADO',
    },
]

# BACK-END: vem de uma tabela de notificações.
NOTIFICACOES = [
    {
        'id': 3,
        'canal': 'E-MAIL',
        'mensagem': 'Faltam poucos dias para você poder doar sangue novamente.',
        'enviada_em': '25/11/2026',
        'lida': False,
    },
    {
        'id': 2,
        'canal': 'WHATSAPP',
        'mensagem': 'Sua inscrição na campanha "Doe Sangue, Compartilhe Vida" foi confirmada.',
        'enviada_em': '02/11/2026',
        'lida': True,
    },
    {
        'id': 1,
        'canal': 'WHATSAPP',
        'mensagem': 'Seu voucher da campanha "Outubro Solidário" foi emitido.',
        'enviada_em': '15/10/2026',
        'lida': False,
    },
]


def obter_doador_logado():
    # BACK-END: trocar por busca do doador pelo id guardado na sessão.
    return DOADOR


def formatar_data(valor):
    """Mostra datas no formato dd/mm/aaaa. Aceita date ou texto."""
    if valor is None:
        return '—'
    if isinstance(valor, date):
        return valor.strftime('%d/%m/%Y')
    return valor


def calcular_elegibilidade(doador, doacoes):
    """
    Estima quando o doador pode doar de novo.
    BACK-END: no banco, isso vem de doacao.data_proxima_elegibilidade.
    A aptidão definitiva depende sempre da triagem.
    """
    concluidas = [d for d in doacoes if d['status'] == 'CONCLUIDA']
    intervalo = REGRA_INTERVALO.get(doador['sexo'], 90)

    if not concluidas:
        return {
            'pode_doar': True,
            'ultima_doacao': None,
            'proxima_data': None,
            'dias_restantes': 0,
            'intervalo_dias': intervalo,
        }

    ultima = max(d['data_doacao'] for d in concluidas)
    proxima = ultima + timedelta(days=intervalo)
    restantes = (proxima - date.today()).days

    return {
        'pode_doar': restantes <= 0,
        'ultima_doacao': ultima,
        'proxima_data': proxima,
        'dias_restantes': max(restantes, 0),
        'intervalo_dias': intervalo,
    }


def locais_por_proximidade(cidade):
    """
    Sem GPS: coloca primeiro os locais da cidade do doador e os ativos.
    BACK-END: comparar doador.cidade/uf com ponto_coleta.cidade/uf.
    """
    return sorted(
        LOCAIS,
        key=lambda l: (l['cidade'] != cidade, l['status'] != 'ATIVO', l['nome'])
    )


# ---------------------------------------------------------------------------
# Login do doador (demonstração)
# ---------------------------------------------------------------------------

# BACK-END: remover. No banco, o login vem da tabela de usuário
# (e-mail + senha com hash) ligada ao doador.
DOADOR_DEMO_EMAIL = 'doador@exemplo.com'
DOADOR_DEMO_SENHA = 'doador123'


def autenticar_doador(email, senha):
    """Devolve o doador se e-mail e senha conferem; senão, None."""
    # BACK-END: buscar o usuário pelo e-mail e conferir o hash da senha
    # (por exemplo, com werkzeug.security.check_password_hash).
    if email.strip().lower() == DOADOR_DEMO_EMAIL and senha == DOADOR_DEMO_SENHA:
        return DOADOR
    return None