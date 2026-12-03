import os
from datetime import datetime

import boto3

# As credenciais NÃO ficam no código.
# O boto3 as lê sozinho de `aws configure` ou das variáveis de ambiente
# AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY e AWS_DEFAULT_REGION.
bucket_name = os.environ.get("BUCKET_NAME", "grabina-exemplo")

base_path = "Raw/Local/CSV"

# pasta de destino no S3 -> arquivo local
arquivos = {
    "Movies": "movies.csv",
    "Series": "series.csv",
}

local_directory = os.path.dirname(os.path.abspath(__file__))
processing_date = datetime.now().strftime("%Y/%m/%d")

s3 = boto3.client("s3")

for source_dir, filename in arquivos.items():
    file_path = os.path.join(local_directory, filename)

    # chave do S3 sempre com "/", independente do sistema operacional
    s3_key = f"{base_path}/{source_dir}/{processing_date}/{filename}"

    s3.upload_file(file_path, bucket_name, s3_key)

    print(f"Arquivo {filename} carregado para {bucket_name}/{s3_key}")
