from src.models.entities.music import Music

class __MusicsRepository:
    def __init__(self):
        self.__musics_list = []

    def add_music(self, music: Music) -> None:
        self.__musics_list.append(music)
    
    def find_music(self, music_title: str) -> Music:
        for music in self.__musics_list:
            if music.title == music_title:
                return music
        return None
    
    def get_all_musics(self) -> list:
        return self.__musics_list
    
# singleton instance
musics_repository = __MusicsRepository()    