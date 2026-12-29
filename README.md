# Narrador

**[🇬🇧 Versão em inglês britânico / British English version → Narrator](https://github.com/c-stech-carter/Narrator)**

**[🇬🇧 Versão em inglês britânico · Narrator](https://github.com/c-stech-carter/Narrator)**

[Baixar o Narrador para Windows](https://github.com/c-stech-carter/Narrador/raw/refs/heads/main/Narrador-Windows.zip) · [Ouvir Dora, Alex e Santa](https://github.com/c-stech-carter/Narrador/raw/refs/heads/main/Vozes-Narrador.mp3)

Crie audiolivros em português do Brasil no Windows. Ouça uma prévia com Dora, Alex ou Santa e ajuste a velocidade e as pausas. O programa gera um MP3 e um M4B com capítulos.

![Editor do Narrador com os controles de voz e reprodução](docs/narrador.png)

## Como usar

Extraia o ZIP inteiro e abra **Iniciar.cmd**. O primeiro uso requer internet. Depois, a narração funciona localmente, sem assinatura. Consulte o [guia de uso](LEIA-ME.txt).

O Narrador lê textos em português. Para usar um texto em outro idioma, traduza-o antes. A pronúncia de nomes pode variar. Selecione uma frase e clique em **Ouvir seleção ou início** para testar.

## Testes

No Prompt de Comando, execute `Iniciar.cmd --smoke` para instalar os componentes e testar as três vozes nos dois formatos. O teste usa uma pasta temporária. A instalação requer Windows x64.

## Licença e créditos

O código original usa a [licença MIT](LICENSE). Esta edição deriva do Narrator e tem distribuição independente. Os componentes baixados têm licenças próprias.

- [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) e [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) fornecem o modelo, as vozes e a interface de síntese.
- [eSpeak NG](https://github.com/espeak-ng/espeak-ng), [espeakng-loader](https://pypi.org/project/espeakng-loader/) e [phonemizer-fork](https://pypi.org/project/phonemizer-fork/) processam a pronúncia e incluem componentes GPL.
- [ONNX Runtime](https://onnxruntime.ai/) e [NumPy](https://numpy.org/) processam os dados.
- [FFmpeg](https://ffmpeg.org/legal.html) e [imageio-ffmpeg](https://github.com/imageio/imageio-ffmpeg) codificam o áudio.
- [uv](https://github.com/astral-sh/uv) instala o [Python](https://www.python.org/) e as dependências.
