# RESUMO SOBRE GIT

Durante o curso Git e GitHub do básico ao avançado (c/ gist e GitHub Pages), aprendi valiosos conteúdos e irei dar um resumo sobre eles abaixo.

### O que é GIT?

git é um sistema de controle de versão baseado em repositórios que permite com que desenvolvedores acompanhe alterações em seus projetos, gerenciem o código-fonte e colaborem com outras pessoas em um ambiente de trabalho compartilhado

### O que é GITHUB? 

O github é utilizado para gerenciar reposiórios.

### Repositórios:
  * oque é um repositório?
    
    é onde armazenamos o código.
    
  * como criar um repositório

    utilizamos o comando:
    ```
    git init  
     ``` 
  * como enviar um repositório
   
    Primeiro criamos o projeto no GITHUB, depois inicializamos o mesmo no git em
    nosso pc, sincronizamos com o GH e enviamos.

    ```
    git add .
    git commit -m "Primeiro commit"
    git remote add origin <URL_DO_REPOSITÓRIO>
    git push -u origin master 
    ```
  
  * como clonar um repositório

    Utilizamos o seguinte comando:

    ```
    git clone https://github.com/nome_usuario/nome_repositorio.git
    ```

  * verificar alterações em um repositório

    ```
    git status
    ```
  
  * enviar e receber alterações de repositórios

    enviar:

    ```
    git add arquivo_modificado.txt
    git commit -m "Atualização do arquivo_modificado.txt"
    git push origin nome_branch
    ```

    receber:

    ```
    git pull origin nome_branch
    ```

  * administração de repositórios

    Limpando arquivos untracked:

    ```
    git clean -n
    ```
    e
    ```
    git clean -f
    ```

    * Otimizando repositórios:

    ```
    git gc
    ```

    * Transformando o repo para arquivo:

     ```
     git archive --format zip --output master_files.zip master
     ```

    * Verificando a integridade do repositório:

     ```
     git fsck
     ```

    ### Branches

    * O que é um Branch?

      é utilizado para separar as versões do projeto

    * Criando e visualizando os branches
   
      visualizar:

      ```
      git branch
      ```

      criar

      ```
      git branch <nome>
      ```

    * Mudando de branch:
   
      ```
      git checkout -b <nome>
      ```

    * Unindo branches
   
      ```
      git merge <nome>
      ```

    * Stash
   
      Podemos salvar as modificações atuais para prosseguir com uma outra abordagem de solução e não perder o código.

      ```
       git stash <nome>
      ```

    * Removendo a stash
   
      ```
      git stash clear
      ```
      ou
      ```
      git stash drop <nome>
      ```

    * tags
   
      A tag é como um checkpoint de um branch e é utilizada para demarcar estágios do desenvolvimento de algum recurso.

    * Utilizando tags:
   
      ```
      git tag -a <nome> -m “<msg>"
      ```

    * Verificando e alterando tags:
   
      verificar
   
      ```
      git show <nome>
      ```

      alterar

      ```
      git checkout <nome>
      ```

    * Enviando e compartilhando tags

      ```
      git push origin <nome>
      ```

      ### Submódulos

      * O que é submódulo?
     
        é uma forma de possuir dois ou mais projetos em um só repositório.

      * Como adicionar um submódulo:
     
        ```
        git submodule add <repo>
        ```

      * Verificar submódulos:
     
        ```
        git submodule
        ```

      * Atualizar submódulo
     
        primeiro devemos commitar as mudanças, e para enviar utilizamos o seguinte comando:

        ```
        git push --recurse-submodules=on-demand
        ```

        ### O que é Markdown
     
        O markdown é utilizado para adicionar estilos a textos, melhorando assim a experiência em documentações para o usuário;
        Utilizado em arquivos README.md;
        Exibe links, imagens, trechos de códigos, e etc
        
      * Alguns exemplos de usos do markdown são:
     
        * Títulos
       
          utilizamos # 
           
           * # Título 1
           * ## Titulo 2
           * ### Título 3
           * #### Título 4
           * ##### Título 5
           * ###### Título 6
             
        * Listas
       
          utilizamos 1.; *; -; ou +;
     
           * 1
           * 2
           * 3
           * 4
           * 5
          
             ou
     
          1. 1
          2. 2
          3. 3
          4. 4
          5. 5
        
        * Links
       
          Use [ texto ] ( URL ) para criar um link. (sem espaço)
     
          [google](google.com)
     
      
        * Códigos
       
          Use crases (`) para formatar um trecho de código inline. Use três crases (```) antes e depois de um bloco de código para criar um bloco de código de várias linhas.

          ```
          git init
          ```

Este foi um breve resumo de alguns assuntos aprendidos no curso de GIT E GITHUB que me fizeram enriquecer em 100% a mais meus conhecimentos sobre este assunto.














      
