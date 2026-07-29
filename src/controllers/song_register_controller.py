class SongRegisterController:
    def insert(self, new_song_info: dict) -> dict:
        try:
            self.__verify_songs_infos(new_song_info)
            self.__verify_if_song_already_registered(new_song_info)
            self.__insert_song(new_song_info)
            return self.__format_response(new_song_info)
        except Exception as e:
            return self.__format_error_response(e)  
        
    def __verify_songs_infos(self, new_song_info: dict) -> None:
        if len(new_song_info["title"]) > 100:
            raise ValueError("O titulo da musica com mais de 100 caracteres")
        
        year = int(new_song_info["year"])
        if year >=2027 or year <= 1900:
            raise ValueError("O ano da musica deve ser entre 1900 e 2027")
        if year == str(new_song_info["year"]):
            raise ValueError("O ano da musica deve ser um numero inteiro")
        
        
    def __verify_if_song_already_registered(self, new_song_info: dict) -> None:
        """Interação com models"""
        pass
    def __insert_song(self, new_song_info: dict ) -> None:
        """Interação com models"""
        pass
    def __format_response(self, new_song_info:dict) -> dict:
        return {
            "success": True,
            "count": 1,
            "attributes": {
                "title": new_song_info["title"]
            }
        }
    def __format_error_response(self, errr: Exception) -> dict:
        return {
            "success": False,
            "count": 0,
            "error": str(errr)
        } 