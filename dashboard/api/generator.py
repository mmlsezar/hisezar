from modules.ai.generator import AdGenerator

def generate_ad(product, tone, template):
    ad = AdGenerator(product=product, tone_type=tone, template_type=template)
    return ad.generate()