
import boto3
import os
from datetime import datetime

aws_access_key_id = 'AKIAVQCWYYRI33YKTWKZ'
aws_secret_access_key = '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'

bucket_name = 'grabina-exemplo'

base_path = 'Raw/Local/CSV/'

source_dirs = ['Movies', 'Series']

local_directory = os.path.dirname(os.path.abspath(__file__))

processing_date = datetime.now().strftime("%Y/%m/%d")

s3 = boto3.client('s3', aws_access_key_id=aws_access_key_id,
                  aws_secret_access_key=aws_secret_access_key)

for source_dir in source_dirs:
    if source_dir == 'Movies':
        filename = 'movies.csv'
    elif source_dir == 'Series':
        filename = 'series.csv'
    
    file_path = os.path.join(local_directory, filename)

    s3_key = os.path.join(base_path, source_dir, processing_date, filename)

    s3.upload_file(file_path, bucket_name, s3_key)

    print(f"Arquivo {filename} carregado para {bucket_name}/{s3_key}")