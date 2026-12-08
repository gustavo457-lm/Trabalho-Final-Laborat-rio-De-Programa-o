from PIL import Image, ImageFilter, ImageOps, ImageChops

class EscalaCinza:
    nome = "Escala de Cinza"
    sufixo = "cinza"

    def aplicar(self, img):
        return img.convert("L")


class PretoEBranco:
    nome = "Preto e Branco"
    sufixo = "pb"

    def aplicar(self, img):
        return img.convert("1")


class FiltroCartoon:
    nome = "Filtro Cartoon"
    sufixo = "cartoon"

    def aplicar(self, img):

        imagem_suave = img.filter(
            ImageFilter.MedianFilter(size=7)
        )
        imagem_cores = imagem_suave.quantize(colors=16).convert("RGB")


        bordas = img.filter(ImageFilter.FIND_EDGES)
        bordas = ImageOps.grayscale(bordas)
        bordas = bordas.point(
            lambda x: 0 if x > 30 else 255
        )

        resultado = Image.composite(
            imagem_cores,
            Image.new("RGB", img.size, "black"),
            bordas
        )
        return resultado


class FotoNegativa:
    nome = "Modo Foto Negativa"
    sufixo = "negativa"

    def aplicar(self, img):
        return ImageOps.invert(img)


class ModoContorno:
    nome = "Modo Contorno"
    sufixo = "contorno"

    def aplicar(self, img):
        return img.filter(ImageFilter.CONTOUR)


class ModoBlurred:
    nome = "Modo Blurred"
    sufixo = "blurred"

    def aplicar(self, img):
        return img.filter(ImageFilter.GaussianBlur(radius=4))


