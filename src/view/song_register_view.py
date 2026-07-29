import os

class SongRegisterView:
    def registry_song_initial(self) -> dict:
        print("Implementar Nova Musica \n\n")
        
        title = input("Digite o titulo da musica: ")
        artist = input("Digite o artista da musica: ")
        album = input("Digite o album da musica: ")
        year = input("Digite o ano da musica: ")
        
        new_song_info = {
            "title": title,
            "artist": artist,
            "album": album,
            "year": year
        }
        
        return new_song_info
    
    def registry_song_success(self, controller_response: dict) -> None:
        self.__clear()
        
        message = '''
            Musica cadastrada com sucesso!
            * Titulo: {}
            * Quantidade: {}
        '''.format(
                   controller_response["attributes"]["title"], 
                   controller_response["count"]
                )
        print(message)
    
    def registry_song_fail(self, controller_response: dict) -> None:
        self.__clear()
        
        message = '''
            Falha ao cadastrar musica!
            * Erro: {}
        '''.format(controller_response["error"])
        print(message)
    
    def __clear(self):
        os.system('cls||clear')    
    
        