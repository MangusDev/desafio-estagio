# Desafio-Estagio
Criar uma Jornada Interativa de Desenvolvimento e Inovação para guiar usuários na exploração de oportunidades tecnológicas — por exemplo:  Usuário insere um tema, recebe sugestões de patentes, artigos, gaps de mercado, visualizações, recomendações.  Linguagem e Interface: Python + Streamlit, hospedagem pública no seu GitHub.

Jornada Interativa de Inovação em Saúde
Aplicativo em Python + Streamlit para buscar artigos, patentes e estudos relevantes na área da saúde, salvando buscas em um banco de dados Supabase.

Como usar
Clone o repositório e acesse a pasta:

text
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repo
Instale as dependências:

text
pip install -r requirements.txt
Configure as variáveis de ambiente (.env ou no ambiente Streamlit Cloud):

text
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_chave_anon
ENTREZ_EMAIL=seu_email@exemplo.com
Crie a tabela no Supabase:

sql
create table interactions (
  id serial primary key,
  query text,
  results_meta jsonb,
  timestamp timestamptz,
  session text
);
Execute o app:

text
streamlit run app.py
Busque temas e visualize os resultados (artigos, patentes, PubMed) direto na tela.

Resultados e buscas ficam salvos no histórico (Supabase).

Não exponha chaves sensíveis.

Para dúvidas ou melhorias, contate o autor ou contribua no GitHub.
