🧹 Data Cleaner API

API simples para limpeza automática de dados em planilhas (CSV e XLSX), com interface web para upload e download do arquivo tratado.
🚀 Funcionalidades
Upload de arquivos .csv e .xlsx
Remoção de:
Linhas duplicadas
Linhas totalmente vazias
Padronização de colunas:
Nomes em minúsculo
Remoção de espaços
Limpeza de strings (remoção de espaços extras)
Preenchimento de valores nulos
Download automático do arquivo limpo
🛠️ Tecnologias utilizadas
Python
FastAPI
Pandas
HTML, CSS e JavaScript (frontend simples)

📁 Estrutura do projeto

project/

│
├── main.py

├── services/

│   └── cleaning.py

├── index.html

⚙️ Como rodar o projeto
1. Clone o repositório
git clone https://github.com/gabrieldev0612-a11y/dataCleaning
3. Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
4. Instale as dependências
pip install fastapi uvicorn pandas python-multipart openpyxl
5. Execute a API
uvicorn main:app --reload
A API estará disponível em:
http://127.0.0.1:8000
Documentação automática:
http://127.0.0.1:8000/docs
6. Execute o frontend
Abra o arquivo:
index.html
no seu navegador.

🔄 Como usar
Acesse a página HTML
Selecione uma planilha (.csv ou .xlsx)
Clique em "Enviar e Limpar"
O arquivo limpo será baixado automaticamente

🧠 Lógica de limpeza
A API aplica as seguintes etapas:
Remoção de duplicatas
Remoção de linhas vazias
Padronização de nomes de colunas
Remoção de espaços em strings
Tratamento de valores nulos

📌 Exemplo de uso

Entrada:

Nome	Idade	Cidade

" João "	20	" SP "

" Maria "	25	" RJ "

Saída:

nome	idade	  cidade

João	20	      SP

Maria	25	      RJ

📈 Possíveis melhorias
Retornar logs de limpeza (quantidade de linhas removidas)
Permitir escolha das transformações
Interface com preview dos dados
Upload múltiplo de arquivos
Deploy da aplicação

👨‍💻 Autor
Gabriel Rodrigues da Silva

📄 Licença
Este projeto é livre para uso e modificação.
