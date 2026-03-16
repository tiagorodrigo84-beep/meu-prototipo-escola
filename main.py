import streamlit as st

# --- BANCO DE DADOS FICTÍCIO (O que estaria na sua planilha) ---
ESCOLAS = [
    {
        "nome": "Colégio Semente Viva",
        "preco": 1800,
        "distancia": 1.5,
        "metodologia": "Alternativa (Waldorf/Montessori/Reggio Emilia)",
        "periodo": ["Meio Período", "Período Integral"],
        "seguranca": ["Agenda Digital", "Contato Presencial"],
        "tags": ["Ampla Área Verde", "Ambiente Acolhedor"],
        "extras": ["Musicalização", "Yoga Kids", "Horta"],
        "pitch": "Focamos no ritmo natural da criança com muito contato com a terra e horta própria."
    },
    {
        "nome": "Instituto Alpha Performance",
        "preco": 2400,
        "distancia": 0.8,
        "metodologia": "Tradicional",
        "periodo": ["Período Integral"],
        "seguranca": ["Câmeras em tempo real", "Agenda Digital"],
        "tags": ["Tecnologia de Ponta", "Segurança Reforçada"],
        "extras": ["Robótica", "Judô", "Inglês Intensivo"],
        "pitch": "Referência em bilinguismo e alta performance acadêmica com monitoramento total."
    },
    {
        "nome": "Escola Cantinho do Saber",
        "preco": 1400,
        "distancia": 3.0,
        "metodologia": "Sociointeracionista/Construtivista",
        "periodo": ["Meio Período"],
        "seguranca": ["Contato Presencial"],
        "tags": ["Ambiente Acolhedor"],
        "extras": ["Ballet", "Futebol"],
        "pitch": "Um espaço familiar e acessível focado na interação social e projetos criativos."
    }
]

# --- INTERFACE DO WEBAPP ---
st.title("🎓 Protótipo: Match Educacional")
st.write("---")

# --- FORMULÁRIO DO PAI ---
st.header("Olá! Vamos encontrar a escola ideal?")
st.subheader("Filtros de Logística")

nome_crianca = st.text_input("Qual o nome do seu pequeno(a)?")
periodo_desejado = st.selectbox("Em qual período ele(a) ficará na escola?", 
                               ["Meio Período", "Período Integral", "Ainda estou decidindo", "Tanto faz"])

teto_preco = st.slider("Qual sua expectativa de mensalidade (valor máximo)?", 1000, 3000, 2000)

st.write("---")
st.subheader("Cuidado e Pedagogia")

metodologia_pref = st.selectbox("Qual o foco principal da escola na sua visão?", 
                               ["Exploração Livre (Natureza/Criatividade)", 
                                "Preparação Gradual (Letras/Números)", 
                                "Equilíbrio entre ambos",
                                "Ainda estou conhecendo as metodologias"])

seguranca_pref = st.radio("Sobre monitoramento, o que te traz mais paz?", 
                         ["Câmeras em tempo real", "Agenda Digital", "Contato Presencial", "Tanto faz"])

extras_pref = st.multiselect("Selecione atividades extras desejadas:", 
                            ["Judô", "Futebol", "Ballet", "Robótica", "Horta", "Musicalização", "Yoga Kids"])

# --- LÓGICA DO ALGORITMO (BACKEND) ---
if st.button("Gerar Meu Relatório de Match"):
    st.write("---")
    st.header(f"📊 Relatório Personalizado para {nome_crianca}")
    
    resultados = []

    for escola in ESCOLAS:
        score = 0
        avisos = []
        
        # 1. Metodologia (Peso 30)
        if "Exploração" in metodologia_pref and escola["metodologia"] == "Alternativa":
            score += 30
        elif "Preparação" in metodologia_pref and escola["metodologia"] == "Tradicional":
            score += 30
        elif "Equilíbrio" in metodologia_pref:
            score += 25
        elif "conhecendo" in metodologia_pref:
            score += 30 # Neutro para quem não sabe
            
        # 2. Período (Peso 20)
        if periodo_desejado in escola["periodo"] or "decidindo" in periodo_desejado or "Tanto faz" in periodo_desejado:
            score += 20
            
        # 3. Segurança (Peso 15)
        if seguranca_pref in escola["seguranca"] or seguranca_pref == "Tanto faz":
            score += 15
            
        # 4. Extras (Peso 10) - 2 pontos por cada match
        match_extras = set(extras_pref) & set(escola["extras"])
        score += len(match_extras) * 2
        
        # --- FILTROS FLEXÍVEIS (Punição leve no Score) ---
        if escola["preco"] > teto_preco:
            score -= 15
            avisos.append(f"⚠️ R$ {escola['preco']} (Acima do seu teto)")
            
        if escola["distancia"] > 2.0:
            score -= 10
            avisos.append(f"📍 {escola['distancia']}km (Fora do raio de 2km)")

        resultados.append({
            "nome": escola["nome"],
            "score": max(0, score),
            "avisos": avisos,
            "pitch": escola["pitch"],
            "metodologia": escola["metodologia"]
        })

    # Ordenar por Score
    resultados = sorted(resultados, key=lambda x: x['score'], reverse=True)

    # Exibição dos Cards
    for res in resultados:
        with st.container():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.subheader(f"{res['nome']} ({res['score']}% de Match)")
                st.write(f"**Metodologia:** {res['metodologia']}")
                st.write(f"*Por que faz sentido:* {res['pitch']}")
                for aviso in res['avisos']:
                    st.caption(aviso)
            with col2:
                st.button(f"Agendar na {res['nome'].split()[-1]}", key=res['nome'])
            st.write("---")

    st.success("Estes resultados foram baseados nas suas preferências atuais. Deseja refinar alguma busca?")
