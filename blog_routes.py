from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db
from models.post_model import Post, Category
from forms import PostForm
import os

blog_bp = Blueprint("blog", __name__, url_prefix="/blog", template_folder="../templates")

@blog_bp.route("/")
def blog_index():
    posts = Post.query.filter_by(is_blog=True).order_by(Post.id.desc()).all()
    return render_template("blog.html", posts=posts)

@blog_bp.route("/create", methods=["GET","POST"])
@login_required
def create_blog():
    form = PostForm()
    form.category.choices = [(c.id, c.name) for c in Category.query.all()]
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            f = form.image.data
            filename = f.filename
            f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
        post = Post(title=form.title.data, body=form.body.data, image=filename, author_id=current_user.id, category_id=form.category.data, is_blog=True)
        db.session.add(post)
        db.session.commit()
        flash("Blog created", "success")
        return redirect(url_for("blog.blog_index"))
    return render_template("create_blog.html", form=form)
