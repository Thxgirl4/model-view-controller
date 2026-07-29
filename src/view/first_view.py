def introduction_page() -> str:
    message = '''
        Welcome to the Music Playlist Manager!
        
        * Cadastrar Musica - 1
        * Criar Playlist - 2
        * Sair - 5
    '''
    print(message)
    command = input("Comando: ")
    
    return command