# MVC

- Separa as responsabilidades em três componentes principais: Model, View e Controller

## View
- Responsavel por apresentar os dados ao usuario e lidar com interface do usuario

## Controllers
- Recebe as entradas do usuario da View, processa essas entradas e atualiza o Model conforme o necessario
- Regra de Negocio do Sistema

## Models
- Responsavel por armazenar e gerenciar os dados do aplicativo, bem como fornecer métodos para acessar e manipular esses dados

# Resumo dos Princípios do Projeto
Este projeto segue os princípios de Clean Code e utiliza o padrão de design Model-View-Controller (MVC) para organizar sua estrutura. Abaixo estão os principais aspectos observados:

## Princípios de Clean Code

### Responsabilidade Única (SRP - Single Responsibility Principle):

1. Cada classe e função possui uma única responsabilidade bem definida:
    - SongRegisterController: Gerencia o registro de músicas.
    - PlaylistCreatorController: Gerencia a criação de playlists.
    - SongRegisterView e PlaylistCreatorView: Lidam com a interação com o usuário.
* Métodos privados são usados para dividir tarefas em partes menores e mais específicas, facilitando a leitura e manutenção.

2. Nomes Significativos:

    *   Classes, métodos e variáveis possuem nomes descritivos que indicam claramente sua função, como insert, __verify_songs_infos, create_playlist, etc.

3. Tratamento de Erros:

    * Exceções são capturadas e tratadas de forma consistente, com métodos como __format_error_response para padronizar as respostas de erro.

4. Modularidade:

    * O código é dividido em pequenos módulos e arquivos, cada um com uma função específica, facilitando a reutilização e manutenção.

5. Legibilidade:

    * O uso de docstrings e comentários explicativos ajuda a entender o propósito de métodos e classes.

### Padrão de Design: Model-View-Controller (MVC)
1. Model:

Representado pelas classes de entidades e repositórios, como Music e musics_repository.
Responsável por gerenciar os dados e a lógica de acesso ao banco de dados.

2. View:

Representado pelas classes SongRegisterView e PlaylistCreatorView.
Responsável pela interação com o usuário, exibindo mensagens e coletando entradas.

3. Controller:

Representado pelas classes SongRegisterController e PlaylistCreatorController.
Atua como intermediário entre o Model e a View, processando os dados e aplicando as regras de negócio.

4. Process Handlers:

Arquivos como song_register_constructor.py e playlist_creator_constructor.py são responsáveis por orquestrar o fluxo entre View e Controller, iniciando os processos.

5. Ponto de Entrada:

O arquivo run.py serve como ponto de entrada do sistema, chamando o método start para iniciar o fluxo principal.

### Outros Aspectos

1. Separação de Preocupações:

Cada camada (Model, View, Controller) tem responsabilidades bem definidas, evitando acoplamento excessivo.

2. Reutilização de Código:

Métodos como __format_response e __format_error_response são reutilizados para padronizar as respostas.

3. Interação com o Sistema:

O método __clear nas views utiliza comandos do sistema operacional para limpar a tela, melhorando a experiência do usuário.
