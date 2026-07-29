import os

class PlaylistCreatorView:
    def playlist_creator_success(self, controller_response) -> None:
        self.__clear()
        
        print("\nPlaylist Criada com Sucesso")
        for music in controller_response['playlist']:
            message = '''
                * Titulo: {}
                * Artista: {}
                * Album: {}
                * Ano: {}
            '''.format(
                music.title,
                music.artist,
                music.album,
                music.year
            )
            print(message)
            
    def playlist_creator_fail(self, controller_response) -> None:
        self.__clear()
        
        message = ''''
            Falha ao criar playlist!
            * Erro: {}
        '''.format(controller_response["error"])
        print(message)        

    def __clear(self):
        os.system('cls||clear')  