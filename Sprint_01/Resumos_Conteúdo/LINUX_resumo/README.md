# RESUMO SOBRE LINUX 

Durante o curso Linux para Desenvolvedores, aprendi valiosos conteúdos e irei dar um resumo sobre eles abaixo.

* O que é Linux?

  O linux é um sistema operacional gratis, seguro, com uma comunidade ativa, gratis, e utilizado na maioria dos servidores.

* O que é o kernel do Linux?

  O core do sistema, que gerencia CPU, memória, entre outros, faz a ligação do usuário e hardware, e é programado em C e Assembly.

* O que são distribuições linux?

  são as várias versões linux, como ubuntu, mint, kali linux, etc.

  ## Comandos

  Comandos Linux são instruções utilizadas em sistemas operacionais baseados em Unix, como Linux e macOS, para realizar diversas tarefas por meio de um terminal ou linha de comando. Eles fornecem uma forma     eficiente e flexível de interagir com o sistema operacional e executar diferentes operações.

  ##### Alguns comandos essenciais são:
  
  * cd: navega entre diretórios.
  * ls: lista o conteúdo de um diretório
  * clear: limpa o conteúdo do terminal
  * cat: mostra o conteúdo de um arquivo
  * touch: muda a data de um arquivo
  * man: é o manual do sistema operacional
 
   ## Gerenciamento de arquivos e diretórios

  * Criar um diretório: mkdir nome_diretorio
  * Deletando arquivos: rm teste.tx
  * Deletando diretórios: rm -dv dir
  * Copiar arquivos: cp teste.txt teste2.txt
  * Copiar diretórios: cp -r dir1 dir2
  * Mover arquivo: mv teste.txt teste2.tx

  ## Gerenciamento de pacotes

  * Instalar: sudo apt-get install nome_app
  * Atualizar: sudo apt-get update
  * Remover: sudo apt-get purge nome_app
  * Atualizar o linux: sudo apt-get dist-upgrade
 
  ## Editores de Texto

  * Nano
  * Vim
 
  ##### Nano: comandos essenciais:

  * Criar: nano
  * Salvar: ctrl + o
  * Fechar: ctrl + x
  * Abrir: nano file
  * Pegar conteúdo do arquivo: ctrl + r
  * Copiar: Alt + a -> Alt + 6
  * Colar: ctrl + u
  * Recortar: Alt + a -> Ctrl + k
  * Ir até o fim: Alt + /
  * Voltar para o começo: Alt + \
  * Busca por palavra: Ctrl + w

   ##### Vim: comandos essenciais:

  * Criar e abrir file: vim file
  * Salvar: x
  * Sair: q
  * Sair sem salvar !q
  * Salvar e sair x!
  * Deletar linha: dd
  * UNDO: u
  * REDO: ctrl + r
  * Buscar: /word
  * Replace: %/word/word2
 
  ### Gerenciamento de usuários e grupos

  * Criar usuário: adduser user
  * Deletar usuário: userdel --remove user
  * Modificando nome do usuário: usermod -c ‘newname’ oldname
  * Desabilitar usuário: usermod -L user
  * Habilitar usuário: usermod -U user
 
  ## Permissões

  As permissões Linux referem-se às configurações de acesso e controle de segurança aplicadas a arquivos e diretórios em sistemas operacionais Linux e Unix. Elas determinam quem pode ler, gravar ou  executar   um determinado arquivo ou diretório.

  * Leitura (r): Permite a visualização e leitura do conteúdo de um arquivo ou lista de diretórios.
  * Escrita (w): Permite a modificação e edição de um arquivo ou criação, remoção e renomeação de arquivos em um diretório.
  * Execução (x): Permite a execução de um arquivo como um programa ou a travessia (navegação) em um diretório.

  ##### Entendendo as permissões

  * 1 222 333 444
  * 1: diretório ou arquivo
  * 222: Permissões do owner (dono)
  * 333: Permissões do grupo ( que o arquivo pertence )
  * 444: Permissões dos demais usuários ( que não são donos do arquivo e também não fazem parte do grupo do arquivo )



  * 1 222 333 444 <-> drwxr-xr-x
  * 1 serve para d ou -: diretório ou arquivo
  * 222: Permissões do owner (dono)
  * 333: Permissões do grupo
  * 444: Permissões dos usuários
  * d: directory = diretório
  * r: read = ler
  * w: write = escrever, editar
  * x: executar = executar
  * - : não há permissão

  
## Gerenciamento de redes

  * DNS:

    DNS (Domain Name System) é um sistema que traduz nomes de domínio legíveis por humanos em endereços IP numéricos.
  
  * Portas:
  
    Portas em redes são canais numéricos que permitem a comunicação entre dispositivos para enviar e receber dados específicos de serviços ou aplicativos.

  * TCP:
  
    TCP (Transmission Control Protocol) é um protocolo de comunicação confiável e orientado à conexão usado para transmitir dados na internet, garantindo a entrega ordenada e sem perdas dos pacotes.

  * UDP:

    UDP (User Datagram Protocol) é um protocolo de comunicação não confiável e orientado a datagramas usado para transmitir dados na internet, oferecendo uma comunicação rápida, porém sem garantias de          entrega, ordenação ou controle de erros.

## Compactar e descompactar arquivos

  ##### Compactando

* Comando:

  ````
  tar -czvf name-of-archive.tar.gz /path/to/directory-or-file
  ````
  
  * c: criar arquivo
  * z: comprimir com gzip
  * v: mostrar progresso
  * f: especificar nome do arquivo

  ##### Descompactando

* Comando

  ````
  tar -xzvf archive.tar.gz
  ````

## LAMP

  Resumo e codigos de como instalar o LAMP (Linux, Apache, MySql, PHP)

  ##### Como instalar o APACHE

* Comandos:

````
sudo apt update
sudo apt install apache2
````

##### Configuração de Firewall

* Comandos:

````
sudo ufw app list
sudo ufw allow in “Apache Full”
````

##### Como instalar o MySql

* Comandos:

````
sudo apt install mysql-server
sudo mysql_secure_installation
````

##### Como instalar o PHP

* Comandos:

````
sudo apt install php libapache2-mod-php php-mysql php-cli
sudo nano /etc/apache2/mods-enabled/dir.conf (mudar o php antes do html)
sudo systemctl restart apache2
sudo systemctl status apache2
````

## Testando PHP

* Criar arquivo: sudo nano /var/www/html/info.php
* Com o conteúdo: <?php phpinfo(); ?>
* Acessar: localhost/info.php

  
