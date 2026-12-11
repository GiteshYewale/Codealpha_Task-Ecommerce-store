 
from .models import Category, Cart, CartItem


def menu_links(request):
    """Make product categories available to navigation templates."""
    return {
        'categories': Category.objects.all()
    }


def counter(request):
    """Display cart item count without creating a new session."""

    if 'admin' in request.path:
        return {}

    cart_count = 0

    try:
        if request.user.is_authenticated:
            cart_items = CartItem.objects.filter(
                user=request.user,
                is_active=True
            )
        else:
            session_key = request.session.session_key

            if session_key:
                cart = Cart.objects.filter(
                    cart_id=session_key
                ).first()

                if cart:
                    cart_items = CartItem.objects.filter(
                        cart=cart,
                        is_active=True
                    )
                else:
                    cart_items = CartItem.objects.none()
            else:
                cart_items = CartItem.objects.none()

        cart_count = sum(
            item.quantity for item in cart_items
        )

    except Exception:
        cart_count = 0

    return {'cart_count': cart_count}
