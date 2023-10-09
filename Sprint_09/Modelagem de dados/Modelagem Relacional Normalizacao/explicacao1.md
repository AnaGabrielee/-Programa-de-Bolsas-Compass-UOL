

## Passos para a Normalização

1. **Identificação das Tabelas Principais:**
   - A tabela principal identificada na base de dados original foi `tb_locacao`.

2. **Identificação das Dependências Funcionais:**
   - Foram identificadas as dependências funcionais nas tabelas para entender como as colunas estavam relacionadas.

3. **Eliminação de Redundâncias:**
   - O objetivo da normalização foi eliminar redundâncias de dados, garantindo que cada informação fosse armazenada em apenas um lugar. Para isso, as informações foram divididas em várias tabelas.

## Modelagem Lógica Após a Normalização

Após a normalização da base de dados, a Modelagem Lógica resultante inclui as seguintes tabelas:

### Tabela `Clientes`
- `idCliente` (Chave Primária)
- `nomeCliente`
- `cidadeCliente`
- `estadoCliente`
- `paisCliente`

### Tabela `Carros`
- `idCarro` (Chave Primária)
- `kmCarro`
- `classiCarro`
- `marcaCarro`
- `modeloCarro`
- `anoCarro`
- `idcombustivel` (Chave Estrangeira referenciando a tabela `Combustiveis`)
- `tipoCombustivel`

### Tabela `Combustiveis`
- `idcombustivel` (Chave Primária)
- `tipoCombustivel`

### Tabela `Vendedores`
- `idVendedor` (Chave Primária)
- `sexoVendedor`
- `estadoVendedor`

### Tabela `Locacoes`
- `idLocacao` (Chave Primária)
- `idCliente` (Chave Estrangeira referenciando a tabela `Clientes`)
## Passos de Normalização:

1. **Identificação da Tabela Principal:**
   - A tabela principal identificada na base de dados original foi `tb_locacao`. Essa tabela continha informações sobre locações de carros e serviu como ponto de partida para a normalização.

2. **Identificação das Dependências Funcionais:**
   - Foi realizado um estudo das dependências funcionais nas tabelas para entender como as colunas estavam relacionadas. Isso incluiu identificar quais colunas dependiam de outras para determinar seus valores.

3. **Eliminação de Redundâncias:**
   - O objetivo da normalização foi eliminar redundâncias de dados, garantindo que cada informação fosse armazenada em apenas um lugar. Isso foi alcançado dividindo as informações em várias tabelas relacionadas, evitando duplicação de dados.

## Estrutura da Base de Dados Normalizada:

Após a normalização, a estrutura da base de dados resultante ficou da seguinte forma:

### Tabela `Clientes`:
- `idCliente` (Chave Primária)
- `nomeCliente`
- `cidadeCliente`
- `estadoCliente`
- `paisCliente`

Esta tabela armazena informações dos clientes, incluindo seu nome, cidade, estado e país.

### Tabela `Carros`:
- `idCarro` (Chave Primária)
- `kmCarro`
- `classiCarro`
- `marcaCarro`
- `modeloCarro`
- `anoCarro`
- `idcombustivel` (Chave Estrangeira referenciando a tabela `Combustiveis`)
- `tipoCombustivel`

A tabela `Carros` contém informações sobre os carros disponíveis para locação, incluindo sua quilometragem, classificação, marca, modelo, ano, tipo de combustível e uma referência ao tipo de combustível na tabela `Combustiveis`.

### Tabela `Combustiveis`:
- `idcombustivel` (Chave Primária)
- `tipoCombustivel`

Esta tabela armazena os tipos de combustíveis disponíveis.

### Tabela `Vendedores`:
- `idVendedor` (Chave Primária)
- `sexoVendedor`
- `estadoVendedor`

#### foi utilizado o sqlite