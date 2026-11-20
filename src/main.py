import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
def saluer(nom: str) -> str:
    return f"Bonjour, {nom} !"

if __name__ == "__main__":
    print(saluer("Python"))
