import os
import pandas as pd
import streamlit as st

from services.scholar_service import search_scholar
from services.patents_service import search_patents
from services.pubmed_service import search_pubmed, configure_entrez
from services.db import save_interaction, recent_interactions

st.set_page_config(page_title="Jornada de Inovação em Saúde", page_icon="🧬", layout="wide")

st.title("Jornada Interativa de Desenvolvimento e Inovação 🧪")
st.write("Pesquise um tema e explore artigos científicos (Scholar), patentes (PatentsView) e estudos (PubMed).")

ENTREZ_EMAIL = st.sidebar.text_input("Seu e-mail (PubMed)", value=os.getenv("ENTREZ_EMAIL",""))
if ENTREZ_EMAIL:
    configure_entrez(ENTREZ_EMAIL)
st.sidebar.markdown("Opções de busca")
limit = st.sidebar.slider("Resultados por fonte", 1, 20, 5)

query = st.text_input("Tema / Palavra-chave", help="Ex: 'diabetes tipo 2', 'prótese ortopédica', 'telemedicina'")
run = st.button("Buscar oportunidades")

# Histórico
with st.expander("Ver interações recentes"):
    rec = recent_interactions(10)
    if rec:
        for r in rec:
            st.write(f"- {r.get('timestamp')} | {r.get('query')} | {r.get('results_meta')}")
    else:
        st.caption("Sem histórico disponível.")

if run and query:
    with st.spinner("Consultando fontes..."):
        scholar_res = search_scholar(query, limit=limit)
        patents_res = search_patents(query, limit=limit)
        pubmed_res = search_pubmed(query, limit=limit)

    save_interaction(query, {"scholar": scholar_res, "patents": patents_res, "pubmed": pubmed_res})

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Google Scholar")
        if scholar_res and not scholar_res[0].get("error"):
            df = pd.DataFrame(scholar_res)
            show = df[["title","authors","year","venue","citations","url"]].fillna("")
            st.dataframe(show, use_container_width=True)
        else:
            st.warning(f"Nenhum resultado ou erro: {scholar_res[0].get('error') if scholar_res else 'sem dados'}")

    with col2:
        st.subheader("PatentsView")
        if patents_res and not patents_res[0].get("error"):
            dfp = pd.DataFrame(patents_res)
            showp = dfp[["patent_number","title","date","assignees"]].fillna("")
            st.dataframe(showp, use_container_width=True)
        else:
            st.warning(f"Nenhum resultado ou erro: {patents_res[0].get('error') if patents_res else 'sem dados'}")

    with col3:
        st.subheader("PubMed")
        if pubmed_res and not pubmed_res[0].get("error"):
            dfm = pd.DataFrame(pubmed_res)
            showm = dfm[["title","authors","journal","year","url"]].fillna("")
            st.dataframe(showm, use_container_width=True)
        else:
            st.warning(f"Nenhum resultado ou erro: {pubmed_res[0].get('error') if pubmed_res else 'sem dados'}")

    with st.expander("Detalhes e resumos"):
        st.markdown("### Scholar")
        for r in scholar_res[:limit]:
            if r.get("error"): continue
            st.markdown(f"**{r.get('title')}**")
            st.caption(f"{r.get('authors')} | {r.get('venue')} | {r.get('year')} | Citações: {r.get('citations')}")
            if r.get("abstract"):
                st.write(r["abstract"])
            if r.get("url"):
                st.write(r["url"])
            st.divider()

        st.markdown("### Patentes")
        for r in patents_res[:limit]:
            if r.get("error"): continue
            st.markdown(f"**{r.get('title')}** (#{r.get('patent_number')})")
            st.caption(f"Data: {r.get('date')} | Assignees: {', '.join(r.get('assignees') or [])}")
            if r.get("abstract"):
                st.write(r["abstract"])
            st.divider()

        st.markdown("### PubMed")
        for r in pubmed_res[:limit]:
            if r.get("error"): continue
            st.markdown(f"**{r.get('title')}**")
            st.caption(f"{r.get('authors')} | {r.get('journal')} | {r.get('year')}")
            if r.get("abstract"):
                st.write(r["abstract"])
            if r.get("url"):
                st.write(r["url"])
            st.divider()
else:
    st.caption("Digite um tema e clique em Buscar.")

st.markdown("---")
st.markdown("Dicas: refine o tema com termos específicos (ex.: 'sensor vestível glicose', 'stent bioabsorvível').")