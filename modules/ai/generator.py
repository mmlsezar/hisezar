from modules.ai.templates import templates
from modules.ai.tone import tones
from modules.ai.utils import fill_template, apply_tone, random_choice

class AdGenerator:
    def __init__(self, product, deadline=None, tone_type="excited", template_type="basic"):
        self.product = product
        self.deadline = deadline
        self.tone_type = tone_type
        self.template_type = template_type

    def generate(self):
        template = templates.get(self.template_type, templates["basic"])
        tone = tones.get(self.tone_type, tones["formal"])
        filled = fill_template(template, self.product, self.deadline)
        final_text = apply_tone(filled, tone)
        return final_text

    def generate_random(self):
        template = random_choice(templates)
        tone = random_choice(tones)
        filled = fill_template(template, self.product, self.deadline)
        final_text = apply_tone(filled, tone)
        return final_text