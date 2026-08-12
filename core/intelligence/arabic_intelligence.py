import re


class ArabicIntelligence:

    def detect_dialect(self, text: str) -> str:
        text = self.normalize(text)

        egyptian_markers = [
            "مش", "إيه", "عايز", "كويس", "دلوقتي",
            "اوي", "حاجة", "بقى"
        ]

        gulf_markers = [
            "شنو", "ابغى", "الحين", "مره",
            "وايد", "ليش", "هني"
        ]

        egypt_score = sum(1 for w in egyptian_markers if w in text)
        gulf_score = sum(1 for w in gulf_markers if w in text)

        if egypt_score > gulf_score:
            return "egyptian"
        elif gulf_score > egypt_score:
            return "gulf"

        return "msa"

    def normalize(self, text: str) -> str:
        # unify Arabic forms
        text = re.sub(r"[إأآا]", "ا", text)
        text = text.replace("ى", "ي")
        text = text.replace("ة", "ه")

        # remove extra spaces
        text = re.sub(r"\s+", " ", text).strip()

        return text
