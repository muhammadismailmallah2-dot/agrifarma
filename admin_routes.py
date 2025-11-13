from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from models.user_model import User
from models.post_model import Post
from models.product_model import Product

admin_bp = Blueprint("admin", __name__, url_prefix="/admin", template_folder="../templates")

@admin_bp.route("/dashboard")
@login_required
def dashboard():
    # simple admin check (you can extend)
    if not current_user.is_admin:
        flash("Admin access required", "danger")
        return redirect(url_for("auth.login"))
    users = User.query.count()
    posts = Post.query.count()
    products = Product.query.count()
    return render_template("dashboard.html", users=users, posts=posts, products=products)
