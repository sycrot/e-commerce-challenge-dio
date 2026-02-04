# Aplicação de E-Commerce na Nuvem

Esta aplicação é um sistema simples de gerenciamento de produtos para e-commerce, desenvolvido em Python com Streamlit. Ela integra o armazenamento de imagens no Azure Blob Storage e utiliza um banco de dados SQL Server para armazenar os dados dos produtos.

## Funcionalidades

1. **Cadastro de Produtos**:
   - Permite o cadastro de novos produtos com os seguintes campos:
     - Nome do Produto
     - Descrição do Produto
     - Preço do Produto
     - Imagem do Produto (upload de arquivos nos formatos JPG, JPEG ou PNG)
   - A imagem do produto é enviada para o Azure Blob Storage, e a URL pública da imagem é armazenada no banco de dados.

2. **Integração com Azure Blob Storage**:
   - A aplicação utiliza o Azure Blob Storage para armazenar as imagens dos produtos.
   - A função `upload_image_to_blob` realiza o upload da imagem e retorna a URL pública correspondente.

3. **Integração com Banco de Dados SQL Server**:
   - Os dados dos produtos (nome, descrição, preço e URL da imagem) são armazenados em uma tabela no SQL Server.
   - A função `insert_product_to_db` insere os dados no banco de dados.
   - A função `list_products_from_db` recupera todos os produtos cadastrados.

4. **Listagem de Produtos**:
   - Permite visualizar todos os produtos cadastrados, exibindo:
     - Nome do Produto
     - Descrição do Produto
     - Preço do Produto
     - Imagem do Produto (carregada a partir da URL armazenada)

5. **Interface com Streamlit**:
   - A aplicação possui uma interface amigável desenvolvida com Streamlit, onde os usuários podem cadastrar e listar produtos.

6. **Tratamento de Erros**:
   - Mensagens de erro são exibidas caso ocorram problemas ao salvar ou carregar os dados.

## Como Funciona

1. **Variáveis de Ambiente**:
   - A aplicação utiliza variáveis de ambiente para configuração. As variáveis necessárias são:
     - `BLOB_CONNECTION_STRING`: String de conexão para o Azure Blob Storage.
     - `BLOB_CONTAINER_NAME`: Nome do container no Azure Blob Storage.
     - `BLOB_ACCOUNT_NAME`: Nome da conta do Azure Blob Storage.
     - `SQL_SERVER`: Hostname do servidor SQL.
     - `SQL_DATABASE`: Nome do banco de dados SQL.
     - `SQL_USER`: Nome de usuário do SQL Server.
     - `SQL_PASSWORD`: Senha do SQL Server.

2. **Execução**:
   - O usuário pode cadastrar produtos preenchendo os campos e clicando no botão "Cadastrar Produto".
   - Para listar os produtos cadastrados, basta clicar no botão "Carregar Produtos".

## Como Executar

1. Instale as dependências necessárias:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure as variáveis de ambiente em um arquivo `.env`.

3. Execute a aplicação:
   ```bash
   streamlit run main.py
   ```

4. Acesse a aplicação no navegador e comece a gerenciar os produtos.

## Dependências

- Python
- Streamlit
- Azure Storage Blob SDK
- pymssql
- python-dotenv
