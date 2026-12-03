# 🩸 Portal de Doação de Sangue

MVP de um sistema web para conectar doadores de sangue, campanhas e locais de coleta, evoluindo de um gerenciamento administrativo de cadastros para uma plataforma com área pública, área do doador e gestão de campanhas e locais.

## 🚀 Tecnologias utilizadas
- Python
- Flask
- Jinja2
- MySQL
- HTML
- CSS
- Git e GitHub

## ✅ Funcionalidades
- **Área pública:**
  - Página inicial, listagem e detalhes de campanhas e locais de coleta
  - Autocadastro de doadores e confirmação
- **Área do doador:**
  - Login do doador
  - Painel e perfil do doador
  - Histórico de doações
  - Campanhas disponíveis, minhas campanhas e locais próximos
  - Notificações e vouchers
- **Gestão e administração:**
  - Login e gerenciamento de campanhas e locais de coleta
  - Telas e rotas de apoio para listagem, consulta de detalhes, formulários e autenticação

## 📁 Estrutura do projeto
doadores_de_sangue_MPV/
├── static/
│   ├── css/
│   │   └── style.css
│   └── img/
│       └── gotinha.svg
├── templates/
│   ├── admin/
│   │   ├── campanhas.html
│   │   ├── campanha_form.html
│   │   ├── locais.html
│   │   └── local_form.html
│   ├── componentes/
│   │   ├── campanha_card.html
│   │   ├── local_card.html
│   │   └── status.html
│   ├── doador/
│   │   ├── base_doador.html
│   │   ├── campanhas_disponiveis.html
│   │   ├── doacoes.html
│   │   ├── locais_proximos.html
│   │   ├── login.html
│   │   ├── minhas_campanhas.html
│   │   ├── notificacoes.html
│   │   ├── painel.html
│   │   ├── perfil.html
│   │   └── vouchers.html
│   ├── funcionario/
│   ├── publico/
│   │   ├── autocadastro.html
│   │   ├── campanhas.html
│   │   ├── campanha_detalhe.html
│   │   ├── confirmacao.html
│   │   ├── inicio.html
│   │   ├── locais.html
│   │   └── local_detalhe.html
│   ├── base.html
│   ├── detalhes.html
│   ├── formulario.html
│   ├── lista.html
│   └── login.html
├── app.py
├── banco.py
├── dados_exemplo.py
├── rotas_site.py
├── requirements.txt
├── .gitignore
└── README.md[cite: 1]
