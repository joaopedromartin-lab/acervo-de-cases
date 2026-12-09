# -*- coding: utf-8 -*-
"""
Gerador do Acervo de Cases V4.
Escreve ../index.html (vitrine com busca e filtros) e ../cases/<slug>.html (uma página por case).
Para adicionar ou corrigir um case: edite a lista CASES abaixo e rode  python gerar.py
Fonte dos dados: "Briefing de imprensa — Cases V4" (PDF).
"""
import html, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
SEGMENTOS = ["Saúde", "Alimentação", "Varejo", "Educação", "Energia", "Automotivo", "E-commerce", "B2B e indústria"]
SOLUCOES = ["Mídia paga", "Criativos", "WhatsApp e atendimento", "Processo comercial", "CRM e automação",
            "Landing page", "Mensuração", "Conteúdo e iscas", "Inteligência artificial"]
PORTES = ["Pequena", "Média", "Grande"]

# porte: ESTIMADO a partir das pistas do briefing (escala, time, operação). Confirmar com o time.
CASES = [
  dict(slug="ortho-life", nome="Ortho Life", regiao="Norte", cidade="Rio Branco (AC)",
       seg="Saúde", seg_curto="Consultório odontológico", segmento="Consultório odontológico particular",
       canais="Google Ads e Meta Ads", tempo=None, unidade="V4 Company Fron & Co.", porte="Média",
       sol=["Mídia paga", "WhatsApp e atendimento", "Landing page", "Criativos", "Processo comercial"],
       roas_antes="2", roas="42,17", roas_n=42.17, roas_antes_n=2, roas_delta="21 vezes mais",
       vendas_antes=None, vendas=None, vendas_delta=None, vendas_unid=None,
       canais_roas=None,
       resumo="Os anúncios do consultório Ortho Life mal se pagavam: cada R$ 1 investido voltava como R$ 2 em vendas. Com a V4, o retorno passou para **R$ 42 por real**, **21 vezes mais**.",
       desafio="O consultório já operava em escala relevante, mas dependia de mídia paga e do atendimento pelo WhatsApp para transformar interesse em agendamentos. Chegavam poucos contatos, muitos sem perfil, e boa parte dos visitantes abandonava a página depois do clique. O desalinhamento entre marketing e vendas fazia o time comercial desperdiçar oportunidades, e as regras éticas de publicidade em odontologia limitavam as abordagens possíveis.",
       feito=["**WhatsApp como porta de entrada:** as campanhas do Google e do Meta passaram a levar direto para uma conversa com o comercial.",
              "No Google, anúncios de busca para quem já procura tratamento, além de Performance Max, Demand Gen e YouTube para ampliar o alcance.",
              "No Meta, campanhas no Instagram e no Facebook para gerar demanda e reimpactar quem já tinha demonstrado interesse.",
              "Nova landing page com teste de três versões e criativos em imagem e vídeo.",
              "Acompanhamento do contato do agendamento ao fechamento, para identificar onde ele se perdia."],
       nota=None),
  dict(slug="chamas-pizzaria", nome="Chamas Pizzaria", regiao="Norte", cidade="Porto Velho (RO)",
       seg="Alimentação", seg_curto="Pizzaria com delivery", segmento="Pizzaria com delivery e loja física",
       canais="Meta Ads (Instagram e Facebook)", tempo=None, unidade="V4 Company Fares Araujo & Associados", porte="Pequena",
       sol=["Mídia paga", "Criativos", "Mensuração"],
       roas_antes=None, roas="66,13", roas_n=66.13, roas_antes_n=None, roas_delta=None,
       vendas_antes=None, vendas=None, vendas_delta=None, vendas_unid=None, canais_roas=None,
       resumo="A Chamas Pizzaria vendia pelo Meta com um custo por pedido que não se sustentava. Depois de uma rotina de testes de criativos, cada R$ 1 investido em anúncios passou a voltar como **R$ 66 em vendas**.",
       desafio="A pizzaria concentrava a captação de clientes no Meta, com anúncios levando a uma página de vendas direta. O custo por pedido era alto, o retorno vinha caindo e o volume não bastava para a capacidade da operação. Depender de um único canal tirava previsibilidade, e o custo de aquisição corroía a margem. A empresa precisava crescer no delivery e na loja ao mesmo tempo.",
       feito=["Testes contínuos de criativos até encontrar os formatos que sustentavam as vendas com eficiência.",
              "Mensagens comerciais diretas, levando o cliente a uma página de pedidos.",
              "Medição das ações e acompanhamento constante das contas, para enxergar o desempenho de cada campanha.",
              "Mídia paga usada para ativar os dois canais de venda: delivery e loja física."],
       nota="Antes, o retorno dos anúncios não era medido."),
  dict(slug="italinea-casa-forte", nome="Italínea Casa Forte", regiao="Nordeste", cidade="Recife (PE)",
       seg="Varejo", seg_curto="Móveis planejados", segmento="Loja da rede Italínea de móveis planejados",
       canais="Meta Ads e Google Ads", tempo="Mais de 12 meses", unidade="V4 Jasson Oliveira & Co.", porte="Média",
       sol=["Mídia paga", "Criativos", "CRM e automação", "Processo comercial"],
       roas_antes=None, roas="47,17", roas_n=47.17, roas_antes_n=None, roas_delta=None,
       vendas_antes="2", vendas="14", vendas_antes_n=2, vendas_n=14, vendas_delta="7x", vendas_unid="vendas vindas dos anúncios",
       canais_roas=None,
       resumo="A loja culpava os leads pela falta de vendas, mas o problema estava no **atendimento**. Depois que a V4 entrou também no processo comercial, as vendas vindas dos anúncios passaram de **2 para 14**, e cada R$ 1 investido em mídia passou a voltar como **R$ 47**.",
       desafio="O diagnóstico mostrou que o gargalo estava no comercial: só 1% a 2% dos contatos fechavam, cerca de 60% se perdiam, os consultores demoravam a responder e o CRM era desorganizado, sem dados de venda para orientar as campanhas. Faltavam um processo de atendimento, um pré-vendedor para o primeiro contato e o uso disciplinado do CRM pelos projetistas.",
       feito=["**Criativo como filtro:** anúncios com ofertas e a mensagem explícita de móveis planejados, para atrair quem já quer planejar a casa e afastar curiosos. Vídeos de projetos entregues reforçavam a qualificação.",
              "Funil organizado e simplificado no CRM, com aviso automático de lead novo para o time.",
              "Proposta de um pré-vendedor (SDR) para responder rápido e qualificar o primeiro contato.",
              "Análise do CRM junto com a loja em todas as reuniões de acompanhamento."],
       nota=None),
  dict(slug="labteste", nome="Labteste", regiao="Nordeste", cidade="Caxias (MA)",
       seg="Saúde", seg_curto="Laboratório e clínica médica", segmento="Laboratório de análises clínicas, exames de imagem e consultas médicas",
       canais="Meta Ads e Google Ads", tempo="Mais de 12 meses", unidade="V4 Company Souza Santos & Associados", porte="Média",
       sol=["Mídia paga", "Landing page", "CRM e automação", "Mensuração"],
       roas_antes=None, roas="14,85", roas_n=14.85, roas_antes_n=None, roas_delta=None,
       vendas_antes="120", vendas="540", vendas_antes_n=120, vendas_n=540, vendas_delta="4,5x", vendas_unid="vendas",
       canais_roas=[("Meta Ads", "16,46"), ("Google Ads", "4,3")],
       resumo="O laboratório gastava cerca de R$ 20 mil por mês em outdoor, rádio, panfletos e carro de som sem saber o que voltava. Com a V4, passou a medir cada real investido: as vendas subiram de **120 para 540**, e cada R$ 1 em anúncios passou a voltar como **R$ 14,85**.",
       desafio="O investimento em mídia offline não tinha nenhum retorno mensurável. O objetivo era vender mais consultas médicas, que puxam exames laboratoriais e de imagem com margens de 50% a 60%, e fazer a base de clientes voltar a comprar, com orçamento limitado, sistemas antigos e time pequeno.",
       feito=["**Consulta como porta de entrada:** anúncios e landing page focados em atrair pacientes para consultas médicas, que levam aos exames.",
              "**Conveniência como mensagem:** todo o tratamento, da consulta aos exames, no mesmo lugar.",
              "**Bot de pré-qualificação no CRM**, que distribui os contatos automaticamente pelas cinco etapas do funil. O atendimento ficou mais rápido, e a captação chegou a 400 pacientes por mês."],
       nota=None),
  dict(slug="voce-concursado", nome="Você Concursado", regiao="Centro-Oeste", cidade="Brasília (DF)",
       seg="Educação", seg_curto="Cursos para concursos públicos", segmento="Educação online, com cursos de provas discursivas para concursos públicos",
       canais="Meta Ads e Google Ads", tempo="6 meses", unidade="V4 Company Fontanella & Associados", porte="Pequena",
       sol=["Mídia paga", "Conteúdo e iscas", "CRM e automação", "Inteligência artificial", "WhatsApp e atendimento", "Criativos"],
       roas_antes="2", roas="4,5", roas_n=4.5, roas_antes_n=2, roas_delta="mais que dobrou",
       vendas_antes=None, vendas=None, vendas_delta=None, vendas_unid=None,
       canais_roas=[("Meta Ads", "5,47"), ("Google Ads", "4,12")],
       resumo="Em seis meses, a V4 tirou o curso preparatório da dependência do tráfego orgânico e montou um funil pago que **mais que dobrou o retorno** dos anúncios: de R$ 2 para **R$ 4,50** em vendas para cada R$ 1 investido.",
       desafio="O cliente chegou estagnado, operando com freelancers e sem área de marketing. As vendas dependiam da sazonalidade imprevisível dos editais, e a captação vinha só do orgânico (SEO e YouTube). Faltavam mídia paga, CRM e automações para crescer com previsibilidade.",
       feito=["Captação com materiais gratuitos segmentados por edital, como e-books por bloco do Concurso Nacional Unificado (CNU).",
              "Nutrição dos contatos com CRM automatizado no RD Station.",
              "Qualificação automática por um agente de inteligência artificial no WhatsApp.",
              "Anúncios apoiados na autoridade do professor Bruno Marques, com a mensagem de que a prova discursiva é o filtro que elimina a maioria dos candidatos. Posts em formato de manchete de telejornal no Instagram tiveram as maiores taxas de clique."],
       nota=None),
  dict(slug="techmax-solar", nome="Techmax Solar", regiao="Centro-Oeste", cidade="Cuiabá (MT)",
       seg="Energia", seg_curto="Energia solar", segmento="Energia solar, com vendas por inside sales",
       canais="Google Ads e Meta Ads", tempo=None, unidade="V4 Company Colli & Associados", porte="Média",
       sol=["Mídia paga"],
       roas_antes="20", roas="31", roas_n=31, roas_antes_n=20, roas_delta="+55%",
       vendas_antes=None, vendas=None, vendas_delta=None, vendas_unid=None, canais_roas=None,
       resumo="A empresa de energia solar aumentou em **55% o retorno** dos anúncios: cada R$ 1 investido em mídia passou a voltar como **R$ 31 em vendas**, contra R$ 20 antes.",
       desafio="A empresa dependia de contatos captados por formulários no Google e no Meta para abastecer o time comercial. Boa parte deles não tinha perfil de compra, e o volume ainda não bastava para ocupar a capacidade de vendas. O retorno da mídia vinha caindo em relação às metas mínimas do negócio, o que tirava previsibilidade e travava a decisão de investir mais.",
       feito=[], nota=None),
  dict(slug="odontocop-paraiso", nome="Odontocop Paraíso", regiao="Sudeste", cidade="São Sebastião do Paraíso (MG)",
       seg="Saúde", seg_curto="Clínica odontológica", segmento="Clínica odontológica, negócio local",
       canais="Meta Ads e Google Ads", tempo="1 mês", unidade="V4 Placeres & Co.", porte="Pequena",
       sol=["Mídia paga", "Criativos"],
       roas_antes=None, roas="5,53", roas_n=5.53, roas_antes_n=None, roas_delta=None,
       vendas_antes="8", vendas="14", vendas_antes_n=8, vendas_n=14, vendas_delta="+75%", vendas_unid="procedimentos vendidos pelos anúncios",
       canais_roas=None,
       resumo="Em um mês, a clínica odontológica passou de **8 para 14 procedimentos** vendidos pelos anúncios, e cada R$ 1 investido voltou como **R$ 5,53** em vendas.",
       desafio="A clínica tinha alta rotatividade de funcionários, e o time comercial não fazia follow-up nem conseguia informar quais contatos fechavam, o que dificultava medir as vendas vindas dos anúncios. Também não conseguia vender procedimentos de valor mais alto. O time era pequeno e o orçamento, limitado.",
       feito=["Verba redistribuída para os conjuntos de anúncios com melhor desempenho.",
              "Criativos de baixo desempenho substituídos pela promoção do mês e por peças de autoridade, em Reels, vídeo curto e imagem.",
              "**Vídeos mostrando a clínica:** numa cidade de médio porte, as pessoas confiam mais quando reconhecem onde o consultório fica."],
       nota=None),
  dict(slug="vale-geely", nome="Valec Geely", regiao="Sudeste", cidade="Jundiaí e Sorocaba (SP)",
       seg="Automotivo", seg_curto="Concessionária de carros", segmento="Concessionária de carros da marca Geely",
       canais="Meta Ads e Google Ads", tempo="1 mês", unidade="Carvalho & Co", porte="Grande",
       sol=["Mídia paga", "Criativos"],
       roas_antes=None, roas="181", roas_n=181, roas_antes_n=None, roas_delta=None,
       vendas_antes=None, vendas=None, vendas_delta=None, vendas_unid=None,
       canais_roas=[("Meta Ads", "233"), ("Google Ads", "92")],
       resumo="A concessionária usou a estreia da Geely como patrocinadora do BBB 26, anunciada em fevereiro de 2026 (Meio & Mensagem), como gancho para seus anúncios locais. Em um mês, cada R$ 1 investido voltou como **R$ 181 em vendas** de carros.",
       desafio="Havia campanhas ativas e demanda por mais contatos, mas o funil era pouco eficiente: parte dos interessados não avançava para a negociação, e o time comercial tinha dificuldade para transformar oportunidades em vendas.",
       feito=["Em vez de só campanhas tradicionais de veículos, peças que ligavam a presença da Geely no BBB às ofertas da concessionária.",
              "Tom direto e comercial, falando com quem já pensava em trocar ou comprar carro, com condições atrativas."],
       nota="Como cada carro vale mais de R$ 100 mil, poucas vendas cobrem muitas vezes o investimento. A exposição no BBB foi paga pela montadora; a concessionária investiu apenas em anúncios locais."),
  dict(slug="armazem-tio-joao", nome="Armazém Tio João", regiao="Sul", cidade="Porto Alegre (RS)",
       seg="E-commerce", seg_curto="E-commerce", segmento="E-commerce",
       canais=None, tempo="3 meses", unidade="Carvalho & Co", porte="Pequena",
       sol=["Mídia paga"],
       roas_antes="3,1", roas="8,48", roas_n=8.48, roas_antes_n=3.1, roas_delta=None,
       vendas_antes="11", vendas="34", vendas_antes_n=11, vendas_n=34, vendas_delta="3,1x", vendas_unid="vendas da loja virtual",
       canais_roas=None,
       resumo="Em três meses com a V4, a loja virtual **triplicou as vendas**, de 11 para 34, e cada R$ 1 investido em anúncios passou a voltar como **R$ 8,48** em vendas, contra R$ 3,10 antes.",
       desafio=None, feito=[], nota=None),
  dict(slug="taurus-logistica", nome="Taurus Logística", regiao="Sul", cidade="Catanduvas (SC)",
       seg="B2B e indústria", seg_curto="Distribuição de pellets", segmento="B2B, compra e distribuição de pellets",
       canais="Google Ads (busca)", tempo="3 meses", unidade="V4 Company Ames & Co", porte="Média",
       sol=["Mídia paga", "WhatsApp e atendimento", "Processo comercial", "Criativos"],
       roas_antes=None, roas="14,8", roas_n=14.8, roas_antes_n=None, roas_delta=None,
       vendas_antes="0", vendas="5", vendas_antes_n=0, vendas_n=5, vendas_delta=None, vendas_unid="vendas vindas do Google",
       canais_roas=None,
       resumo="A distribuidora de pellets trocou o chatbot de pré-qualificação por contato direto no WhatsApp e, em três meses, passou de nenhuma venda vinda do Google para **cinco**. Cada R$ 1 investido voltou como **R$ 14,80**.",
       desafio="Quem chegava à página da empresa vinha de buscas específicas, já com alta intenção de compra. Mesmo assim, precisava passar por um robô de pré-qualificação antes de falar com o comercial. A hipótese era que essa etapa criava atrito e desperdiçava uma demanda que já chegava qualificada.",
       feito=["Nas páginas das campanhas de busca, o chatbot deu lugar ao contato direto pelo WhatsApp.",
              "A qualificação passou para o atendimento comercial, já na conversa.",
              "Anúncios consultivos sobre aplicações do produto, eficiência, pronta-entrega e frota própria, com chamadas como \"Solicite um orçamento\"."],
       nota=None),
]
for c in CASES:
    c.setdefault("vendas_antes_n", None); c.setdefault("vendas_n", None)
MAX_ROAS = max(c["roas_n"] for c in CASES)

# ---------------------------------------------------------------- utilitários
def esc(s): return html.escape(s, quote=False).replace("R$ ", "R$\u00a0")  # "R$" nunca separado do número
def attr(s): return html.escape(s, quote=True)

def nw(s):
    """Regra V4: nunca palavra viúva. Cola as duas últimas palavras com espaço fixo."""
    s = s.rstrip()
    i = s.rfind(" ")
    return s if i <= 0 else s[:i] + " " + s[i + 1:]

def rich(s):
    """Texto do briefing → HTML: **negrito** e *destaque* (gradiente V4). Escapa e evita viúva."""
    s = esc(nw(s))
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r'<span class="v4-destaque">\1</span>', s)
    return s

def plain(s): return re.sub(r"\*+", "", s)

def norm(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower()

def pct(a, b): return f"{max(a / b * 100, 0):.1f}%"

LOGO = '''<svg class="v4-header-mark" viewBox="0 0 633 641" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M587.029 106.533C587.029 188.869 587.029 271.204 587.029 353.54H585.8C561.222 353.54 537.874 353.54 513.296 353.54C510.838 353.54 509.609 353.54 509.609 349.853V348.625C509.609 269.976 509.609 191.327 509.609 113.906C509.609 112.678 509.609 111.449 509.609 110.22C509.609 104.075 505.922 100.389 499.778 100.389C475.2 100.389 450.622 100.389 424.816 100.389C421.129 100.389 419.9 101.617 417.442 104.075C403.924 117.593 390.407 131.111 376.889 144.629C308.071 213.447 239.253 282.264 170.435 351.082C166.748 354.769 165.52 358.456 165.52 363.371C165.52 379.347 165.52 395.322 165.52 412.527C165.52 422.358 165.52 430.96 165.52 440.791C165.52 444.478 166.748 445.707 170.435 445.707C171.664 445.707 171.664 445.707 172.893 445.707C255.229 445.707 337.564 445.707 419.9 445.707C421.129 445.707 422.358 445.707 423.587 445.707C423.587 446.936 423.587 448.165 423.587 448.165C423.587 473.971 423.587 499.778 423.587 525.585C423.587 529.272 423.587 529.272 427.273 529.272C453.08 529.272 480.116 528.043 505.922 528.043C509.609 528.043 509.609 528.043 509.609 524.356C509.609 499.778 509.609 475.2 508.38 450.623C508.38 446.936 508.38 445.707 513.296 445.707C534.187 445.707 555.078 445.707 574.74 445.707C579.656 445.707 583.343 445.707 588.258 445.707C588.258 475.2 588.258 504.694 588.258 534.187C588.258 536.645 587.029 540.332 587.029 542.789C582.114 572.283 555.078 594.403 525.585 594.403C386.72 594.403 249.084 594.403 110.219 594.403C104.075 594.403 96.7017 593.174 90.5572 590.716C64.7505 582.114 47.546 557.536 47.546 529.272C47.546 492.405 47.546 456.767 47.546 419.9C46.3171 316.673 46.3171 214.675 46.3171 111.449C46.3171 108.991 46.3171 105.304 46.3171 102.846C50.0038 75.8108 69.6661 54.9196 95.4728 48.7752C99.1595 47.5463 102.846 47.5463 106.533 46.3174C106.533 47.5463 106.533 48.7752 106.533 50.0041C106.533 77.0397 106.533 104.075 106.533 132.34C106.533 182.724 106.533 234.338 106.533 284.722C106.533 287.18 107.762 289.638 110.219 292.096C123.737 304.385 136.026 317.902 149.544 331.42C153.231 335.107 153.231 335.107 156.917 331.42C203.615 284.722 250.313 238.024 298.24 191.327C327.733 161.833 355.998 132.34 385.491 102.846C386.72 101.617 386.72 100.389 387.949 99.1597C385.491 99.1597 384.262 99.1597 383.033 99.1597C359.684 99.1597 336.335 99.1597 312.986 99.1597C310.529 99.1597 308.071 100.389 306.842 101.617C298.24 106.533 292.095 113.906 285.951 120.051C246.626 159.375 207.302 198.7 167.977 238.024C166.748 239.253 166.748 239.253 165.52 240.482C165.52 236.796 164.291 234.338 164.291 231.88C164.291 198.7 164.291 165.52 164.291 132.34C164.291 110.22 164.291 89.3286 163.062 67.2085C163.062 61.0641 163.062 54.9196 163.062 48.7752C164.291 47.5463 164.291 46.3174 166.748 46.3174H167.977C285.951 46.3174 402.696 46.3174 520.669 46.3174C524.356 46.3174 528.042 46.3174 531.729 47.5463C557.536 51.2329 578.427 69.6663 584.571 94.2441C585.8 97.9308 585.8 102.846 587.029 106.533Z" fill="currentColor"/><path d="M423.587 353.54C379.347 353.54 335.107 353.54 290.867 353.54C292.096 349.853 417.442 224.506 424.816 220.819C423.587 265.06 423.587 309.3 423.587 353.54Z" fill="currentColor"/></svg>'''

I_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>'
I_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
I_CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
I_CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
I_LINK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.07 0l3-3a5 5 0 0 0-7.07-7.07l-1 1"/><path d="M14 11a5 5 0 0 0-7.07 0l-3 3a5 5 0 0 0 7.07 7.07l1-1"/></svg>'
I_PRINT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><path d="M7 14h10v7H7z"/></svg>'
I_FUNNEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 5h18l-7 8.5V19l-4 2v-7.5z"/></svg>'
I_EXPAND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>'
I_PAUSE ='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>'

SPEED = '<div class="v4-speedlines" aria-hidden="true">' + "<i></i>" * 22 + "</div>"
MOTION_BTN = f'<button class="motion-toggle" type="button" data-motion-toggle>{I_PAUSE}<span>Pausar animações</span></button>'

def head(title, desc, depth):
    p = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{attr(desc)}">
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="{p}assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap">
<link rel="stylesheet" href="{p}assets/acervo.css">
<script>document.documentElement.classList.add('js')</script>
<script type="module">if(!Object.hasOwn(HTMLElement.prototype,'popover')){{import('https://unpkg.com/@oddbird/popover-polyfill@latest/dist/popover.min.js')}}</script>
</head>
'''

def header(depth, links):
    p = "../" * depth
    return f'''<header class="v4-header" aria-label="V4 Company">
  <a class="v4-header-logo" href="{p}index.html" aria-label="Acervo de cases V4, início">{LOGO}</a>
  <span class="v4-header-line" aria-hidden="true"></span>
  <span class="v4-header-space" aria-hidden="true"></span>
</header>
'''

def footer(depth):
    p = "../" * depth
    return f'''<footer class="footer">
  <div class="container">
    <a class="footer-brand" href="{p}index.html" aria-label="Acervo de cases V4, início">{LOGO}</a>
    <span class="footer-copy">© 2026 V4 Company</span>
  </div>
</footer>
<div class="toast" role="status" aria-live="polite" data-toast></div>
<script src="{p}assets/acervo.js" defer></script>
</body>
</html>
'''

def section_head(label, h2, text=None, extra="", center=False):
    t = f'<p class="t-para">{rich(text)}</p>' if text else ""
    return f'''<div class="section-head{" section-head--center" if center else ""}">
      <div class="section-head-text">
        <p class="t-label label" data-scramble>{esc(label)}</p>
        <h2 class="t-h2 split">{rich(h2)}</h2>
        {t}
      </div>{extra}
    </div>'''

def roas_before_html(c, cls="before"):
    if not c["roas_antes"]: return ""
    return f'<span class="{cls}">{esc(c["roas_antes"])} {I_ARROW}</span>'

def vendas_txt(c):
    if c["vendas"] is None: return ""
    return f'Vendas: de {c["vendas_antes"]} para {c["vendas"]}'

# ---------------------------------------------------------------- home
def cover_photo(c):
    """foto do topo do case como fundo da caixa do ROAS no card da home (versão pequena)"""
    f = FOTOS.get(c["slug"])
    if not f: return ""
    b = "assets/img/" + f["f"] + "-" + str(f["s"])
    pos = f.get("card_pos") or f.get("pos", "50% 50%")
    # direto no style (não em variável CSS): assim o caminho é lido a partir da página
    return (f' style="background-image:linear-gradient(180deg,#2800004d 0%,#280000b3 55%,#280000e6 100%),'
            f'image-set(url(\'{b}.avif\') type(\'image/avif\'),url(\'{b}.webp\') type(\'image/webp\'));'
            f'background-position:0 0,{pos}"')

def card(c, i):
    tags = [s for s in c["sol"] if s != "Mídia paga"][:3] or ["Mídia paga"]
    search = norm(" ".join([c["nome"], c["cidade"], c["regiao"], c["seg"], c["seg_curto"], c["segmento"],
                            " ".join(c["sol"]), c["canais"] or "", c["unidade"], plain(c["resumo"])]))
    tags_html = "".join(f'<span class="pill-tag pill-tag--soft">{esc(t)}</span>' for t in tags)
    return f'''<a class="case-card rise" href="cases/{c["slug"]}.html" style="--d:{(i % 3) * 0.12:.2f}s"
   data-seg="{attr(c["seg"])}" data-sol="{attr("|".join(c["sol"]))}" data-porte="{attr(c["porte"])}"
   data-roas="{c["roas_n"]}" data-order="{i}" data-name="{attr(c["nome"])}" data-city="{attr(c["cidade"])}" data-segtxt="{attr(c["seg_curto"])}"
   data-search="{attr(search)}">
  <div class="cc-cover{" cc-cover--photo" if c["slug"] in FOTOS else ""}"{cover_photo(c)}>
    <div class="cc-top"><span class="pill-tag">{esc(c["regiao"])}</span><span class="pill-tag pill-tag--soft">{esc(c["seg"])}</span></div>
    <div class="cc-metric">
      <span class="k">ROAS{" · antes e depois" if c["roas_antes"] else ""}</span>
      <span class="v">{roas_before_html(c)}<span class="after v4-destaque">{esc(c["roas"])}</span></span>
      {f'<span class="sub">{esc(vendas_txt(c))}</span>' if vendas_txt(c) else ""}
    </div>
  </div>
  <div class="cc-body">
    <div class="cc-head"><div><h3 class="t-h5">{esc(c["nome"])}</h3><p class="cc-loc">{esc(c["cidade"])} · {esc(nw(c["seg_curto"]))}</p></div><span class="arrow">{I_ARROW}</span></div>
    <div class="cc-tags">{tags_html}</div>
  </div>
</a>'''

def filter_group(key, title, values):
    opts = "".join(
        f'<label class="opt"><input type="checkbox" name="{key}" value="{attr(v)}"><span>{esc(v)}</span><span class="n" data-n></span></label>'
        for v in values)
    return f'''<button class="filter-btn" type="button" popovertarget="fp-{key}" data-filter-btn="{key}">{esc(title)}<span class="count" data-count></span>{I_CHEV}</button>
      <div class="filter-panel" id="fp-{key}" popover="auto" data-filter-panel="{key}" role="group" aria-label="{attr(title)}">
        <div class="filter-panel-title"><span>{esc(title)}</span><button type="button" data-clear-group="{key}">Limpar</button></div>
        {opts}
      </div>'''

def build_home():
    ordem = sorted(CASES, key=lambda c: -c["roas_n"])
    destaques = ordem[:3]
    caps = {
        "vale-geely": "Cada R$ 1 investido voltou como R$ 181 em vendas de carros, em um mês.",
        "chamas-pizzaria": "Cada R$ 1 investido em anúncios passou a voltar como R$ 66 em vendas.",
        "italinea-casa-forte": "Vendas vindas dos anúncios de 2 para 14, e R$ 47 de volta para cada R$ 1 em mídia.",
    }
    hl = ""
    for i, c in enumerate(destaques):
        hl += f'''<a class="hl-card rise" href="cases/{c["slug"]}.html" style="--d:{i * 0.12:.2f}s">
        <div class="hl-top"><span class="pill-tag">{esc(c["regiao"])} · {esc(c["cidade"])}</span><span class="t-label muted">ROAS</span></div>
        <div class="hl-num"><span class="big v4-destaque">{esc(c["roas"])}</span><p class="cap t-reg-l">{esc(nw(caps.get(c["slug"], "")))}</p></div>
        <div class="hl-foot"><div><h3 class="t-h5">{esc(c["nome"])}</h3><p class="t-reg-m muted">{esc(c["seg_curto"])}</p></div><span class="arrow">{I_ARROW}</span></div>
      </a>'''

    ticker_items = "".join(f'<a href="cases/{c["slug"]}.html" tabindex="-1">{esc(c["nome"])} <b>ROAS {esc(c["roas"])}</b></a>' for c in CASES)
    rank = ""
    for i, c in enumerate(ordem):
        rank += f'''<a class="rk-row" href="cases/{c["slug"]}.html">
        <span class="rk-pos">{i + 1:02d}</span>
        <span class="rk-name"><b>{esc(c["nome"])}</b><span>{esc(c["seg_curto"])} · {esc(c["cidade"])}</span></span>
        <span class="rk-bar" aria-hidden="true"><i style="--w:{pct(c["roas_n"], MAX_ROAS)};--d:{i * 0.06:.2f}s"></i></span>
        <span class="rk-val">{esc(c["roas"])}</span>
      </a>'''

    cards = "\n".join(card(c, i) for i, c in enumerate(CASES))
    quick = [("Saúde", "seg"), ("E-commerce", "seg"), ("WhatsApp e atendimento", "sol"), ("CRM e automação", "sol")]
    quick_html = "".join(f'<button class="opt opt--btn" type="button" data-quick="{k}:{attr(v)}"><span>{esc(v)}</span><span class="n">{"Segmento" if k == "seg" else "Solução"}</span></button>' for v, k in quick)
    h1 = "Os resultados da V4, prontos para mostrar."

    page = head("Acervo de cases · V4 Company",
                "Central de cases da V4 Company: busque e filtre por segmento, solução e porte e abra cada case completo.", 0)
    page += '<body>\n<a class="sr-only" href="#cases">Pular para os cases</a>\n'
    page += header(0, [("Cases", "#cases"), ("Ranking", "#ranking")])
    page += f'''<main>
<section class="hero hero--home on-grad" id="topo" data-hero>
  {SPEED}
  <div class="container">
    <div class="hero-head">
      <p class="t-label label fade-up" style="--d:.5s">Acervo de cases · V4 Company</p>
      <h1 class="t-h1 split v4-glitch" data-text="{attr(nw(h1))}" data-start=".9">{esc(nw(h1))}</h1>
      <p class="t-para split" data-start=".8" data-stagger=".05">{esc(nw("Busque por cliente, segmento, cidade ou solução e abra o case completo para mostrar o que a V4 fez por cada marca."))}</p>
    </div>
    <form class="search fade-up" style="--d:1s" role="search" action="#cases" data-search-form>
      <label class="sr-only" for="q">Buscar cases</label>
      <div class="search-field">
        <input class="search-input" id="q" name="q" type="search" autocomplete="off" spellcheck="false"
          placeholder="Cliente, segmento ou cidade"
          role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="q-list" data-search-input>
        <button class="search-clear" type="button" aria-label="Limpar busca" data-search-clear>{I_CLOSE}</button>
        <button class="icon-btn icon-btn--soft" type="button" popovertarget="quick-panel" aria-label="Atalhos de filtro">{I_FUNNEL}</button>
        <button class="icon-btn icon-btn--cta" type="submit" aria-label="Buscar">{I_SEARCH}</button>
      </div>
      <ul class="search-suggest" id="q-list" role="listbox" aria-label="Sugestões de cases" hidden></ul>
      <div class="filter-panel quick-panel" id="quick-panel" popover="auto" aria-label="Atalhos de filtro">
        <div class="filter-panel-title"><span>Atalhos</span></div>
        {quick_html}
        <a class="opt opt--all" href="#cases" data-quick-all><span>Ver todos os filtros</span>{I_ARROW}</a>
      </div>
    </form>
  </div>
  <div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker_items}{ticker_items}</div></div>
</section>

<section class="section" id="cases">
  <div class="container">
    {section_head("Acervo completo", "Encontre o case *certo* para cada conversa", center=True)}
    <div class="filters" data-filters>
      <label class="filters-search"><span class="sr-only">Buscar nos cases</span>{I_SEARCH}<input type="search" placeholder="Buscar" autocomplete="off" data-search-mirror></label>
      {filter_group("segmento", "Segmento", SEGMENTOS)}
      {filter_group("solucao", "Solução", SOLUCOES)}
      {filter_group("porte", "Porte", PORTES)}
      <label class="filters-sort">Ordenar
        <select data-sort><option value="regiao">Por região</option><option value="roas">Maior ROAS</option><option value="nome">Nome (A–Z)</option></select>
      </label>
    </div>
    <div class="active-filters" data-active></div>
    <p class="sr-only" aria-live="polite" data-count-label><b>{len(CASES)}</b> cases</p>
    <div class="grid" data-grid>
{cards}
    </div>
    <div class="empty" data-empty>
      <p class="t-h5">{esc(nw("Nenhum case com esses filtros."))}</p>
      <p class="t-reg-l muted">{esc(nw("Tente outra palavra ou limpe os filtros para ver o acervo completo."))}</p>
      <button class="btn btn--dark" type="button" data-clear-all>Limpar filtros</button>
    </div>
  </div>
</section>

<section class="section" id="ranking">
  <div class="container">
    {section_head("Comparativo", "Quanto volta para cada *R$ 1* investido", "ROAS de todos os cases do acervo, do maior para o menor.")}
    <div class="ranking" data-reveal>{rank}</div>
    <p class="rk-note">{esc(nw("ROAS é a receita em vendas dividida pelo investimento em anúncios. Um ROAS de 14,85 significa R$ 14,85 em vendas para cada R$ 1 investido em mídia."))}</p>
  </div>
</section>
</main>
'''
    page += footer(0)
    with open(os.path.join(RAIZ, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)

# ---------------------------------------------------------------- página do case
def bars(before_n, after_n, before, after, unit=""):
    top = max(before_n, after_n) or 1
    return f'''<div class="bars" data-reveal>
          <div class="bar bar--before"><span>Antes</span><span class="track"><i style="--w:{pct(before_n, top)}"></i></span><span class="num">{esc(before)}{unit}</span></div>
          <div class="bar bar--after"><span>Depois</span><span class="track"><i style="--w:{pct(after_n, top)}"></i></span><span class="num">{esc(after)}{unit}</span></div>
        </div>'''

# crescimento do ROAS: o que o briefing diz (21x, +55%) ou a razão exata depois/antes
# foto de fundo do topo (assets/img/<nome>-1400|2400.avif|webp)
# fit=True: o JS encaixa o carro no centro do medidor; sem fit, a foto só cobre o topo
FOTOS = {"vale-geely": dict(f="valec-geely", l=2400, s=1400, fit=True),
         "ortho-life": dict(f="ortho-life", l=1525, s=1000, pos="62% 30%"),
         "chamas-pizzaria": dict(f="chamas-pizzaria", l=1672, s=1000, pos="50% 45%",
                                 fit=dict(ar=1672/941, w=.37, y=.5)),
         "armazem-tio-joao": dict(f="armazem-tio-joao", l=1785, s=1000, pos="62% 60%",
                                  fit=dict(ar=1785/782, w=.35, y=.59, x=.615)),
         "italinea-casa-forte": dict(f="italinea-casa-forte", l=1535, s=1000, pos="50% 40%", card_pos="65% 40%",
                                     fit=dict(ar=1535/1024, w=.3, y=.5, x=.6)),
         "labteste": dict(f="labteste", l=1448, s=1000, pos="50% 30%",
                          fit=dict(ar=1448/1086, w=.35, y=.51, x=.5)),
         "voce-concursado": dict(f="voce-concursado", l=1849, s=1000, pos="50% 40%", card_pos="75% 15%",
                                 fit=dict(ar=1849/1429, w=.5, y=.5, x=.65)),
         "techmax-solar": dict(f="techmax-solar", l=1610, s=1000, pos="60% 40%", card_pos="60% 30%"),
         "odontocop-paraiso": dict(f="odontocop-paraiso", l=1920, s=1000, pos="50% 30%", card_pos="60% 30%",
                                   fit=dict(ar=1920/1086, w=.4, y=.4, x=.45)),
         "taurus-logistica": dict(f="taurus-logistica", l=1920, s=1000, pos="50% 50%",
                                  fit=dict(ar=1920/1080, w=.6, y=.5, x=.5))}

def hero_photo(c):
    f = FOTOS.get(c["slug"])
    if not f: return ""
    b = "../assets/img/" + f["f"]
    def iset(w): return f"image-set(url('{b}-{w}.avif') type('image/avif'),url('{b}-{w}.webp') type('image/webp'))"
    ft = f.get("fit")
    fit = ""
    if ft:
        fit = ' data-fit="gauge"'
        if isinstance(ft, dict): fit += f' data-ar="{ft["ar"]:.4f}" data-w="{ft["w"]}" data-y="{ft["y"]}" data-x="{ft.get("x", .5)}"'
    pos = f";background-position:{f['pos']}" if f.get("pos") else ""
    return (f'<div class="hero-photo" aria-hidden="true"{fit} style="--img-l:{iset(f["l"])};--img-s:{iset(f["s"])}{pos}"></div>\n  '
            f'<link rel="preload" as="image" href="{b}-{f["l"]}.avif" type="image/avif" fetchpriority="high">\n  ')

# "O que a V4 fez" em versão curta para o cartão do topo (resumo dos passos do briefing)
FEITO_CURTO = {
    "ortho-life": ["WhatsApp como porta de entrada dos anúncios", "Google e Meta para gerar e reimpactar demanda", "Nova landing page com teste de três versões"],
    "chamas-pizzaria": ["Testes contínuos de criativos", "Mensagens diretas levando à página de pedidos", "Medição do desempenho de cada campanha"],
    "italinea-casa-forte": ["Criativos que filtram curiosos", "Funil no CRM com aviso automático de lead novo", "Pré-vendedor para responder rápido"],
    "labteste": ["Anúncios e landing page focados em consultas", "Conveniência como mensagem principal", "Bot de pré-qualificação no CRM"],
    "voce-concursado": ["Materiais gratuitos por edital para captar contatos", "Nutrição com CRM automatizado no RD Station", "Agente de IA qualificando no WhatsApp"],
    "techmax-solar": ["Mídia paga no Google Ads e no Meta Ads"],
    "odontocop-paraiso": ["Verba nos anúncios de melhor desempenho", "Criativos com a promoção do mês e peças de autoridade", "Vídeos mostrando a clínica"],
    "vale-geely": ["Anúncios ligando a Geely no BBB às ofertas da loja", "Tom direto para quem já pensava em trocar de carro"],
    "armazem-tio-joao": ["Mídia paga para a loja virtual"],
    "taurus-logistica": ["WhatsApp no lugar do chatbot", "Qualificação feita já na conversa", "Anúncios de busca com tom consultivo"],
}

CRESC = {"ortho-life": "21x", "voce-concursado": "2,25x", "techmax-solar": "+55%", "armazem-tio-joao": "2,7x"}

def canais_curto(s):
    if not s: return None
    g, m = "Google" in s, "Meta" in s
    return "Google + Meta" if g and m else ("Meta Ads" if m else ("Google Ads" if g else s))

def gauge(c):
    """Medidor HUD (SVG): arco externo = ROAS depois; arco interno = ROAS antes na mesma escala."""
    import math
    cx = cy = 240
    ticks = []
    for i in range(61):
        a = math.radians(135 + i * 270 / 60)
        r1, r2 = (204, 222) if i % 5 == 0 else (212, 220)
        ticks.append(f"M{cx + r1 * math.cos(a):.1f} {cy + r1 * math.sin(a):.1f}L{cx + r2 * math.cos(a):.1f} {cy + r2 * math.sin(a):.1f}")
    C1, C2 = 2 * math.pi * 176, 2 * math.pi * 148
    A1, A2 = C1 * .75, C2 * .75
    inner = ""
    if c["roas_antes_n"]:
        f = c["roas_antes_n"] / c["roas_n"]
        inner = f'''<circle class="g-track" cx="240" cy="240" r="148" stroke-dasharray="{A2:.1f} {C2:.1f}" transform="rotate(135 240 240)"/>
      <circle class="g-arc g-arc--antes" cx="240" cy="240" r="148" stroke-dasharray="{A2:.1f} {C2:.1f}" style="--len:{A2:.1f};--end:{A2 * (1 - f):.1f}" transform="rotate(135 240 240)"/>'''
    legend = (f'<span><i class="dot dot--antes"></i>Antes {esc(c["roas_antes"])}</span><span><i class="dot"></i>Depois {esc(c["roas"])}</span>'
              if c["roas_antes"] else '<span><i class="dot"></i>ROAS do case</span>')
    dec = len(c["roas"].split(",")[1]) if "," in c["roas"] else 0
    return f'''<div class="gauge" data-reveal aria-label="ROAS {attr(c["roas"])}">
    <div class="radar" aria-hidden="true"></div>
    <svg class="gauge-svg" viewBox="0 0 480 480" aria-hidden="true">
      <defs><linearGradient id="g-grad" gradientUnits="userSpaceOnUse" x1="64" y1="240" x2="416" y2="240" gradientTransform="rotate(-135 240 240)">
        <stop offset="0" stop-color="#0e8420"/><stop offset=".5" stop-color="#1fa83a"/><stop offset="1" stop-color="#4fd36b"/></linearGradient></defs>
      <circle class="g-frame" cx="240" cy="240" r="234"/>
      <path class="g-ticks" d="{' '.join(ticks)}"/>
      <g class="g-spin"><circle class="g-dash" cx="240" cy="240" r="194"/><circle class="g-orbit" cx="240" cy="46" r="3.5"/></g>
      <circle class="g-track" cx="240" cy="240" r="176" stroke-dasharray="{A1:.1f} {C1:.1f}" transform="rotate(135 240 240)"/>
      <circle class="g-arc" cx="240" cy="240" r="176" stroke-dasharray="{A1:.1f} {C1:.1f}" style="--len:{A1:.1f};--end:0" transform="rotate(135 240 240)"/>
      {inner}
    </svg>
    <div class="gauge-center">
      <span class="k">ROAS</span>
      <span class="v" data-count="{c["roas_n"]}" data-from="{c["roas_antes_n"] or 0}" data-dec="{dec}">{esc(c["roas"])}</span>
      <span class="cap">{esc(nw("em vendas para cada R$ 1 investido"))}</span>
    </div>
    <div class="gauge-legend">{legend}</div>
  </div>'''

def strip_cells(c):
    cells = []
    if c["vendas"] is not None:
        sub = c["vendas_unid"] + (f' · {c["vendas_delta"]}' if c["vendas_delta"] else "")
        cells.append(("Vendas", f'{c["vendas_antes"]} → {c["vendas"]}', sub, True))
    if c["slug"] in CRESC:
        cells.append(("Crescimento do ROAS", CRESC[c["slug"]], f'de {c["roas_antes"]} para {c["roas"]}', True))
    for k, v in (c["canais_roas"] or []):
        cells.append((f"ROAS no {k}", v, "por R$ 1 investido", True))
    if c["tempo"]: cells.append(("Tempo até o resultado", c["tempo"], None, False))
    if canais_curto(c["canais"]): cells.append(("Canais", canais_curto(c["canais"]), None, False))
    cells.append(("Segmento", c["seg_curto"], None, False))
    cells.append(("Região", c["regiao"], c["cidade"], False))
    out = ""
    for i, (k, v, s, num) in enumerate(cells[:4]):
        sub = f'<span class="s">{esc(s)}</span>' if s else ""
        cls = " v--txt" if not num else (" v--range" if "→" in v else "")
        out += f'<div class="cell fade-up" style="--d:{1.3 + i * .08:.2f}s"><span class="k">{esc(k)}</span><span class="v{cls}">{esc(v)}</span>{sub}</div>'
    return out

def build_case(c, idx):
    n = len(CASES)
    prev_c, next_c = CASES[(idx - 1) % n], CASES[(idx + 1) % n]
    roas_cap = f'R$ {c["roas"]} em vendas para cada R$ 1 investido em anúncios'
    if c["roas_delta"]: roas_cap += f' ({c["roas_delta"]})'
    roas_cap += "."
    if c["vendas"] is not None:
        v_cap = f'De {c["vendas_antes"]} para {c["vendas"]} {c["vendas_unid"]}' + (f' ({c["vendas_delta"]})' if c["vendas_delta"] else "") + "."

    facts = [("Segmento", c["segmento"]), ("Canais", c["canais"]), ("Tempo até o resultado", c["tempo"]),
             ("Unidade V4", c["unidade"]), ("Região", f'{c["regiao"]} · {c["cidade"]}')]
    facts_html = "".join(f'<div class="fact"><dt>{esc(k)}</dt><dd>{esc(nw(v))}</dd></div>' for k, v in facts if v)

    nav = [("Acervo", "../index.html#cases")]
    if c["desafio"]: nav.append(("Desafio", "#desafio"))

    desafio = ""
    if c["desafio"]:
        desafio = f'''<section class="section" id="desafio">
  <div class="container split-row">
    <div class="sticky"><p class="t-label label" data-scramble>O desafio</p><h2 class="t-h2 split">{rich("Onde estava o *gargalo*")}</h2></div>
    <div class="challenge-text rise"><p class="t-para-l">{rich(c["desafio"])}</p></div>
  </div>
</section>'''

    feito = ""
    if c["feito"]:
        steps = "".join(f'<li class="step rise" style="--d:{(i % 2) * 0.12:.2f}s"><p>{rich(s)}</p></li>' for i, s in enumerate(c["feito"]))
        feito = f'''<section class="section" id="feito">
  <div class="container">
    {section_head("O que foi feito", "O que a V4 *fez*", f"{len(c['feito'])} frentes de trabalho" + (" que mudaram o resultado." if len(c["feito"]) > 1 else "."))}
    <ol class="steps">{steps}</ol>
  </div>
</section>'''

    # resultado
    roas_block = f'<span class="v v4-destaque">{esc(c["roas"])}</span><p class="cap">{esc(nw(roas_cap))}</p>'
    if c["roas_antes"]:
        roas_block += bars(c["roas_antes_n"], c["roas_n"], c["roas_antes"], c["roas"])
    if c["canais_roas"]:
        roas_block += '<div class="channels">' + "".join(f'<span class="channel">{esc(k)} <b>{esc(v)}</b></span>' for k, v in c["canais_roas"]) + "</div>"
    if c["vendas"] is not None:
        vend_block = f'<span class="v v4-destaque">{esc(c["vendas"])}</span><p class="cap">{esc(nw(v_cap))}</p>'
        vend_block += bars(c["vendas_antes_n"], c["vendas_n"], c["vendas_antes"], c["vendas"])
    else:
        vend_block = ""
    nota = f'<p class="res-note">{rich(c["nota"])}</p>' if c["nota"] else ""
    sols = "".join(f'<span class="pill-tag">{esc(s)}</span>' for s in c["sol"])

    h1 = c["nome"]
    page = head(f'{c["nome"]} · Acervo de cases V4', plain(c["resumo"]), 1)
    page += "<body>\n"
    page += header(1, nav)
    page += f'''<main>
<section class="hero hero--case on-grad{" hero--photo" if c["slug"] in FOTOS else ""}" data-hero>
  {hero_photo(c)}{SPEED}
  <div class="hud-glow" aria-hidden="true"></div>
  <div class="hud-grid" aria-hidden="true"></div>
  <div class="container stage">
    <div class="stage-top fade-up" style="--d:.3s">
      <nav class="crumbs" aria-label="Voltar"><a href="../index.html#cases">{I_BACK}Voltar</a></nav>
    </div>
    <div class="stage-main">
      <div class="stage-text">
        <p class="stage-index fade-up" style="--d:.5s"><span>Case {idx + 1:02d} / {n:02d}</span><span>{esc(c["regiao"])} · {esc(c["cidade"])}</span></p>
        <div class="case-hero-tags fade-up" style="--d:.6s"><span class="tag-glass">{esc(c["seg_curto"])}</span>{"".join(f'<span class="tag-glass">{esc(s)}</span>' for s in c["sol"] if s != "Mídia paga")}</div>
        <h1 class="stage-title split v4-glitch" data-text="{attr(nw(h1))}" data-start=".7">{esc(nw(h1))}</h1>
        <p class="stage-lead split" data-start=".9" data-stagger=".05">{re.sub(r"<b>.*?</b>", lambda m: m.group(0).replace(" ", "\u00a0"), rich(c["resumo"]))}</p>
        <div class="stage-feito fade-up" style="--d:1.1s"><p class="k">O que a V4 fez</p><ol>{"".join(f'<li><span class="n">{i + 1:02d}</span><span>{esc(nw(x))}</span></li>' for i, x in enumerate(FEITO_CURTO.get(c["slug"], [])))}</ol></div>
      </div>
      <div class="stage-visual fade-up" style="--d:.6s">{gauge(c)}</div>
    </div>
    <div class="stage-strip">
      {strip_cells(c)}
    </div>
  </div>
</section>

{desafio}

<section class="section" id="mais">
  <div class="container">
    {section_head("Continue", "Outros *cases*")}
    <div class="case-nav">
      <a class="prev" href="{prev_c["slug"]}.html"><span><span class="dir">Case anterior</span><span class="t-h5">{esc(prev_c["nome"])}</span></span><span class="arrow">{I_ARROW}</span></a>
      <a href="{next_c["slug"]}.html"><span><span class="dir">Próximo case</span><span class="t-h5">{esc(next_c["nome"])}</span></span><span class="arrow">{I_ARROW}</span></a>
    </div>
    <div class="back-row"><a class="btn btn--cta" href="../index.html#cases">Ver todos os cases</a></div>
  </div>
</section>
</main>
'''
    page += footer(1)
    os.makedirs(os.path.join(RAIZ, "cases"), exist_ok=True)
    with open(os.path.join(RAIZ, "cases", c["slug"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)

if __name__ == "__main__":
    build_home()
    for i, c in enumerate(CASES):
        build_case(c, i)
    print(f"ok: index.html + {len(CASES)} páginas em cases/")
