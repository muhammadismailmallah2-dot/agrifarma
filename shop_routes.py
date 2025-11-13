from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db
from models.product_model import Product
from forms import ProductForm
import os

shop_bp = Blueprint("shop", __name__, url_prefix="/shop", template_folder="../templates")

@shop_bp.route("/")
def marketplace():
    products = Product.query.order_by(Product.id.desc()).all()
    return render_template("marketplace.html", products=products)

@shop_bp.route("/product/<int:product_id>")
def product_detail(product_id):
    p = Product.query.get_or_404(product_id)
    return render_template("product_detail.html", product=p)

@shop_bp.route("/create", methods=["GET","POST"])
@login_required
def create_product():
    form = ProductForm()
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            f = form.image.data
            filename = f.filename
            f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
        prod = Product(name=form.name.data, description=form.description.data, price=form.price.data or 0.0, image=filename, seller_id=current_user.id)
        db.session.add(prod)
        db.session.commit()
        flash("Product added", "success")
        return redirect(url_for("shop.marketplace"))
    return render_template("create_product.html", form=form)
