# Programa de Bolsas Compass UOL: Engenharia de Dados Cloud

Olá! Eu sou a **Ana Gabriele**, Engenheira da Computação (UniNorte) com foco em **dados e computação em nuvem (AWS)**. Neste repositório estão as atividades que desenvolvi no Programa de Bolsas da Compass UOL (junho a dezembro de 2023), organizadas por sprint.

## Sobre mim

- **Cidade:** Manaus, AM
- **Formação:** Bacharelado em Engenharia da Computação, UniNorte (concluído em dezembro de 2025)
- **Atualmente:** curso *Mulheres no Futuro: Dados & IA* (USP)
- **Procurando:** oportunidades como Analista de Dados
- **Tecnologias:** Python, SQL, Pandas, NumPy, PySpark, AWS (S3, Lambda, Glue), Docker, Linux, Git

## Destaques

| Sprint | O que foi feito |
| --- | --- |
| [Sprint 7](./Sprint_07) | Exercícios de Pandas e NumPy, contador de palavras com Apache Spark e uma etapa de ETL: um container Docker que envia arquivos CSV para o S3, organizados por data (`Raw/Local/CSV/<origem>/AAAA/MM/DD`). |
| [Sprint 8](./Sprint_08) | Geração de massa de dados, exercícios com PySpark e o desafio de ingestão de dados da API do TMDB para o S3 usando AWS Lambda. |
| [Sprint 9](./Sprint_09) | Modelagem relacional e normalização de uma base de locação de carros (SQLite), separando as informações em tabelas de Clientes, Carros, Combustíveis, Vendedores e Locações. |
| [Sprint 2](./Sprint_02) | Consultas SQL (JOIN, GROUP BY, ORDER BY) nos casos de estudo Biblioteca e Loja, com exportação dos resultados em CSV. |

## Estrutura do repositório

| Pasta | Conteúdo |
| --- | --- |
| `Sprint_01` | Resumos de Git e Linux |
| `Sprint_02` | SQL: exercícios Biblioteca e Loja, exportação em CSV |
| `Sprint_03` | Exercícios de Python e desafio de análise do arquivo `actors.csv` |
| `Sprint_04` | Exercícios de Python e containers com Docker |
| `Sprint_05` | Treinamentos de fundamentos da AWS (certificados) |
| `Sprint_06` | Treinamentos de analytics na AWS, como Athena, Kinesis, Redshift, EMR e QuickSight (certificados) |
| `Sprint_07` | Pandas, NumPy, Apache Spark e ETL com Docker e S3 |
| `Sprint_08` | Geração de dados, PySpark e ingestão da API do TMDB com Lambda |
| `Sprint_09` | Modelagem de dados e normalização |
| `Sprint_10` | Em construção |
| `certificados` | Certificados dos cursos feitos durante o programa |

## Como rodar o ETL da Sprint 7

O script `desafio.py` **não guarda credenciais no código**. Configure a AWS no seu computador com `aws configure` ou defina as variáveis de ambiente:

```bash
export AWS_ACCESS_KEY_ID=...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=us-east-1
export BUCKET_NAME=nome-do-seu-bucket
python desafio.py
```

Com Docker, passe as variáveis ao rodar o container:

```bash
docker build -t etl-s3 .
docker run -e AWS_ACCESS_KEY_ID -e AWS_SECRET_ACCESS_KEY -e AWS_DEFAULT_REGION -e BUCKET_NAME etl-s3
```

Os arquivos `movies.csv` e `series.csv` precisam estar na mesma pasta do script.

## Contato

- LinkedIn: [linkedin.com/in/anagabrieleviana](https://www.linkedin.com/in/anagabrieleviana)
- E-mail: anagabriele.cviana@gmail.com
