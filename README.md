
---

# 🧠 Lousa Mágica – Apresentação TT8

Projeto desenvolvido para demonstração interativa utilizando **Visão Computacional**.
O sistema permite detectar e acompanhar movimentos em tempo real, simulando uma “lousa mágica” digital controlada por gestos.

---

## ⚙️ Requisitos

> ⚠️ **Importante:**
> Este projeto **não é compatível com o Python 3.13 ou superior**.
> Utilize **Python 3.10, 3.11 ou 3.12** para garantir o funcionamento correto.

---

## 📦 Bibliotecas Utilizadas

As seguintes bibliotecas são necessárias para executar o projeto:

| Biblioteca      | Descrição                                                          |
| --------------- | ------------------------------------------------------------------ |
| `cvzone`        | Facilita o uso de visão computacional com OpenCV e MediaPipe.      |
| `mediapipe`     | Framework de detecção e rastreamento de mãos, rosto e corpo.       |
| `opencv-python` | Biblioteca principal de processamento e exibição de vídeo/imagens. |

---

## 🚀 Instalação

Clone o repositório e instale as dependências:

```bash
git clone https://github.com/seuusuario/lousa-magica-apresentacao-TT8.git
cd lousa-magica-apresentacao-TT8
pip install -r requirements.txt
```

> Se não houver o arquivo `requirements.txt`, instale manualmente:

```bash
pip install cvzone mediapipe opencv-python
```

---

## ▶️ Execução

Para rodar o projeto:

```bash
python main.py
```

Certifique-se de que sua webcam está conectada e funcional antes de iniciar.

---

## 💡 Funcionalidades

* Rastreamento em tempo real das mãos usando **MediaPipe**.
* Desenho interativo simulando uma lousa mágica digital.
* Interface simples e responsiva utilizando **OpenCV**.

---

