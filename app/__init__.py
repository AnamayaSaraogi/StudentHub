import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from app.models import (
    init_db,
    get_all_students,
    get_student,
    add_student,
    update_student,
    delete_student
)


def create_app():
    app = Flask(__name__)
    app.secret_key = "studenthub-development-key"

    init_db()

    @app.route("/")
    def home():
        students = get_all_students()
        return render_template("index.html", students=students)

    @app.route("/add", methods=["GET", "POST"])
    def add():
        if request.method == "POST":
            name = request.form["name"].strip()
            email = request.form["email"].strip()
            course = request.form["course"].strip()
            year = request.form["year"]

            if not name or not email or not course:
                flash("All fields are required.", "danger")
                return redirect(url_for("add"))

            try:
                year = int(year)
                if year < 1 or year > 6:
                    raise ValueError
            except ValueError:
                flash("Enter a valid academic year (1-6).", "danger")
                return redirect(url_for("add"))

            try:
                add_student(name, email, course, year)
                flash("Student added successfully!", "success")
            except Exception as e:
                if "UNIQUE constraint failed" in str(e):
                    flash("This email is already registered.", "danger")
                else:
                    flash("Unable to add student.", "danger")

            return redirect(url_for("home"))

        return render_template("add.html")

    @app.route("/edit/<int:student_id>", methods=["GET", "POST"])
    def edit(student_id):
        student = get_student(student_id)

        if student is None:
            return "Student not found", 404

        if request.method == "POST":
            name = request.form["name"].strip()
            email = request.form["email"].strip()
            course = request.form["course"].strip()
            year = request.form["year"]

            if not name or not email or not course:
                flash("All fields are required.", "danger")
                return redirect(url_for("edit", student_id=student_id))

            try:
                year = int(year)
                if year < 1 or year > 6:
                    raise ValueError
            except ValueError:
                flash("Enter a valid academic year (1-6).", "danger")
                return redirect(url_for("edit", student_id=student_id))

            try:
                update_student(student_id, name, email, course, year)
                flash("Student updated successfully!", "success")
            except sqlite3.IntegrityError:
                flash("This email is already registered.", "danger")

            return redirect(url_for("home"))

        return render_template("edit.html", student=student)

    @app.route("/delete/<int:student_id>", methods=["POST"])
    def delete(student_id):
        delete_student(student_id)
        flash("Student deleted successfully!", "success")
        return redirect(url_for("home"))

    return app
