import streamlit as st
from azure.storage.blob import BlobServiceClient
import os
import pymssql
import uuid
import json
from dotenv import load_dotenv
load_dotenv()

blobConnectionString = os.getenv('BLOB_CONNECTION_STRING')
blobContainerName = os.getenv('BLOB_CONTAINER_NAME')
blobAccountName = os.getenv('BLOB_ACCOUNT_NAME')

sqlServer = os.getenv('SQL_SERVER')
sqlDatabase = os.getenv('SQL_DATABASE')
sqlUser = os.getenv('SQL_USER')
sqlPassword = os.getenv('SQL_PASSWORD')

st.title('Cadastro de Produtos')

#formulário de cadastro de produtos
product_name = st.text_input('Nome do Produto')
product_description = st.text_area('Descrição do Produto')
product_price = st.number_input('Preço do Produto', min_value=0.0, format="%.2f")
product_image = st.file_uploader('Imagem do Produto', type=['jpg', 'jpeg', 'png'])

#save image on blob storage
def upload_image_to_blob(image_file):
    blob_service_client = BlobServiceClient.from_connection_string(blobConnectionString)
    container_client = blob_service_client.get_container_client(blobContainerName)
    blob_name = str(uuid.uuid4()) + os.path.splitext(image_file.name)[1]
    blob_client = container_client.get_blob_client(blob_name)
    blob_client.upload_blob(image_file.read(), overwrite=True)
    image_url = f"https://{blobAccountName}.blob.core.windows.net/{blobContainerName}/{blob_name}"
    return image_url

def insert_product_to_db(name, description, price, image_url):
    try:
        conn = pymssql.connect(server=sqlServer, user=sqlUser, password=sqlPassword, database=sqlDatabase)
        cursor = conn.cursor()
        insert_query = "INSERT INTO dbo.Produtos (nome, descricao, preco, imagem_url) VALUES (%s, %s, %s, %s)"
        cursor.execute(insert_query, (name, description, price, image_url))
        conn.commit()
        cursor.close()
        conn.close()
        
        return True
    except Exception as e:
        st.error(f"Erro ao salvar produto: {e}")
        return False

def list_products_from_db():
    try:
        conn = pymssql.connect(server=sqlServer, user=sqlUser, password=sqlPassword, database=sqlDatabase)
        cursor = conn.cursor(as_dict=True)
        select_query = "SELECT * FROM dbo.Produtos"
        cursor.execute(select_query)
        products = cursor.fetchall()
        cursor.close()
        conn.close()
        return products
    except Exception as e:
        st.error(f"Erro ao carregar produtos: {e}")
        return []

if st.button('Cadastrar Produto'):
    insert_product_to_db(product_name, product_description, product_price, upload_image_to_blob(product_image))
    return_message = 'Produto salvo com sucesso!'

st.header('Produtos cadastrados')

if st.button('Carregar Produtos'):
    listed_products = list_products_from_db()
    for product in listed_products: 
        st.subheader(product['nome'])
        st.write(product['descricao'])
        st.write(f"Preço: R$ {product['preco']:.2f}")
        st.image(product['imagem_url'])
        
    return_message = 'Produtos carregados com sucesso!'
