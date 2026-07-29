from src.view.first_view import introduction_page

def start() -> None:
    while True:
        command = introduction_page()
        if command == '1': print("Inserindo Musica")
        elif command == '2': print("Criando Playlist")
        elif command == '5': exit()
        else: print("\nComando Invalido")