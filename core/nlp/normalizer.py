class ArabicNormalizer:

    def normalize(self, text):

        text = text.replace("أ", "ا")
        text = text.replace("إ", "ا")
        text = text.replace("آ", "ا")
        text = text.replace("ة", "ه")
        text = text.replace("ى", "ي")

        return text
