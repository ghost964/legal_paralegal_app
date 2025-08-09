from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required
from forms import ClientIntakeForm

client_bp = Blueprint('client', __name__, url_prefix='/client')

@client_bp.route('/intake', methods=['GET', 'POST'])
@login_required
def intake():
    form = ClientIntakeForm()
    if form.validate_on_submit():
        # Process form data here (e.g., save to DB)
        name = form.name.data
        email = form.email.data
        flash(f'Client intake submitted for {name} ({email})', 'success')
        return redirect(url_for('client.intake'))
    return render_template('client/intake.html', form=form)
