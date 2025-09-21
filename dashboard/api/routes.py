from flask import Blueprint, render_template, request, redirect
from modules.scheduler.manager import manager
from modules.ai.generator import AdGenerator

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    return render_template('index.html')

@dashboard_bp.route('/campaigns')
def campaigns():
    return render_template('campaigns.html', campaigns=manager.campaigns)

@dashboard_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        product = request.form['product']
        tone = request.form['tone']
        template = request.form['template']
        ad = AdGenerator(product=product, tone_type=tone, template_type=template)
        message = ad.generate()
        manager.add_campaign(title, message, "https://t.me/example_channel", schedule_time=datetime.now())
        return redirect('/campaigns')
    return render_template('create.html')