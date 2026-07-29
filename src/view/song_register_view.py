import os

class SongRegisterView:
    def registry_song_initial(self) -> dict:
        print("Implementar Nova Musica \n\n")
        
        title = input("Digite o titulo da musica: ")
        artist = input("Digite o artista da musica: ")
        album = input("Digite o album da musica: ")
        
        new_song_info = {
            "title": title,
            "artist": artist,
            "album": album
        }
        
        return new_song_info
    
    def __clear(self):
        os.system('cls||clear')
    
        