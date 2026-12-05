
from huggingface_hub import snapshot_download

REPO_ID = "xkJhoan/translationAPI-models"

def main():
    print("Descargando modelos desde Hugging Face...")

    snapshot_download(
        repo_id=REPO_ID,
        repo_type="model",
        local_dir="models",
    )

    print("Modelos descargados correctamente.")

if __name__ == "__main__":
    main()
