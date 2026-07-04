from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_all_entries, add_entry, delete_entry, MOODS

app = Flask(__name__)
app.secret_key = 'health-diary-secret-key-101'

@app.route('/')
def index():
    entries = get_all_entries()
    return render_template('index.html', entries=entries, moods=MOODS)

@app.route('/add', methods=['POST'])
def add():
    mood = request.form.get('mood')
    sleep_hours = float(request.form.get('sleep_hours', 0))
    water = int(request.form.get('water', 0))
    notes = request.form.get('notes', '')
    
    if mood:
        add_entry(mood, sleep_hours, water, notes)
        flash('Entry added successfully! 📝', 'success')
    
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    delete_entry(id)
    flash('Entry deleted! 🗑️', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5004)