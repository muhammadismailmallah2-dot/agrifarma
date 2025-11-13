from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db
from models.post_model import Category, Post, Comment
from forms import PostForm, CommentForm
import os

forum_bp = Blueprint("forum", __name__, url_prefix="/forum", template_folder="../templates")

@forum_bp.route("/")
def forum_index():
    categories = Category.query.all()
    posts = Post.query.filter_by(is_blog=False).order_by(Post.id.desc()).all()
    return render_template("forum.html", categories=categories, posts=posts)

@forum_bp.route("/category/<int:cat_id>")
def category_view(cat_id):
    cat = Category.query.get_or_404(cat_id)
    posts = Post.query.filter_by(category_id=cat.id, is_blog=False).order_by(Post.id.desc()).all()
    return render_template("category.html", category=cat, posts=posts)

@forum_bp.route("/post/<int:post_id>", methods=["GET","POST"])
def post_view(post_id):
    post = Post.query.get_or_404(post_id)
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(body=form.body.data, author_id=current_user.id if current_user.is_authenticated else None, post_id=post.id)
        db.session.add(comment)
        db.session.commit()
        flash("Reply added", "success")
        return redirect(url_for("forum.post_view", post_id=post.id))
    return render_template("post.html", post=post, form=form)

@forum_bp.route("/create", methods=["GET","POST"])
@login_required
def create_post():
    form = PostForm()
    form.category.choices = [(c.id, c.name) for c in Category.query.all()]
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            f = form.image.data
            filename = f.filename
            f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
        post = Post(title=form.title.data, body=form.body.data, image=filename, author_id=current_user.id, category_id=form.category.data, is_blog=False)
        db.session.add(post)
        db.session.commit()
        flash("Post created", "success")
        return redirect(url_for("forum.forum_index"))
    return render_template("create_post.html", form=form)
