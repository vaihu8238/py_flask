from flask import Flask, render_template, request, redirect, url_for
import pymysql
import os
import uuid
from werkzeug.utils import secure_filename
from pymysql import IntegrityError

app = Flask(__name__)

# ✅ Absolute Path Fix
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Auto create uploads folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="flask_db",
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route('/')
def home():
    db = connection()
    cur = db.cursor()
    cur.execute("SELECT * FROM users")
    data = cur.fetchall()
    db.close()
    return render_template('index.html', users=data)


@app.route('/signup', methods=['POST'])
def signup():
    n = request.form.get('name')
    e = request.form.get('email')
    p = request.form.get('password')
    img = request.files.get('image')

    filename = None

    if img and img.filename != "":
        unique_name = str(uuid.uuid4()) + "_" + secure_filename(img.filename)
        filename = unique_name
        img.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    db = connection()
    cur = db.cursor()

    try:
        cur.execute(
            "INSERT INTO users (name, email, password, image) VALUES (%s, %s, %s, %s)",
            (n, e, p, filename)
        )
        db.commit()
    except IntegrityError:
        db.close()
        return "<h3 style='color:red;text-align:center;'>⚠ Email already exists!</h3><div style='text-align:center;'><a href='/'>Go Back</a></div>"

    db.close()
    return redirect(url_for('home'))


@app.route('/delete/<int:id>')
def delete(id):
    db = connection()
    cur = db.cursor()

    # get image first
    cur.execute("SELECT image FROM users WHERE id=%s", (id,))
    user = cur.fetchone()

    if user and user['image']:
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], user['image'])
        if os.path.exists(image_path):
            os.remove(image_path)

    cur.execute("DELETE FROM users WHERE id=%s", (id,))
    db.commit()
    db.close()

    return redirect(url_for('home'))


@app.route('/edit/<int:id>')
def edit(id):
    db = connection()
    cur = db.cursor()

    cur.execute("SELECT * FROM users WHERE id=%s", (id,))
    user_data = cur.fetchone()

    cur.execute("SELECT * FROM users")
    all_users = cur.fetchall()

    db.close()
    return render_template('index.html', users=all_users, edit_user=user_data)


@app.route('/update', methods=['POST'])
def update():
    user_id = request.form.get('id')
    n = request.form.get('name')
    e = request.form.get('email')
    img = request.files.get('image')

    db = connection()
    cur = db.cursor()

    try:
        if img and img.filename != "":
            # get old image
            cur.execute("SELECT image FROM users WHERE id=%s", (user_id,))
            old = cur.fetchone()

            if old and old['image']:
                old_path = os.path.join(app.config['UPLOAD_FOLDER'], old['image'])
                if os.path.exists(old_path):
                    os.remove(old_path)

            unique_name = str(uuid.uuid4()) + "_" + secure_filename(img.filename)
            filename = unique_name
            img.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

            cur.execute(
                "UPDATE users SET name=%s, email=%s, image=%s WHERE id=%s",
                (n, e, filename, user_id)
            )
        else:
            cur.execute(
                "UPDATE users SET name=%s, email=%s WHERE id=%s",
                (n, e, user_id)
            )

        db.commit()

    except IntegrityError:
        db.close()
        return "<h3 style='color:red;text-align:center;'>⚠ Email already exists!</h3><div style='text-align:center;'><a href='/'>Go Back</a></div>"

    db.close()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)